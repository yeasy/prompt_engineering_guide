# Appendix F: Decision Tree for Prompting Techniques

When you face a new task, you may wonder, “Which technique should I use? Zero-shot or few-shot prompting? Do I need chain-of-thought prompting?”

This appendix provides a practical decision tree to help you quickly choose a suitable prompt engineering technique.

## Quick Reference Decision Tree

```mermaid
graph TD
    A["🎯 Start task"] --> B{"Is there a clear<br/>correct answer?"}

    B -->|Yes| C{"Does the task require<br/>complex reasoning?"}
    B -->|No| D{"Do you need to generate<br/>structured content?"}

    C -->|Yes| E{"Does it involve<br/>multiple steps?"}
    C -->|No| F{"Are the output format<br/>requirements strict?"}

    E -->|Yes| G["✅ Chain of thought<br/>+ prompt chaining"]
    E -->|No| H["✅ Zero-shot<br/>chain of thought"]

    F -->|Yes| I{"Do you have<br/>reference examples?"}
    F -->|No| J["✅ Zero-shot<br/>prompting"]

    I -->|Yes| K["✅ Few-shot<br/>learning"]
    I -->|No| L["✅ Few-shot prompting<br/>+ format template"]

    D -->|Yes| M{"Do you need<br/>external knowledge?"}
    D -->|No| N["✅ Free-form generation<br/>+ role assignment"]

    M -->|Yes| O{"Does the model need<br/>to take action?"}
    M -->|No| P["✅ Prompting alone"]

    O -->|Yes| Q["✅ ReAct<br/>+ tool calling"]
    O -->|No| R["✅ RAG<br/>+ verification"]

    style G fill:#c8e6c9
    style H fill:#c8e6c9
    style J fill:#c8e6c9
    style K fill:#c8e6c9
    style L fill:#c8e6c9
    style N fill:#c8e6c9
    style P fill:#c8e6c9
    style Q fill:#c8e6c9
    style R fill:#c8e6c9
```

## Detailed Decision Guide

### Level 1: Identify the Task Type

**Question: What type of task is this?**

#### Tasks with Clear Answers

These include classification, information extraction, factual question answering, and code generation.

```text
Examples:
- "Is the sentiment of this review positive or negative?"
- "Extract people's names from the text."
- "Identify the key provisions in this contract."
- "Convert this function from JavaScript to Python."
```

Characteristics:
- The task has a reference answer or a verifiable result.
- Automated metrics can measure performance.
- Test cases are easy to define.

#### Open-Ended Generation Tasks

These include creative writing, brainstorming, content creation, and conversation.

```text
Examples:
- "Write marketing copy for this product."
- "Brainstorm 10 new product concepts."
- "Write a story about AI."
- "Discuss how to learn programming with me."
```

Characteristics:
- There is no single “correct” answer.
- Quality assessments are more subjective.
- Creativity and variety are priorities.

### Level 2: Assess Complexity

**Question: How complex is the reasoning the task requires?**

#### Simple Tasks → Zero-Shot Prompting

```text
Characteristics:
- The task takes a single step.
- No logical reasoning is required.
- The model can understand the task directly.

Use zero-shot prompting when:
- The task is clear and specific.
- The model has learned the task thoroughly during pretraining.
- The formatting requirements are simple.

Sample prompt:
---
Translate the following sentence into English:
"I like this movie."
---

Rule of thumb: Simple translations are generally consistent, but you should still spot-check them against the quality standards for the target language.
```

#### Moderately Complex Tasks → Few-Shot Prompting + Chain of Thought

