# Appendix E: Common Prompt Anti-Patterns and Troubleshooting Guide

An **anti-pattern** is a common practice that seems to work but lowers quality or raises cost. This appendix lists eight, with their consequences and fixes. For the principles, data, and detection scripts behind several of them, see the [supplement](e2_anti_patterns_deep_dive.md).

---

## E.1 Redundancy and Excessive Constraints

**Anti-pattern**: Padding the prompt with irrelevant background, repetition, and pleasantries.

```text
[Anti-pattern Example]
Hello, dear AI assistant. I ran into a little trouble today and hope you can help me. Please, please, please remember to act as a very polite and very professional programmer. You know, this is especially important to me because I am going to show this code to my boss... Please write a Python function to reverse a string.
```

**Consequences**: The prompt uses more tokens, the actual requirements don't stand out, and the reply may include unnecessary small talk.

**What to do instead**: State the task and requirements directly.

```text
[Corrected Example]
Write a Python function that reverses a string. Output only the code, with type hints.
```

---

## E.2 Leading with Negative Instructions

**Anti-pattern**: Spending most of the prompt on what not to do without saying what to do.

```text
[Anti-pattern Example]
Don't use the first person, don't use long sentences, don't be emotional, absolutely do not output any markdown headings, and don't write concluding phrases. Now write the meeting minutes for me.
```

**Consequences**: The model knows what to avoid but not what the result should look like, so output is inconsistent.

**What to do instead**: Describe the result you want, and keep only the prohibitions you need.

```text
[Corrected Example]
Write meeting minutes in the third person, with no more than 20 words per sentence. Use one paragraph per agenda item, stating the outcome, the person responsible, and the deadline. Output plain text, and stop after the last agenda item.
```

---

## E.3 Overloading a Single Call

**Anti-pattern**: Asking the model to translate, summarize, score, and build a web page in one call.

```text
[Anti-pattern Example]
Read these 10 research reports. First, translate them into English. Then write a 200-word summary of each. Also assess their sentiment and rate each one from 1 to 5. Finally, compile everything into an HTML page with data for a bar chart.
```

**Consequences**: The more you ask for, the more likely something is missed. Errors in one step affect the next, and it is hard to tell where things went wrong.

**What to do instead**: Use a [prompt chain](../07_prompt_chaining/README.md) and check the result of each step. Let a program handle fixed operations such as aggregating data and generating the page.

---

## E.4 Requiring Exact Line Breaks and Indentation

**Anti-pattern**: Asking for diagrams aligned with spaces or for unusual custom formats.

```text
[Anti-pattern Example]
Output a tree diagram. Indent child nodes at each level by 4 spaces and connect them with `|-- `. If there are multiple lines, they must be aligned.
```

**Consequences**: Alignment tends to break when there are many levels or long labels, and programs have trouble parsing the result.

**What to do instead**: Have the model output JSON, YAML, Mermaid, or a Markdown list, and let a program render it.

---

## E.5 Providing No Fallback

**Anti-pattern**: Not saying what to do when information is missing or a judgment can't be made.

```text
[Anti-pattern Example]
Extract the person's name from this text and output JSON: {"person_name": "xxx"}
```

**Consequences**: If the text is a description of scenery, the model may invent a name just to fill in the format.

**What to do instead**: Specify the output for exceptions.

```text
[Corrected Example]
Extract the names of people from the text and output JSON: {"person_names": ["..."]}
If no names appear, output {"person_names": []}
```

---

## E.6 Including User Requests in the System Prompt

**Anti-pattern**: Writing the current question or temporary data into the `system` message instead of the `user` message.

**Consequences**: There are three main problems:

- Outdated data stays among the rules and keeps affecting later turns.
- Every request has a different prefix, so [prompt caching](../12_automated_pe/12.5_promptops_cost_management.md) can't take effect.
- `system` messages have higher priority, so malicious text mixed into them is more likely to be followed as an instruction.

**What to do instead**: Keep only fixed rules and output requirements in `system`. Put the current question and source material in the `user` message, and label the material with tags.

---

## E.7 Relying Blindly on Few-Shot Prompting

**Anti-pattern**: Picking a few historical records as examples without screening them.

**Consequences**: The model imitates errors and inconsistencies in the examples, and the results may be worse than with no examples at all. If the examples all come from one category, the output leans toward that category.

**What to do instead**: Try zero-shot first and add examples only if you need them. They should be accurate, varied, and consistently formatted, and should cover edge cases. See [Section 5.2](../05_few_shot/5.2_example_design.md).

---

## E.8 Context Pollution and Indiscriminate Retrieval

**Anti-pattern**: Putting every retrieved document into the prompt without filtering.

**Consequences**: Irrelevant content interferes with the model's judgment, key content in the middle is easily overlooked (“lost in the middle”), and token usage grows.

**What to do instead**: Filter passages with reranking and a relevance threshold (see [Section 9.2](../09_rag/9.2_retrieval_strategies.md)), and say how to answer when the material isn't sufficient:

```text
[Corrected Example]
Answer only from <documents>. If they do not contain enough information, reply "The documents do not cover this," and say what else is needed.
```

---

## Summary

After writing a prompt, check the following in order: Is the task clear? Are there too many requirements? Are exceptions covered? Are rules separate from data? Have the examples and source material been screened?
