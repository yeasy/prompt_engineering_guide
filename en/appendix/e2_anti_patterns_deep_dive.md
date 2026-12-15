# Appendix E (Extended): An In-Depth Look at Prompt Anti-Patterns

This supplement builds on the introduction to anti-patterns in Appendix E. It examines their underlying causes and provides checklists to help you spot and avoid them early in prompt design.

---

## E.9 Why Do Anti-Patterns Occur?

### Root Cause Analysis

**Cause 1: Misunderstanding Model Capabilities**

```text
Anti-pattern: Assuming the model can figure out complex intent on its own
Symptom: "Write me a game" → The model produces a different game than the user expected.

Why it happens:
- The developer considers "game" a well-defined concept.
- The model has no way to know whether the user wants 2D or 3D, what style of game they prefer, and so on.
- The model guesses the most common scenario (such as a text adventure).

What to keep in mind:
A model can't read minds. It can only generate the most probable text given the information it receives.
```

**Cause 2: Cognitive Overload**

```text
Anti-pattern: Packing 10+ instructions into a single prompt
Symptom: The model skips some instructions or produces disorganized output.

Why it happens:
- The prompt designer is in a hurry to finish the task.
- There's no time to test and refine the prompt incrementally.
- The designer tries to solve every problem with one all-purpose prompt.

Insight from cognitive science:
Human short-term memory holds about 7±2 items. Models have similar limits.
Beyond that limit, later information gets ignored or receives lower priority.
```

**Cause 3: Lack of Iterative Testing**

```text
Anti-pattern: Writing a prompt in one pass and deploying it without testing
Symptom: Numerous failures surface only after deployment.

Why it happens:
- Time pressure
- Underestimating the importance of testing
- No standard evaluation process

Lesson:
Like code, prompts need testing. Good intentions alone aren't enough.
```

---

## E.10 A Closer Look at Eight Anti-Patterns

### Anti-Pattern 1: Redundancy and Excessive Qualification

#### Analysis

```text
Symptom:
❌ "Dear AI assistant, I sincerely ask you to... Please be absolutely sure to..."

Consequences:
1. Wasted tokens: Polite expressions take up 20–30% of the context.
2. Divided attention: Superficial wording dilutes the model's attention.
3. Poor style imitation: The model learns to produce long-winded responses.
```

#### How It Works

In a Transformer model, each word receives an attention weight.

```text
Example:
"Please, you absolutely must, be sure to, and above all don't forget to write..."

Weight distribution:
- "Please" → Low weight (politeness)
- "you" → Medium weight (pronoun)
- "absolutely must/be sure to/above all" → Medium weight, but redundant and wasteful
- "write" → The key verb, but the preceding modifiers dilute its weight

Simplified version:
"Please write..."

Weight distribution:
- "Please" → Low weight
- "write" → High weight (the key verb appears immediately)
```

#### Fix

```python

# Anti-pattern detection script

def detect_over_prompting(prompt: str) -> dict:
    """Detect excessive qualification."""

    indicators = {
        "冗余词语重复": 0,
        "过度礼貌": 0,
        "不必要的背景故事": 0,
    }

    # Detect repeated words of emphasis
    emphasis_words = [
        "务必", "必须", "一定", "千万", "重要",
        "请", "拜托", "麻烦", "谢谢"
    ]

    for word in emphasis_words:
        count = prompt.count(word)
        if count > 1:
            indicators["冗余词语重复"] += count - 1

    # Check length and complexity
    sentences = prompt.split("。")
    if len(sentences) > 3 and "但" not in prompt:
        indicators["不必要的背景故事"] += len(sentences) - 3

    # Check for excessive politeness
    if prompt.count("请") > 2 or prompt.count("谢谢") > 0:
        indicators["过度礼貌"] += 1

    return {
        "score": sum(indicators.values()),
        "details": indicators,
        "suggestion": "Remove redundant wording and state the core request directly."
    }


# Usage example

bad_prompt = """Dear AI assistant, I ran into a problem today,
and I hope you can help. Please, be absolutely sure, above all, to remember... Write a Python function..."""

result = detect_over_prompting(bad_prompt)
print(f"Redundancy count: {result['score']}")
print(f"Suggestion: {result['suggestion']}")
```