```text
Characteristics:
- The model must recognize patterns in the inputs and outputs.
- The task involves format conversion or simple reasoning.

Use few-shot prompting when:
- The output format is nonstandard.
- You need to demonstrate the desired model behavior.
- The model needs to see examples to understand the task.

Sample prompt:
---
Extract entities from the text. Use JSON format.

Examples:
Input: Zhang San is a doctor who lives in Beijing.
Output: {"name": "Zhang San", "occupation": "doctor", "location": "Beijing"}

Input: Li Si works in Shanghai and is a lawyer.
Output: {"name": "Li Si", "occupation": "lawyer", "location": "Shanghai"}

Input: Wang Wu is a programmer who works at Alibaba in Hangzhou.
Output:
---

Rule of thumb: Higher-quality examples yield more consistent results. Evaluate performance on a representative sample set before deployment.
```

#### Complex Tasks → Chain of Thought

```text
Characteristics:
- The task requires multiple reasoning steps.
- Intermediate steps are essential to understanding the problem.
- The answer cannot be derived directly.

Use chain-of-thought prompting when:
- The task involves logical reasoning.
- You need to break the problem down into smaller steps.
- Accuracy requirements are high.

Sample prompt:
---
One train travels at 60 km/h. Another train travels at 40 km/h
in the opposite direction. The trains are 100 km apart. A bird flies
back and forth between the trains at 120 km/h until they collide.
How far does the bird fly?

Think step by step:
1. First, calculate the relative speed of the two trains.
2. Then, calculate the time until they collide.
3. Finally, use that time and the bird's speed to calculate the distance.

Answer:
---

Rule of thumb: Multistep reasoning tasks generally benefit from a structured process. Measure the actual improvement by comparing results on the same test set.
```

### Level 3: Determine Whether External Knowledge Is Needed

**Question: Does the task require information beyond the model’s training data?**

#### No External Knowledge Needed → Prompting Alone

```text
Use prompting alone when:
- The answer falls within the model's general knowledge.
- You don't need up-to-date information.
- You don't need a specific proprietary knowledge base.

Examples:
- Explain philosophical concepts.
- Write code examples.
- Translate between languages.
- Answer general knowledge questions.
```

#### External Knowledge Needed → Retrieval-Augmented Generation (RAG)

```text
Use RAG when:
- You need up-to-date information (news, stock prices).
- You need a proprietary knowledge base (company documents, product descriptions).
- You need precise source citations.
- You need to reduce hallucinations.

Sample workflow:
1. The user asks, "What is our latest product policy?"
2. The system retrieves relevant documents from the knowledge base.
3. The system passes the documents to the model as context.
4. The model generates an answer using that context.

Expected improvement: RAG often substantially improves performance on factual tasks. Measure accuracy on an evaluation set specific to your business.
```

### Level 4: Interaction and Action

**Question: Does the model need to perform operations or call external systems?**

#### Information Generation Only → Standard Prompting

```text
Use cases:
- Answering informational questions
- Generating content
- Analyzing and explaining information

Prompt that requires no tool calls:
---
Analyze this financial statement and summarize the key findings.
---
```

#### Action Required → ReAct + Tool Calling

```text
Use cases:
- Calling APIs to query data
- Performing calculations
- Accessing systems
- Running multistep workflows

ReAct framework prompt:
---
You are an assistant with access to the following tools:
- search_api(query): Search the web
- calculator(expression): Evaluate a mathematical expression
- get_weather(city): Get weather information

Task: Tell me what the weather will be like in Beijing tomorrow and suggest what I should wear.

Process:
Thought: I need to get the weather forecast for Beijing.
Action: get_weather("Beijing")
Observation: [Result returned by the tool]
Thought: Recommend clothing based on the weather conditions.
Action: Generate recommendations directly without calling a tool.
---

Key points:
- Clearly list the available tools.
- Use a thought-action-observation loop.
- Let the model decide when to call tools.
```

## Decision Tables for Common Use Cases

### Classification

```text
✓ Sentiment Analysis
- Zero-shot: ✓ Simple sentiment (positive/negative/neutral)
- Few-shot: ✓ Complex sentiment (mixed feelings, sarcasm)
- Chain of thought: ✗ Usually unnecessary

Recommendation: Start with zero-shot prompting. Add few-shot examples if accuracy is < 70%.

Example:
---
Classify the following review as positive, negative, or neutral.

Review: "This movie was boring and a waste of my time."
Classification:
---
```

