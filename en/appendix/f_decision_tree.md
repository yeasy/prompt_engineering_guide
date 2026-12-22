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

These include classification, information extraction, factual question answering, and code conversion. Examples are “Is the sentiment of this review positive or negative?”, “Extract people's names from the text,” and “Convert this function from JavaScript to Python.” They have a reference answer or a verifiable result, so test cases are easy to write and automated metrics can measure performance.

#### Open-Ended Generation Tasks

These include creative writing, brainstorming, marketing copy, and open conversation. Examples are “Write marketing copy for this product” and “Brainstorm 10 new product concepts.” There is no single “correct” answer. Quality assessments are more subjective, value creativity and variety, and usually require human review or a scoring rubric.

### Level 2: Assess Complexity

**Question: How complex is the reasoning the task requires?**

#### Simple Tasks → Zero-Shot Prompting

If the task takes a single step, the instruction is clear, and the formatting requirements are simple, write the instruction directly:

```text
Translate the following sentence into French:
"I like this movie."
```

Simple translations are generally consistent, but you should still spot-check them against the quality standards for the target language.

#### Moderately Complex Tasks → Few-Shot Prompting + Chain of Thought

When the output format is unusual or the rules are hard to put into words, use examples to show how inputs map to outputs. If the task also needs simple reasoning, write out the reasoning steps in the examples.

```text
Extract entities from the text. Use JSON format.

Examples:
Input: Zhang San is a doctor who lives in Beijing.
Output: {"name": "Zhang San", "occupation": "doctor", "location": "Beijing"}

Input: Li Si works in Shanghai and is a lawyer.
Output: {"name": "Li Si", "occupation": "lawyer", "location": "Shanghai"}

Input: Wang Wu is a programmer who works at an internet company in Hangzhou.
Output:
```

The quality of the examples directly affects the results. Evaluate performance on a representative sample set before deployment.

#### Complex Tasks → Chain of Thought

When the answer can't be reached in one step and intermediate steps affect the conclusion, break the problem down:

```text
Two trains are 100 km apart and travel toward each other at 60 km/h and 40 km/h.
A bird flies back and forth between the trains at 120 km/h until the trains meet.
How far does the bird fly?

Think step by step:
1. First, calculate the relative speed of the two trains.
2. Then, calculate the time until they meet.
3. Finally, use that time and the bird's speed to calculate the distance.

Answer:
```

Compare results on the same test set to see whether this helps. Reasoning models work through the steps on their own and usually don't need to be asked to think step by step. See [6.5 Reasoning Models](../06_chain_of_thought/6.5_reasoning_models.md).

### Level 3: Determine Whether External Knowledge Is Needed

**Question: Does the task require information beyond the model’s training data?**

#### No External Knowledge Needed → Prompting Alone

The model's existing knowledge is enough to explain concepts, write general-purpose code, translate between languages, and answer general knowledge questions. You don't need up-to-date information or a proprietary knowledge base.

#### External Knowledge Needed → Retrieval-Augmented Generation (RAG)

Use retrieval-augmented generation when you need up-to-date information (news, stock prices), proprietary material (company documents, product descriptions), or accurate source citations. For a question such as “What is our latest product policy?”, the workflow is as follows:

1. The system uses the question to retrieve relevant documents from the knowledge base.
2. It passes the retrieved documents to the model as context.
3. The model answers from those documents and cites its sources.

RAG usually reduces factual errors. Measure actual accuracy on an evaluation set specific to your business.

### Level 4: Interaction and Action

**Question: Does the model need to perform operations or call external systems?**

#### Information Generation Only → Standard Prompting

Question answering, content generation, and analysis need only text output, so no tools are required. An example is “Analyze this financial statement and summarize the key findings.”

#### Action Required → ReAct + Tool Calling

To query APIs, perform calculations, access systems, or complete multistep workflows, list the available tools and let the model decide when to call them in a thought-action-observation loop:

```text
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
```

## Decision Tables for Common Use Cases

This table gives a starting approach for each type of task. Sample prompts follow.

| Task | Zero-shot | Few-shot | Other techniques | Recommendation |
|------|--------|--------|----------|----------|
| Sentiment analysis | Suits simple positive/negative/neutral classification | Suits mixed feelings and sarcasm | Chain of thought is usually unnecessary | Start with zero-shot and add examples if accuracy falls short |
| Named entity recognition | Suits only obvious entities | Examples define entity types | Chain of thought when relationships between entities are complex | Few-shot with JSON output |
| Factual QA | Works for common questions | Keeps formatting consistent | RAG | RAG, with answers based on the documents |
| Open-ended QA | Works for general knowledge | Helpful but optional | Chain of thought | Chain of thought |
| Code generation | Works for simple cases | Examples show the coding style | A model that is strong at code | Few-shot with code format requirements |
| Marketing copy | The style may be off | Examples define style and tone | Role assignment | Role assignment plus few-shot |
| Format conversion | Suits only simple formats | Gives the most consistent results | — | 3–5 high-quality examples |

### Classification

Simple sentiment classification can use zero-shot prompting:

```text
Classify the following review as positive, negative, or neutral.

Review: "This movie was boring and a waste of my time."
Classification:
```

### Information Extraction

Use an example to show the entity types and output format:

```text
Extract people, locations, and organizations from the text.

Example:
Text: "Wang Fang is the CEO of Xinghai Technology, which is headquartered in Hangzhou."
Result: {"person": "Wang Fang", "organization": "Xinghai Technology", "location": "Hangzhou"}

Text: "Chen Ming is an architect at the Qingyang Design Institute in Chengdu."
Result:
```

### Question Answering Systems

For factual questions, restrict the evidence and say how to respond when the documents contain no answer:

```text
[Retrieved context documents]

Question: How long is the product warranty?

Answer the question based on the documents above. If they contain no relevant information, state "The documents do not mention this."
```

### Code Generation

Put both the requirements and the desired coding style in the prompt:

```text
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
```

### Content Generation

The role sets the perspective, and the example shows the tone and length:

```text
You are an experienced marketing professional who specializes in writing e-commerce product descriptions.

Tone: Enthusiastic, professional, concise
Length: 35–50 words

Example:
Product: Wireless headphones
Description: "Go hands-free! These wireless headphones use the latest active
noise cancellation technology to deliver clear sound in any environment.
Enjoy up to 12 hours of battery life and a quick charge in just 15 minutes.
Ideal for work, exercise, and travel."

Product: Smartwatch
Description:
```

### Data Transformation

Use examples to cover common query types, and keep field names consistent across them:

```text
Convert natural language into SQL queries.

Examples:
Input: "Find products with sales over 100,000 in 2024."
Output: SELECT * FROM products WHERE sales > 100000 AND year = 2024;

Input: "Count the orders for each city."
Output: SELECT city, COUNT(*) as order_count FROM orders GROUP BY city;

Input: "List the 5 highest-rated products in 2024."
Output:
```

## Performance Optimization Decisions

### When Accuracy Falls Short

Review the failed samples, identify the type of error, then choose a remedy:

| Problem type | Symptom | Recommended approach |
|----------|----------|----------|
| Formatting error | Inconsistent output format | Few-shot + format template |
| Logical error | Reasoning goes off track | Chain of thought |
| Knowledge error | Wrong answers or hallucinations | RAG + verification |
| Style mismatch | Wrong tone | Role assignment + examples |

If none of these work, consider a more capable model or fine-tuning.

### When Costs Are Too High

Find out where the tokens go, then address the largest share first:

| Cause | What to do |
|------|------|
| Context is too long | Pass in only the relevant retrieved content, and remove or summarize the rest. Tighten the wording and keep only necessary examples |
| Multiple calls | Combine steps that can run together, then retest quality |
| Repeated computation | Cache results. Use prompt caching for a fixed system prompt |
| Model exceeds the task's needs | Use a lightweight model for small tasks, such as Claude Haiku or GPT-6 Luna |

### When Latency Is Too High

Measure how long each stage takes, then address the slowest one:

| Bottleneck | What to do |
|------|------|
| Model inference | Use a smaller model. Stream the output so users see content sooner |
| Data retrieval | Index the vector database and cache common queries |
| Tool calls | Run independent calls in parallel and combine calls where possible |
| Long output | Limit the length or paginate. Precompute answers to common questions |

## Technique Selection Matrix

“Strongly recommended,” “Recommended,” and “Usable” are in descending order. “Depends” means useful only under specific conditions, and “—” means not applicable.

| Task | Zero-shot | Few-shot | Chain of thought | RAG | ReAct |
|------|--------|--------|--------|-----|-------|
| Classification | Usable | Recommended | Depends | — | — |
| Extraction | Depends | Strongly recommended | Depends | Depends | — |
| QA | Usable | Usable | Recommended | Strongly recommended | — |
| Generation | Recommended | Usable | — | — | — |
| Reasoning | Depends | Usable | Strongly recommended | Depends | — |
| Decision-making | — | Depends | Recommended | — | Strongly recommended |
| Workflows | — | — | Depends | Depends | Strongly recommended |

## Practical Recommendations

### Rapid Iteration Strategy

For a simple task, you can build a first version in under an hour:

1. **Choose a baseline (about 5 minutes)**: Use the decision tree to select an initial technique, write a minimal prompt, and confirm that it runs.
2. **Evaluate performance (about 10 minutes)**: Run it on 5–10 test cases, calculate the success rate, and note the main failure modes.
3. **Make targeted improvements (about 20 minutes)**: Add examples, chain-of-thought prompting, or other techniques to address those failures, then test again.
4. **Test edge cases (about 10 minutes)**: Check boundary conditions and unusual inputs, and run the prompt several times to see whether results are consistent.

This version shows only that the approach is feasible. Evaluate it on a larger, more representative sample before deployment.

### Pitfalls to Avoid

- **Starting with the most complex technique**: Begin with zero-shot prompting and add complexity only when needed.
- **Adding too many examples**: 3–5 high-quality examples are usually enough. More of them use tokens with diminishing returns.
- **Ignoring input quality**: If retrieval returns the wrong material, no prompt can make up for it.
- **Sticking to one technique indefinitely**: Reassess after changing models or data.
- **Failing to define evaluation metrics**: Without metrics, you can't tell whether your changes helped.

## Summary

- **Simple tasks** → Zero-shot prompting + clear instructions
- **Formatting problems** → Few-shot prompting + examples
- **Reasoning problems** → Chain of thought
- **Knowledge gaps** → RAG
- **Tasks that require action** → ReAct
- **Low accuracy** → Add examples or chain-of-thought prompting
- **High costs** → Shorten the context
- **High latency** → Stream the output or use a smaller model