#### Recommended Approach

```text
✓ "Write a Python function that..."
✓ "Complete the task according to these requirements: ..."
✓ Use short sentences, direct verbs, and a clear structure.
```

---

### Anti-Pattern 2: Leading with Negative Instructions

#### Analysis

```text
Symptom:
❌ "Don't use the first person, don't use long sentences, don't..."

Why it fails:
Research shows that when models encounter the word "don't,"
they activate the associated concepts, making them more likely to do the very things the instruction prohibits.

This is called the priming effect.
```

#### Psychological Explanation

```text
When we say, "Don't imagine a blue elephant,"
what's the first thing that comes to mind?
→ An elephant! (The harder you try not to think about it, the more you do.)

LLMs show a similar tendency:
- "Don't output Markdown" → The instruction activates the concept of Markdown.
- The model becomes more likely to start generating Markdown.
```

#### Experimental Verification

```python
import json

# Experiment: Compare the results of two prompts

prompts = {
    "negative_instruction": """
    Don't use Markdown formatting, don't use # headings,
    don't use ** for bold, and don't use lists.
    Write a brief introduction to Python.
    """,

    "positive_instruction": """
    Write a brief introduction to Python in plain text.
    Use paragraphs and separate the main points with line numbers.
    """
}

def test_formatting_compliance(prompt, llm):
    """Test compliance with formatting instructions."""
    response = llm.generate(prompt)

    has_markdown = any([
        "# " in response,
        "**" in response,
        "- " in response.split("\n")[0],
        "[" in response and "](" in response
    ])

    return {
        "prompt_type": prompt,
        "has_markdown": has_markdown,
        "response_snippet": response[:100]
    }

# Typical results:

# negative_instruction: has_markdown = True (40% probability)

# positive_instruction: has_markdown = True (5% probability)

```

#### Fix

```python
class InstructionFormatter:
    """Optimize instruction wording."""

    @staticmethod
    def convert_negative_to_positive(instruction: str) -> str:
        """Convert negative instructions to positive ones."""

        conversions = {
            "不要使用": "使用",
            "避免": "确保",
            "不能": "应该",
            "千万别": "务必",
            "绝对不要": "必须"
        }

        result = instruction
        for negative, positive in conversions.items():
            if negative in instruction:
                # Identify the specific content of the negative instruction
                result = result.replace(
                    f"{negative} X",
                    f"{positive} 不使用 X"
                )

        return result

    @staticmethod
    def reframe_restriction(restriction: str) -> str:
        """Rephrase a restriction as a positive goal."""

        examples = {
            "不要太长": "控制在 100 字以内",
            "不要不清楚": "确保表达清晰",
            "不要离题": "保持话题相关",
            "不要重复": "每个点只提一次",
        }

        for restrict, positive in examples.items():
            restriction = restriction.replace(restrict, positive)

        return restriction

# Before and after

before = """Don't use the first person, don't use long sentences,
don't use emotional language, and don't output any Markdown."""

formatter = InstructionFormatter()
after = formatter.convert_negative_to_positive(before)

print("Before:")
print(before)
print("\nAfter:")
print(after)
```

---

### Anti-Pattern 3: Overloading a Single Call

#### Problem Analysis

```text
Symptom: Using one prompt to complete 10+ tasks
❌ "Please read these 10 financial reports, translate them into Chinese, write summaries, assign scores, create HTML..."

Why it fails:
1. Token limits: As instructions accumulate, less space remains for output.
2. Unclear priorities: The model doesn't know which task matters most.
3. Formatting conflicts: Different formatting requirements can interfere with one another.
4. Cascading errors: A mistake in the first step affects later steps.
```

#### Task Complexity Analysis