### Information Extraction

```text
✓ Named Entity Recognition
- Zero-shot: △ Suitable only for obvious entities
- Few-shot: ✓ Recommended. Use examples to define entity types.
- Chain of thought: △ Useful when relationships between entities are complex

Recommendation: Use few-shot prompting with JSON output.

Example:
---
Extract people, locations, and organizations from the text.

Example:
Text: "Elon Musk is the CEO of Tesla, which is headquartered in California, USA."
Result: {"person": "Elon Musk", "organization": "Tesla", "location": "California, USA"}

Text: "Li Na is a Chinese tennis player who played for the national team."
Result:
---
```

### Question Answering Systems

```text
✓ Factual QA
- Zero-shot: △ Works for common questions
- Few-shot: ✓ Helps maintain consistent formatting
- RAG: ✓✓✓ Strongly recommended for accuracy

Recommendation: RAG + chain of thought

Example:
---
[Retrieved context documents]

Question: How long is the product warranty?

Answer the question based on the documents above. If they contain no relevant information, state "The documents do not mention this."
---

✓ Open-Ended QA
- Zero-shot: ✓ Works for general knowledge questions
- Few-shot: △ Helpful but optional
- Chain of thought: ✓ Recommended

Recommendation: Chain of thought
```

### Code Generation

```text
✓ Code Completion
- Zero-shot: ✓ Simple cases
- Few-shot: ✓✓ Recommended. Use examples to demonstrate the coding style.
- Special consideration: Consider a model fine-tuned specifically for code.

Example:
---
Write a function in Python.

Requirements:
- Input: A list
- Output: A sorted list
- Method: Quicksort

Example of the desired function style:
def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

Write the quicksort function:
---

Recommendation: Few-shot prompting + code format template
```

### Content Generation

```text
✓ Marketing Copy
- Zero-shot: △ Can work, but the style may be off
- Few-shot: ✓✓ Recommended for defining style and tone
- Role assignment: ✓ Very useful

Example:
---
You are an experienced marketing professional who specializes in writing e-commerce product descriptions.

Tone: Enthusiastic, professional, concise
Length: 100–150 characters

Example:
Product: Wireless headphones
Description: "Go hands-free! These wireless headphones use the latest active
noise cancellation technology to deliver clear sound in any environment.
Enjoy up to 12 hours of battery life and a quick charge in just 15 minutes.
Ideal for work, exercise, and travel."

Product: Smartwatch
Description:
---

Recommendation: Role assignment + few-shot examples
```

### Data Transformation

```text
✓ Format Conversion
- Zero-shot: △ Simple formats
- Few-shot: ✓✓✓ Strongly recommended

Example:
---
Convert natural language into SQL queries.

Examples:
Input: "Find products with sales over 100,000 in 2024."
Output: SELECT * FROM products WHERE sales > 100000 AND year = 2024;

Input: "Count the orders for each city."
Output: SELECT city, COUNT(*) as order_count FROM orders GROUP BY city;

Input: "List the 5 highest-rated products this year."
Output:
---

Key point: Provide 2–3 high-quality examples.
```

## Performance Optimization Decisions

### When Accuracy Falls Short

```text
Symptom: Accuracy is 60–70%, below the required level.

Decision process:
1. Is it a formatting problem? → Add few-shot examples and a format template.
2. Is it a comprehension problem? → Add chain-of-thought prompting.
3. Does the model lack knowledge? → Add RAG.
4. Is the task exceptionally difficult? → Consider fine-tuning or a more capable model.

Recommended improvements:
┌───────────────────┬─────────────────────────────┬─────────────────────────────┐
│ Problem type      │ Symptom                     │ Recommended approach        │
├───────────────────┼─────────────────────────────┼─────────────────────────────┤
│ Formatting error  │ Inconsistent format         │ Few-shot + template         │
│ Logical error     │ Reasoning goes off track    │ Chain of thought + CoT      │
│ Knowledge error   │ Wrong answer/hallucination  │ RAG + verification          │
│ Style mismatch    │ Wrong tone                  │ Role assignment + examples  │
└───────────────────┴─────────────────────────────┴─────────────────────────────┘
```

