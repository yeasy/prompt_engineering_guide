# Appendix E (Extended): An In-Depth Look at Prompt Anti-Patterns

This supplement builds on the introduction to anti-patterns in Appendix E. It examines their underlying causes and provides checklists to help you spot and avoid them early in prompt design.

---

## E.9 Why Do Anti-Patterns Occur?

### Root Cause Analysis

**Cause 1: Misunderstanding Model Capabilities**

Developers often assume the model can grasp intent they never wrote down. With a prompt like “Write me a game,” the developer thinks “game” is clear enough. The model doesn't know whether to make it 2D or 3D or which style to use, so it guesses a common case and misses the expectation. A model can answer only from the information it receives, so state the key conditions.

**Cause 2: Too Many Instructions**

Under deadline pressure, designers pack a dozen or more requirements into one all-purpose prompt. The model then skips some of them or produces disorganized output. The [IFScale benchmark](https://arxiv.org/abs/2507.11538) tested 20 models on a report-writing task. Compliance fell as the number of instructions grew, and models favored earlier instructions. With 500 instructions at once, even the best model satisfied only 68% of them. Remove requirements you don't need, order the rest by importance, or split the work into steps.

**Cause 3: Lack of Iterative Testing**

If a prompt goes live without testing, failures surface only when users run into them. Typical causes are time pressure, underestimating the value of testing, and the lack of a standard evaluation process. Prompts are like code: verify every change against the same set of cases.

---

## E.10 A Closer Look at Eight Anti-Patterns

### Anti-Pattern 1: Redundancy and Excessive Qualification

#### Analysis

A typical example is “Dear AI assistant, I sincerely ask you to... Please be absolutely sure to...” Pleasantries and repeated emphasis add no information, yet they use tokens and push the real task further down. With too much emphasis, the model also can't tell which requirements matter most. Models tend to imitate the style of the prompt as well, so a wordy prompt invites a wordy answer.

“Please, you absolutely must, be sure to, and above all don't forget to write...” can simply become “Please write...” No requirement is lost, and the task is clearer.

#### Fix

This script counts words of emphasis, pleasantries, and backstory to find prompts worth trimming:

```python
EMPHASIS_WORDS = ("must", "be sure to", "absolutely", "above all", "important")
POLITE_WORDS = ("dear ", "i hope you can", "kindly", "sorry to bother", "thank you")
BACKSTORY_WORDS = ("today", "you know what", "means a lot to me")


def count_words(prompt: str, words: tuple[str, ...]) -> int:
    return sum(prompt.lower().count(word) for word in words)


def detect_over_prompting(prompt: str) -> dict:
    """Detect redundancy. One word of emphasis is free; every other match scores 1."""
    details = {
        "stacked emphasis": max(0, count_words(prompt, EMPHASIS_WORDS) - 1),
        "pleasantries": count_words(prompt, POLITE_WORDS),
        "backstory": count_words(prompt, BACKSTORY_WORDS),
    }
    return {"score": sum(details.values()), "details": details}


bad_prompt = """Dear AI assistant, I ran into a problem today,
and I hope you can help. You absolutely must, above all, remember... Write a Python function..."""

result = detect_over_prompting(bad_prompt)
print(f"Redundancy count: {result['score']}")
print(result["details"])
```

The output is:

```text
Redundancy count: 5
{'stacked emphasis': 2, 'pleasantries': 2, 'backstory': 1}
```

Three words of emphasis that each appear once still pile up, so count them together instead of checking whether any single word repeats. No word list covers every phrasing. Treat the score as a prompt for human review.

#### Recommended Approach

Start with a direct verb, write short sentences, and lay out the requirements in a clear structure, such as “Write a Python function that...” or “Complete the task according to these requirements: ...”

---

### Anti-Pattern 2: Leading with Negative Instructions

#### Analysis

“Don't use the first person, don't use long sentences, don't...” rules out a few options without saying what to write, so the model still has to guess. What you prohibit also enters the context: a prompt that says “don't output Markdown” is itself full of Markdown terms and symbols. [Anthropic's prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) recommends telling the model what to do. Instead of asking it not to use Markdown, for example, ask for smoothly flowing paragraphs.

Negative instructions still have their place. Requirements such as safety boundaries and banned words are negative by nature and are clearest when stated directly, but pair them with positive requirements.

#### Experimental Verification

Models differ in how well they follow negative instructions, so measure it. This function runs the same prompt repeatedly and calculates how often the output contains Markdown. `generate` is the application's own function for calling a model:

```python
import re

MARKDOWN_PATTERN = re.compile(r"^#{1,6} |\*\*|^[-*] |\[[^\]]+\]\([^)]+\)", re.MULTILINE)

PROMPTS = {
    "negative": "Don't use Markdown, and don't use headings, bold, or lists. Write a brief introduction to Python.",
    "positive": "Write a brief introduction to Python in two or three flowing paragraphs of plain text.",
}


def markdown_rate(prompt: str, generate, runs: int = 20) -> float:
    hits = sum(bool(MARKDOWN_PATTERN.search(generate(prompt))) for _ in range(runs))
    return hits / runs
```

Calculate the rate for each of the two versions in `PROMPTS` and keep the more consistent one.

#### Fix

Rewrite restrictions as goals the model can act on. This requires understanding the original intent and can't be done reliably by swapping words:

| Negative wording | Positive wording |
|----------|----------|
| Don't make it too long | Keep it under 100 words |
| Don't use the first person | Use the third person |
| Don't use long sentences | Keep each sentence under 20 words |
| Don't use emotional language | State only facts in a neutral tone |
| Don't go off topic | Answer only questions about orders |
| Don't repeat yourself | State each point once |

---

### Anti-Pattern 3: Overloading a Single Call

#### Problem Analysis

A typical example is “Please read these 10 financial reports, translate them into Chinese, write summaries, assign scores, create HTML...” Piling up tasks causes four problems. The input and instructions fill the context and leave less room for output. The model can't tell which task matters most. Different formatting requirements interfere with one another. An error in one step carries over to later steps and is hard to trace.

#### Task Complexity Analysis

This script identifies the task type of each sentence and makes a recommendation based on the number of tasks:

```python
import re

TASK_WORDS = {
    "convert": ("translate", "convert", "rewrite"),
    "summarize": ("summary", "summarize"),
    "analyze": ("analyze", "assess", "evaluate", "score"),
    "generate": ("web page", "chart", "report page"),
}


def split_tasks(prompt: str) -> list[tuple[str, str]]:
    """Identify tasks sentence by sentence and return (type, sentence) pairs."""
    tasks = []
    for sentence in re.split(r"[.;\n]+", prompt):
        for kind, words in TASK_WORDS.items():
            if any(word in sentence.lower() for word in words):
                tasks.append((kind, sentence.strip()))
                break
    return tasks


def recommend(prompt: str) -> str:
    count = len(split_tasks(prompt))
    if count <= 1:
        return "A single call is fine"
    if count <= 3:
        return "Consider splitting the work"
    return "Use a prompt chain"


god_prompt = """Please read these 10 financial reports.
Then translate them into Chinese.
Next, write a 200-character summary of each report.
Also assess and score the sentiment of each report.
Finally, compile the results into an HTML web page with a bar chart."""

print(recommend(god_prompt))
for step, (kind, sentence) in enumerate(split_tasks(god_prompt), 1):
    print(f"Step {step} ({kind}): {sentence}")
```

The output is:

```text
Use a prompt chain
Step 1 (convert): Then translate them into Chinese
Step 2 (summarize): Next, write a 200-character summary of each report
Step 3 (analyze): Also assess and score the sentiment of each report
Step 4 (generate): Finally, compile the results into an HTML web page with a bar chart
```

#### Fix: Prompt Chaining

Give each task its own prompt, and use the output of one step as the input to the next:

```python
import json


def process_report(report_text: str, generate) -> dict:
    """Translate, summarize, and analyze one financial report in sequence."""
    translation = generate(
        "Translate the following financial report into Chinese.\n"
        f"Preserve the technical terminology and formatting.\n\nSource text:\n{report_text}"
    )
    summary = generate(
        f"Summarize the key points of the following financial report in 200 characters:\n\n{translation}"
    )
    analysis = generate(f"""Analyze the following financial report summary:
1. Sentiment (positive/neutral/negative)
2. Risk rating (1–5, where 5 indicates the highest risk)

Summary:
{summary}

Return only JSON:
{{"sentiment": "...", "risk_score": ...}}""")
    return {
        "translation": translation,
        "summary": summary,
        "analysis": json.loads(analysis),
    }
```

Call this function for each of the 10 reports, then use ordinary code to fill an HTML template with the results. You can check the output of every step separately, and if one fails, you need to redo only that step.

---

### Self-Assessment Checklists for Anti-Patterns 4–8

#### Anti-Pattern 4: Rigid Line Breaks and Indentation Requirements

**Checklist**:
- [ ] Does the prompt ask the model to generate ASCII art that relies on spaces for alignment?
- [ ] Does it require specific indentation or patterns of special characters?
- [ ] Could you use a standard format such as JSON, YAML, or Markdown instead?

This function looks for strict indentation and alignment requirements:

```python
import re

RIGID_PATTERNS = (r"indent.*spaces", r"align.*spaces", r"must.*align")


def check_rigid_formatting(prompt: str) -> bool:
    """Detect overly strict formatting requirements."""
    return any(re.search(pattern, prompt.lower()) for pattern in RIGID_PATTERNS)
```

#### Anti-Pattern 5: No Fallback

**Checklist**:
- [ ] Does the prompt provide options for “uncertain” or “unable to process” cases?
- [ ] Does it tell the model when it can say “I don't know”?
- [ ] Is there a fallback for error conditions?

This function checks whether the prompt says what to do when the model can't answer:

```python
ESCAPE_WORDS = ("can't find", "not found", "don't know", "uncertain", "unclear", "unable to", "null")


def check_escape_hatch(prompt: str) -> bool:
    """Check whether the prompt provides a fallback."""
    return any(word in prompt.lower() for word in ESCAPE_WORDS)
```

#### Checklist for Anti-Patterns 6–8

The wording of a prompt alone doesn't reveal these three anti-patterns. Check the structure of the request and the sources of its data:

- [ ] Does the system prompt contain one-off tasks or data from the current request? (Anti-pattern 6)
- [ ] Are the few-shot examples correct, consistent, and varied? (Anti-pattern 7)
- [ ] Have retrieval results been filtered so that every passage relates to the question? (Anti-pattern 8)

#### Combined Diagnosis

Together, the checks above give a prompt a quick screening:

```python
import re


def diagnose(prompt: str) -> list[str]:
    """Return the anti-patterns detected, using the check functions defined above."""
    checks = {
        "redundancy": detect_over_prompting(prompt)["score"] >= 2,
        "negative instructions first": len(re.findall(r"\b(?:don't|do not|never)\b", prompt.lower())) >= 3,
        "overloaded call": len(split_tasks(prompt)) > 3,
        "rigid formatting": check_rigid_formatting(prompt),
        "no fallback": not check_escape_hatch(prompt),
    }
    return [name for name, hit in checks.items() if hit]
```

A match means the prompt deserves a second look, not that it is necessarily wrong. A clean result doesn't replace testing on real cases.

---

## E.11 Prompt Self-Assessment Checklist

### Quick Checklist

**Design**

- [ ] Is the task clearly defined?
- [ ] Are there specific success criteria?
- [ ] Have you considered edge cases?

**Instructions**

- [ ] Have you avoided redundant wording?
- [ ] Does the prompt say what to do as well as what to avoid?
- [ ] Have you removed content that doesn't affect the result?
- [ ] Have you broken complex tasks into steps?
- [ ] Is the output format specified?

**Context**

- [ ] Does the prompt include only relevant information?
- [ ] Are the boundaries of external data marked?
- [ ] Where examples are needed, are there enough, and are they representative?

**Security**

- [ ] Does code enforce permissions, in addition to the prompt?
- [ ] Does the prompt say what to do when the task can't be completed?
- [ ] Is there protection against prompt injection?

**Testing**

- [ ] Have you run the prompt on at least 5 test cases, including edge cases?
- [ ] Have you checked formatting consistency?
- [ ] Have you calculated the success rate?

### Prompt Health Scoring Rubric

| Metric | Excellent | Good | Needs improvement | Poor |
|------|------|------|--------|-----|
| Conciseness | No redundancy | Minimal redundancy | Noticeable redundancy | Severe redundancy |
| Clarity of instructions | Clear in one sentence | Requires two readings | Requires several readings | Impossible to understand |
| Formatting | Uses a standard format | Format is clear | Format is vague | No format |
| Fault tolerance | Handles all major exceptions | Handles some exceptions | General statement only | None |

---

## E.12 Workshop: Fixing Common Anti-Patterns

### Example: Fixing Anti-Patterns in an E-Commerce Chatbot

#### Original Prompt (Multiple Anti-Patterns)

```text
Hello, dear AI assistant! I ran into a problem today, and I hope you can help me.
Be absolutely sure to remember, above all: You are an e-commerce customer service agent.
Don't ask too many questions, don't ramble, and don't output irrelevant content.
Users may ask about products, prices, shipping, returns, and other topics.

First, ask the user what they want to know. Then use the following information:
[100 lines from the product database]

Then, based on the user's question:
[User input]

Finally, give a professional, polite, concise, and accurate answer.
Be absolutely sure your answer meets our company's service standards.
```

#### Diagnosis

The `diagnose` function from E.10 flags three problems in this prompt:

- **Redundancy**: “Dear,” “I hope you can help me,” and the repeated “absolutely” and “above all” have no effect on the task.
- **Negative instructions first**: The prompt says “don't” three times but never states how long the answer should be or what it should contain.
- **No fallback**: The prompt doesn't say what to do when the answer can't be found or the question is vague.

Two more problems require human judgment. The 100 lines of product data are unfiltered, which is context pollution. The user input also sits in the middle of the system rules, so data and instructions aren't separated.

#### Revised Prompt

The revised system prompt is shown below. The user's question now arrives in a `user` message:

```xml
<system>
You are an e-commerce customer service assistant.

[Core task]
Answer user questions about products, prices, shipping, and returns.

[Available information]
[Key product data - essential details only]

[Response guidelines]
1. Accurate: Base your answer on the product information.
2. Concise: Keep your answer to 60 words or fewer.
3. Helpful: Address the user's question directly.

[Allowed actions]
✓ Look up product information
✓ Explain the return policy
✓ Suggest related products

[Prohibited actions]
✗ Change order prices
✗ Make commitments beyond what company policy allows
✗ Discuss topics unrelated to the business

[Handling uncertainty]
If the user's question is unclear, say: "I need more information... before I can help you."
If you can't find the answer, say: "Let me put you in touch with one of our specialists."
</system>
```

#### Before and After

| Metric | Original | Revised |
|------|--------|--------|
| Problems flagged by `diagnose` | 3 | 0 |
| Answer length | Not specified | 60 words or fewer |
| Scope of actions | Not specified | Allowed and prohibited actions listed |
| When it can't answer | Not specified | Asks for more information or refers the user to a specialist |
| User input | Mixed into the system rules | Sent in a `user` message |

To confirm that the revision works, compare the answers of both versions on the same set of customer questions.

---

## E.13 How Anti-Patterns Evolve: Why Today's “Best Practice” May Be Tomorrow's “Anti-Pattern”

### Historical Perspective

Take few-shot prompting. Early models were weaker at following instructions and often needed many detailed examples for guidance. Later models can often complete the same tasks from the instructions alone. Too many examples then take up context and may cause the output to imitate them too closely.

Chain-of-thought prompting is similar. A standard model may need a cue such as “think step by step,” while a reasoning model works through the steps on its own, so the instruction is often redundant. Don't treat techniques that once worked as fixed rules. Retest them whenever you change models.

### Checklist for Adapting to New Models

When upgrading to a new model, work through these steps in order:

1. Run the existing prompts on your test set and record baseline results.
2. Reduce examples and simplify instructions one change at a time, and see whether quality drops.
3. Check the new model's official prompting guide and remove techniques that no longer work or are no longer needed.
4. Compare quality, cost, and latency to decide whether to switch.
5. Update the evaluation criteria, and record what you changed and why.

---

## Summary

Anti-patterns offer a chance to learn from poor practices. Understanding why certain patterns fail helps you design better prompts.

Key takeaways:
1. **Favor brevity over length**: Information density matters more than word count.
2. **Favor positive instructions over negative ones**: Tell the model what to do rather than what to avoid.
3. **Break tasks down instead of piling them into one prompt**: Complex tasks require prompt chaining.
4. **Make boundaries explicit**: Clearly mark where data and instructions begin and end.
5. **Test continuously instead of designing prompts in one pass**: Prompts need ongoing refinement.