```python
class TaskComplexityAnalyzer:
    """Analyze task complexity."""

    def analyze_prompt(self, prompt: str) -> dict:
        """Analyze the complexity of the tasks in a prompt."""

        # Count tasks
        task_indicators = [
            "请",
            "然后",
            "接着",
            "随后",
            "最后",
            "同时",
            "并且"
        ]

        task_count = sum(1 for indicator in task_indicators
                        if indicator in prompt)

        # Count formatting requirements
        format_keywords = [
            "json",
            "csv",
            "表格",
            "列表",
            "段落",
            "要点",
            "代码"
        ]

        format_count = sum(1 for keyword in format_keywords
                          if keyword in prompt)

        # Calculate the complexity score
        complexity_score = task_count + format_count * 1.5

        recommendation = self._get_recommendation(complexity_score)

        return {
            "task_count": task_count,
            "format_requirements": format_count,
            "complexity_score": complexity_score,
            "recommendation": recommendation
        }

    def _get_recommendation(self, score: float) -> str:
        if score <= 2:
            return "✓ A single call is sufficient"
        elif score <= 5:
            return "⚠️ Consider breaking the task into steps"
        else:
            return "❌ Prompt chaining is strongly recommended"

    def suggest_decomposition(self, prompt: str) -> list:
        """Suggest how to break the task into steps."""

        # Identify task boundaries
        tasks = []

        task_keywords = ["请", "然后", "接着", "最后"]
        parts = prompt.split("。")

        for i, part in enumerate(parts):
            for keyword in task_keywords:
                if keyword in part:
                    tasks.append({
                        "step": i + 1,
                        "content": part.strip(),
                        "type": self._classify_task(part)
                    })
                    break

        return tasks

    def _classify_task(self, task_text: str) -> str:
        """Classify the task by type."""
        if any(w in task_text for w in ["翻译", "转换", "改写"]):
            return "转换"
        elif any(w in task_text for w in ["摘要", "总结", "概括"]):
            return "摘要"
        elif any(w in task_text for w in ["分析", "评价", "评分"]):
            return "分析"
        else:
            return "其他"


# Usage example

analyzer = TaskComplexityAnalyzer()

god_prompt = """Please read these 10 financial reports.
Then translate them into Chinese.
Next, write a 200-character summary of each report.
Also assess and score the sentiment of each report.
Finally, compile the results into an HTML page with a bar chart."""

analysis = analyzer.analyze_prompt(god_prompt)
print(f"Complexity: {analysis['complexity_score']}")
print(f"Recommendation: {analysis['recommendation']}")

decomposition = analyzer.suggest_decomposition(god_prompt)
print("\nSuggested steps:")
for task in decomposition:
    print(f"Step {task['step']} ({task['type']}): {task['content'][:50]}...")
```

#### Fix: Prompt Chaining

```python

# Fix: Use prompt chaining

class FinancialReportProcessor:
    """Process financial reports using a prompt chain."""

    def __init__(self, llm_client):
        self.llm = llm_client
        self.results = {}

    def process_report(self, report_text: str) -> dict:
        """Process a single report."""

        # Step 1: Translate
        translation = self._translate(report_text)
        self.results["translation"] = translation

        # Step 2: Summarize
        summary = self._summarize(translation)
        self.results["summary"] = summary

        # Step 3: Analyze sentiment and assign a score
        analysis = self._analyze(summary)
        self.results["analysis"] = analysis

        return self.results

    def _translate(self, text: str) -> str:
        """Run the translation step separately."""
        prompt = f"""Translate the following financial report into Chinese.
Preserve the technical terminology and formatting.

Source text:
{text}"""

        return self.llm.generate(prompt)

    def _summarize(self, text: str) -> str:
        """Run the summarization step separately."""
        prompt = f"""Summarize the key points of the following financial report in 200 characters:

{text}"""

        return self.llm.generate(prompt)

    def _analyze(self, text: str) -> dict:
        """Run the analysis step separately."""
        prompt = f"""Analyze the following financial report summary:
1. Sentiment (positive/neutral/negative)
2. Risk rating (1–5, where 5 indicates the highest risk)

Summary:
{text}

Return JSON in this format:
{{"sentiment": "...", "risk_score": ...}}"""

        response = self.llm.generate(prompt)
        return json.loads(response)

    def batch_process(self, reports: list) -> dict:
        """Process multiple reports in a batch."""
        results = {}
        for i, report in enumerate(reports):
            results[f"report_{i+1}"] = self.process_report(report)

        return results


# Usage

processor = FinancialReportProcessor(llm_client)
all_results = processor.batch_process(reports)
```