### When Costs Are Too High

```text
Symptom: Excessive token use drives up costs.

Decision process:
1. Is the context too long? → Shorten or summarize it.
2. Are you making multiple calls? → Combine them into one.
3. Is the model more capable than necessary? → Try a less capable model.
4. Are you repeating computations? → Cache the results.

Optimization strategies:
- Remove unnecessary examples (keep 2–3 high-quality examples).
- Simplify the wording of the prompt.
- Reduce the context (retrieve relevant information and discard irrelevant material).
- Use prompt caching to cache system prompts.
- For small tasks, consider a lightweight model (such as Claude Haiku or GPT-5.6 Luna) instead of a flagship model.
```

### When Latency Is Too High

```text
Symptom: Response time > 2 seconds

Decision process:
1. Is model inference slow? → Try a smaller model or stream the output.
2. Is data retrieval slow? → Optimize retrieval performance in RAG.
3. Are there too many tool calls? → Combine them or run them in parallel.
4. Is the generated content long? → Paginate or stream the response.

Optimization strategies:
- Use the stream API to stream responses.
- Optimize vector database queries with indexes and caching.
- Call multiple APIs in parallel instead of sequentially.
- Precompute answers to common questions.
```

## Technique Selection Matrix

```text
                  Zero-shot   Few-shot   Chain of thought   RAG   ReAct
Classification    ✓           ✓✓         △                  -     -
Extraction        △           ✓✓✓        △                  △     -
QA                ✓           ✓          ✓✓                 ✓✓✓   -
Generation        ✓✓          ✓          -                  -     -
Reasoning         △           ✓          ✓✓✓                △     -
Decision-making   -           △          ✓✓                 -     ✓✓✓
Workflows         -           -          △                  △     ✓✓✓

Legend:
✓     Usable
✓✓    Recommended
✓✓✓   Strongly recommended
△     Useful in specific circumstances
-     Not applicable
```

## Practical Recommendations

### Rapid Iteration Strategy

```text
Step 1: Choose a baseline approach (5 minutes)
- Use the decision tree to select an initial technique.
- Write a minimal prompt.
- Test whether it works.

Step 2: Evaluate performance (10 minutes)
- Run the prompt on 5–10 test cases.
- Calculate the success rate.
- Identify the main failure modes.

Step 3: Make targeted improvements (20 minutes)
- Choose an optimization strategy based on the failure modes.
- Add examples or chain-of-thought prompting.
- Test again.

Step 4: Test edge cases (10 minutes)
- Test boundary conditions.
- Check unusual inputs.
- Assess consistency.

Total time: From scratch to a usable solution in 45 minutes or less.
```

### Pitfalls to Avoid

```text
❌ Pitfall 1: Starting with the most complex technique
   → Start with zero-shot prompting and add complexity gradually.

❌ Pitfall 2: Adding too many examples
   → 2–3 high-quality examples are usually enough. More can confuse the model.

❌ Pitfall 3: Ignoring input quality
   → Good RAG retrieval > a perfect prompt

❌ Pitfall 4: Sticking to one technique indefinitely
   → Reassess periodically and adjust based on actual results.

❌ Pitfall 5: Failing to define evaluation metrics
   → Without metrics, you can't tell whether your changes helped.
```

## Summary

- **Simple tasks** → Zero-shot prompting + clear instructions
- **Formatting problems** → Few-shot prompting + examples
- **Reasoning problems** → Chain of thought
- **Knowledge gaps** → RAG
- **Tasks that require action** → ReAct
- **Low accuracy** → Add examples or chain-of-thought prompting
- **High costs** → Shorten the context
- **High latency** → Stream the output or use a smaller model
