# Appendix E: Common Prompt Anti-Patterns and Troubleshooting Guide

**Anti-patterns** are common mistakes in prompt engineering that developers have identified through years of practice. Prompts that follow these patterns can still elicit responses from a language model, but they often lead to inconsistent results, redundancy, or excessive costs.

This appendix covers the 8 most common prompt anti-patterns and recommends ways to correct them.

---

## E.1 Redundancy and Excessive Constraints

**Anti-pattern**: Filling a prompt with unnecessary backstory, strings of synonyms, or lengthy pleasantries.

```text
[Anti-pattern example]
Hello, my dear AI assistant. I've run into a little trouble today, and I hope you can help me. Please, please, whatever you do, remember to act like a very polite, very professional programmer. You know, this is especially important to me because I'm going to show this code to my boss... Please write a Python function to reverse a string.
```

**Consequences**: The extra text consumes tokens, distracts the model, and may prompt it to end its response with a long, unnecessary exchange of pleasantries.

**Recommended approach**: Get straight to the point. Make every word count.

```text
[Revised example]
You are a senior Python engineer. Write a function that reverses a string in O(n) time. Omit greetings and explanations.
```

---

## E.2 Leading with Negative Instructions

**Anti-pattern**: Devoting most of the prompt to telling the model what to avoid instead of what to do.
```text
[Anti-pattern example]
Don't use the first person, don't write long sentences, don't use emotional language, never include any Markdown headings, and don't write a closing summary. Now write up the meeting minutes for me.
```

**Consequences**: When a prompt explicitly describes many things the model should avoid, the words themselves can sometimes trigger the model to produce the prohibited content (negative priming). Less capable models are particularly susceptible.

**Recommended approach**: Turn negative constraints into positive, actionable guidance.
```text
[Revised example]
Write the meeting minutes in paragraphs, using the third person and a neutral tone. Output plain text (no formatting symbols).
```

---

## E.3 Overloading a Single Call

**Anti-pattern**: Using one long prompt with a dozen or more instructions to make the model extract data, translate text, analyze sentiment, assign scores, and produce an HTML report in a single call.

```text
[Anti-pattern example]
Please read these 10 research reports. First, translate them into Chinese. Then write a 200-character summary of each report. Also, assess the sentiment of each report and assign a score from 1 to 5. Finally, compile the results into an HTML page that includes data for a bar chart.
```

**Consequences**: The model will inevitably overlook some instructions.

**Recommended approach**: Use a prompt chain or pipeline to process the task in stages.

---

## E.4 Requiring Exact Line Breaks and Indentation

**Anti-pattern**: Requiring the model to produce ASCII diagrams aligned with spaces or to follow a nonstandard format that is particularly difficult to write.
```text
[Anti-pattern example]
Output a tree diagram. Indent each level of child nodes by 4 spaces and use `|-- ` to connect them. If a node spans multiple lines, align the lines.
```

**Consequences**: Misalignment occurs nearly 100% of the time.

**Recommended approach**: Use an industry-standard format such as JSON, YAML, Mermaid, or a Markdown list. Let downstream software parse the output and render the user interface.

---

## E.5 Providing No Fallback

**Anti-pattern**: Giving the model no way to handle an unknown answer or anomalous data.
```text
[Anti-pattern example]
Extract the person's name from this passage and output JSON: {"person_name": "xxx"}
```
*(What if the passage describes a landscape?)*

**Consequences**: The model hallucinates a name to satisfy the JSON format.

**Recommended approach**: Define an explicit fallback.
```text
[Revised example]
Extract the person's name from the text. If you find no names, return: {"person_name": null, "reason": "No person mentioned"}
```

---

## E.6 Including User Requests in the System Prompt

**Anti-pattern**: Hardcoding one-time tasks or dynamic data in the `system` role when they belong in the `user` role.

**Consequences**: Request-specific content contaminates the system prompt. In subsequent turns of a conversation, the underlying context cannot refresh correctly, and the logic gets stuck in an infinite loop.

**Recommended approach**: **Separate data from instructions**. Use the `system` role to define system rules and the output format. Use the `user` role to supply the current request and its data.

---

## E.7 Relying Blindly on Few-Shot Prompting

**Anti-pattern**: Picking a few historical records at random and adding them to the prompt as few-shot examples without reviewing them.

**Consequences**: If the records contain spelling errors or inconsistent logic due to human error, the model will immediately pick up these bad habits and may perform worse than it would with zero-shot prompting. If the examples lack variety, the model will also overfit heavily to the categories they represent.

**Recommended approach**: Introduce few-shot examples only when the model has trouble understanding the required format or style. Carefully select the most representative, highest-quality examples to serve as the gold standard.

---

## E.8 Context Pollution and Indiscriminate Retrieval

**Anti-pattern**: Providing reference material that is entirely unrelated to the question or so extensive and wide-ranging that it obscures the central issue. One example is concatenating documents in retrieval-augmented generation (RAG) without first filtering and reranking them.

**Consequences**: Large amounts of irrelevant content distract the model, making it more likely to overlook information in the middle of the context (the “Lost in the Middle” effect). Irrelevant information can also mislead the model into hallucinating logical connections that do not exist. It also wastes many tokens.

**Recommended approach**: Refine the retrieval results by reranking passages and filtering out those with low relevance. Add safeguards to the prompt as well. For example, state explicitly, “If the supplied reference material is insufficient to answer the question, respond with ‘Insufficient information.’ Do not try to force connections between pieces of context.”

---

## Summary

The key to avoiding these anti-patterns is to **think of the model as an exceptionally bright new employee who remembers things for only a few seconds and is highly susceptible to suggestion**. A clear, structured set of step-by-step instructions is always more effective than a freewheeling wish list of requirements.