---

### Self-Assessment Checklists for Anti-Patterns 4–8

#### Anti-Pattern 4: Rigid Line Breaks and Indentation Requirements

**Checklist**:
- [ ] Does the prompt ask the model to generate ASCII art that relies on spaces for alignment?
- [ ] Does it require specific indentation or patterns of special characters?
- [ ] Alternative: Use a standard format such as JSON, YAML, or Markdown.

**Diagnostic code**:
```python
def check_rigid_formatting(prompt: str) -> bool:
    """Detect overly strict formatting requirements."""

    rigid_patterns = [
        r"缩进.*个空格",
        r"must.*align",
        r"空格.*对齐",
        r"固定.*格式",
    ]

    return any(re.search(p, prompt) for p in rigid_patterns)
```

#### Anti-Pattern 5: No Fallback

**Checklist**:
- [ ] Can the model respond with “Unsure” or “Unable to process”?
- [ ] Does the prompt explicitly tell the model when it can say “I don't know”?
- [ ] Does it specify a fallback if an error occurs?

**Diagnostic code**:
```python
def check_escape_hatch(prompt: str) -> bool:
    """Check whether the prompt provides a fallback."""

    escape_keywords = [
        "如果找不到",
        "如果不知道",
        "如果无法",
        "返回 null",
        "return None",
        "not found",
        "unclear"
    ]

    has_escape = any(kw in prompt for kw in escape_keywords)
    return has_escape
```

#### General Diagnostic Framework for Anti-Patterns 6–8

```python
class AntiPatternDiagnostics:
    """Diagnose prompt anti-patterns."""

    def diagnose_all(self, prompt: str) -> dict:
        """Run a comprehensive check for anti-patterns in a prompt."""

        results = {
            "over_prompting": self._check_over_prompting(prompt),
            "negative_first": self._check_negative_first(prompt),
            "god_prompt": self._check_god_prompt(prompt),
            "rigid_formatting": self._check_rigid_formatting(prompt),
            "no_escape": self._check_no_escape(prompt),
            "context_pollution": self._check_context_pollution(prompt),
        }

        # Calculate the overall health score
        results["health_score"] = self._calculate_health_score(results)
        results["recommendations"] = self._generate_recommendations(results)

        return results

    def _calculate_health_score(self, results: dict) -> float:
        """Calculate the prompt's health score (0–100)."""
        issues = sum(1 for k, v in results.items()
                    if k != "health_score" and v.get("severity", 0) > 0)
        return max(0, 100 - issues * 10)

    def _generate_recommendations(self, results: dict) -> list:
        """Generate recommendations based on the diagnostic results."""
        recommendations = []

        for issue_type, issue_data in results.items():
            if issue_type == "health_score":  # The preceding assignment stored a float, not a diagnostic dictionary.
                continue
            if issue_data.get("severity", 0) > 0:
                recommendations.append({
                    "issue": issue_type,
                    "severity": issue_data["severity"],
                    "suggestion": issue_data.get("suggestion", "")
                })

        return sorted(recommendations, key=lambda x: x["severity"], reverse=True)

    def _check_over_prompting(self, prompt: str) -> dict:
        # Implement the check. The return value must include severity (0 for no match) and suggestion.
        # Otherwise, _calculate_health_score / _generate_recommendations will try to retrieve values from None.
        return {"severity": 0, "suggestion": ""}

    def _check_negative_first(self, prompt: str) -> dict:
        # Implement the check
        return {"severity": 0, "suggestion": ""}

    # ... Other checks (_check_god_prompt, _check_rigid_formatting,
    # _check_no_escape, _check_context_pollution) use the same return structure.
```

---

## E.11 Prompt Self-Assessment Checklist

### Quick Checklist

```text
[Design]
□ Is the task clearly defined?
□ Are the success criteria specific?
□ Have you considered edge cases?

[Instructions]
□ Have you removed redundant wording?
□ Have you phrased instructions positively rather than negatively?
□ Is the prompt a reasonable length (typically < 500 characters)?
□ Have you broken complex tasks into steps?
□ Have you specified the output format?

[Context]
□ Does the prompt include only relevant information?
□ Have you marked the boundaries of external data?
□ Have you removed unnecessary background details?
□ Have you provided enough examples?

[Security]
□ Are permission limits explicit?
□ Is there a fallback for handling errors?
□ Have you taken precautions against prompt injection?

[Testing]
□ Have you run the prompt on 5+ test cases?
□ Have you tested edge cases?
□ Have you checked for consistent formatting?
□ Have you evaluated the success rate?
```

### Prompt Health Scoring Rubric

| Metric | Excellent | Good | Needs Improvement | Poor |
|------|------|------|--------|-----|
| Conciseness | No redundancy | Minimal redundancy | Noticeable redundancy | Extensive redundancy |
| Instruction clarity | Clear in one sentence | Requires 2 readings | Requires multiple readings | Incomprehensible |
| Format suitability | Standard format | Clearly specified format | Vague format | No format specified |
| Fault tolerance | 3+ fallbacks | 1–2 fallbacks | Almost none | None |
| Overall score | 85+ | 70–84 | 50–69 | <50 |

---

## E.12 Workshop: Fixing Common Anti-Patterns

### Example: Fixing Anti-Patterns in an E-Commerce Chatbot

#### Original Prompt (Multiple Anti-Patterns)

```text
Hello, dear AI assistant! I ran into a problem today, and I hope you can help.
Please, be absolutely sure, above all, to remember that you're an e-commerce customer service representative.
Don't ask too many questions, don't ramble, and don't include irrelevant content.
Users may ask about products, prices, shipping, returns, and so on.

First, ask the user what they'd like to know. Then use the following information:
[100 lines from the product database]

Then, based on the user's question:
[User input]

Finally, give a professional, polite, concise, and accurate answer.
Be absolutely sure your answer meets our company's service standards.
```

#### Diagnosis

```text
Anti-patterns detected:
✗ Excessive wording ("dear," "be absolutely sure," "above all")
✗ Leading with negative instructions ("Don't ask too many questions")
✗ Stacked instructions (one prompt serves multiple roles)
✗ Redundant emphasis (repeating "professional, polite, concise, and accurate")
✗ Excessive background information (100 lines from the database)

Diagnostic score: 50/100 (5 of 6 checks flagged issues, calculated as 100 - number of flagged checks × 10)
```

#### Revised Prompt

```xml
<system>
You are an e-commerce customer service assistant.

[Core task]
Answer user questions about products, prices, shipping, and returns.

[Available information]
[Key product data - essential details only]

[Response guidelines]
1. Accurate: Base your answer on the product information.
2. Concise: Keep your answer to 100 characters or fewer.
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
| Character count | 350 | 180 |
| Redundancy | High | Low |
| Clarity | Medium | High |
| Consistency | Low | High |
| Diagnostic score | 50 | 100 |

---

## E.13 How Anti-Patterns Evolve: Why Today's “Best Practice” May Be Tomorrow's “Anti-Pattern”

### Historical Perspective

```text
2022:
"Best practice" - Provide detailed few-shot examples.
Reason: Models were less capable and needed more guidance.

2024:
"Anti-pattern" - Too many examples can impair model performance.
Reason: Models are now capable enough that excessive examples can confuse them.

Lesson:
As models evolve, our strategies need to evolve with them.
Keep testing and adapting instead of clinging to past best practices.
```

### Checklist for Adapting to New Models

```text
When upgrading to a new model:

□ Retest all existing prompts.
□ Try reducing the number of examples (the new model may need fewer).
□ Try simplifying instructions (the new model may understand more complex intent).
□ Evaluate whether performance has improved.
□ Update the evaluation criteria.
□ Document new best practices.
```

---

## Summary

Anti-patterns offer a chance to learn from poor practices. Understanding why certain patterns fail helps you design better prompts.

Key takeaways:
1. **Favor brevity over length**: Information density matters more than word count.
2. **Favor positive instructions over negative ones**: Tell the model what to do rather than what to avoid.
3. **Break tasks down instead of piling them into one prompt**: Complex tasks require prompt chaining.
4. **Make boundaries explicit**: Clearly mark where data and instructions begin and end.
5. **Test continuously instead of designing prompts in one pass**: Prompts need ongoing refinement.
