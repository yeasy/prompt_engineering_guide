# Appendix F: Decision Tree for Prompting Techniques

The basic method for choosing a technique is to start with the simplest prompt as a baseline, then add techniques one at a time based on the errors you find in testing.

## Quick Reference Decision Tree

```mermaid
flowchart TD
    Start["Start: Define the task and acceptance criteria"] --> Need{"Missing information,<br/>or an operation to perform?"}

    Need -->|Missing information| RAG["RAG"]
    Need -->|Operation| Tool["Tool calling"]
    Need -->|Neither| Format{"Will a program<br/>parse the output?"}
    RAG --> Format
    Tool --> Format

    Format -->|Yes| Schema["Structured output"]
    Format -->|No| Test{"Does a zero-shot<br/>prompt pass testing?"}
    Schema --> Test

    Test -->|Yes| Done["Done; retest regularly"]
    Test -->|No| Error{"What is the main<br/>type of error?"}

    Error -->|Format or criteria| FewShot["Few-shot"]
    Error -->|Reasoning| CoT["Chain of thought or reasoning model"]
    Error -->|Missed requirements| Chain["Prompt chain"]
    Error -->|Inconsistent answers| Vote["Self-consistency or verification chain"]

    FewShot --> Retest["Retest. If still not good enough,<br/>reassess the error type"]
    CoT --> Retest
    Chain --> Retest
    Vote --> Retest

    style Done fill:#c8e6c9
    style RAG fill:#e3f2fd
    style Tool fill:#e3f2fd
    style Schema fill:#e3f2fd
    style FewShot fill:#fff3e0
    style CoT fill:#fff3e0
    style Chain fill:#fff3e0
    style Vote fill:#fff3e0
```

You can combine techniques. A customer service system that answers warranty questions, for example, may need RAG, structured output, and a few examples.

## Detailed Decision Guide

### Step 1: Check for Information and Operations

If the model doesn't know something, no wording will supply it. First decide whether the task needs either of the following:

- **Current or private information**, such as company policies, product descriptions, or today's news: Use RAG, and require answers to be based on the retrieved documents and to cite them. See [Chapter 9](../09_rag/README.md).
- **System queries, exact calculations, or operations**: Use tool calling. The model makes the request and a program executes it. See [Chapter 8](../08_react_tools/README.md). For “What should I wear in Boston tomorrow?”, call a weather API first, then give advice based on the result.

Tasks such as explaining a concept, translating, or rewriting text the user supplies usually don't need outside information.

### Step 2: Decide on the Output Format

If a program will parse the output, use [structured output](../03_prompt_structure/3.5_structured_output.md) to guarantee the format instead of relying on examples alone. If a person will read it, describing the structure and length in the prompt is enough.

### Step 3: Test a Zero-Shot Prompt

State the task, material, and requirements clearly, without examples, and test with 10–20 representative inputs. How you evaluate depends on the type of task:

- **Tasks with clear answers**, such as classification, information extraction, and code conversion: Compare with reference answers or run tests.
- **Open-ended tasks**, such as marketing copy and brainstorming: Write scoring criteria first, then have people or a model do the grading.

### Step 4: Add Techniques by Error Type

Look at the failed samples, identify the main type of error, and add only one technique at a time:

| Error type | What you see | What to do |
|----------|----------|----------|
| Format or criteria | Inconsistent style; different judgments on edge cases | Add 3–5 examples that cover cases likely to be confused; see [Chapter 5](../05_few_shot/README.md) |
| Reasoning | Wrong calculations, overlooked conditions, conclusions that don't follow | Ask for the steps before the answer, or use a reasoning model; see [Chapter 6](../06_chain_of_thought/README.md) |
| Missed requirements | Some instructions are skipped when there are many | Remove less important requirements or split the task into a prompt chain; see [Chapter 7](../07_prompt_chaining/README.md) |
| Inconsistent answers | The same input gives different results | Sample several times and vote, or add a verification step; see [Section 6.3](../06_chain_of_thought/6.3_self_consistency.md) |
| Factual errors | Content has no supporting evidence | Go back to Step 1 and check whether the right material was retrieved |

Consider a more capable model or fine-tuning only if none of these work.

This problem suits chain-of-thought prompting because the answer depends on an intermediate step:

```text
Two trains are 100 km apart and travel toward each other at 60 km/h and 40 km/h.
A bird flies back and forth between the trains at 120 km/h until the trains meet.
How far does the bird fly?

First calculate how long it takes the trains to meet, then calculate the distance the bird flies. Write the final answer on its own line.
```

The trains meet after 1 hour, so the bird flies 120 km. Reasoning models work this out on their own and usually don't need the steps spelled out; see [Section 6.5](../06_chain_of_thought/6.5_reasoning_models.md).

## Decision Table for Common Scenarios

| Task | Where to start | If results fall short |
|------|--------|--------|
| Sentiment analysis, classification | Zero-shot, listing every category and its criteria | Add examples of edge cases such as sarcasm and mixed sentiment |
| Information extraction | Structured output, with instructions for missing values | Add examples that show where each field begins and ends |
| Factual question answering | RAG, with answers based on the documents | Improve retrieval and add citation checks |
| Math and logic problems | A reasoning model, or zero-shot chain of thought | Self-consistency; verify calculations with a program |
| Code generation | Provide the relevant code, dependencies, and tests | Feed test results back to the model for revision |
| Marketing copy | State the audience, facts, and tone | Add examples in the brand's style |
| Format conversion | Use a program for fixed rules and few-shot prompting for the rest | Add edge cases to the examples |
| Multistep operations | Tool calling, with limits on turns and permissions | Break the work into a fixed workflow |

See [Appendix A](a_templates.md) for templates. The two examples below show how to use examples to make boundaries clear.

### Information Extraction

The second example shows that a category with no matches gets an empty array:

```text
Extract the people, organizations, and locations from the text. Output only JSON.

Text: Dana Reyes is the CEO of Starsea Technologies, which is headquartered in Austin.
Result: {"people": ["Dana Reyes"], "organizations": ["Starsea Technologies"], "locations": ["Austin"]}

Text: The meeting was chaired by Omar Lind.
Result: {"people": ["Omar Lind"], "organizations": [], "locations": []}

Text: Priya Shah is an architect at Northgate Design in Denver.
Result:
```

### Natural Language to SQL

Provide the table schema. Without it, the model can only guess the names of tables and columns:

```text
Convert the question into one PostgreSQL query. Use only these tables and columns:
products(id, name, rating)
orders(id, product_id, city, amount, order_date)

Question: Find products with sales of more than $100,000 in 2024
SQL:
SELECT p.name, SUM(o.amount) AS total
FROM products p JOIN orders o ON o.product_id = p.id
WHERE o.order_date >= '2024-01-01' AND o.order_date < '2025-01-01'
GROUP BY p.id, p.name
HAVING SUM(o.amount) > 100000;

Question: Count the orders in each city
SQL:
SELECT city, COUNT(*) AS order_count FROM orders GROUP BY city;

Question: List the 5 highest-rated products
SQL:
```

## Performance Optimization Decisions

### When Costs Are Too High

Find out where the tokens go, then work on the largest share:

| Cause | What to do |
|------|------|
| The context is too long | Include only relevant content, remove or summarize the rest, and use fewer examples |
| Fixed content is sent repeatedly | Put it first and use prompt caching |
| There are many calls | Combine steps that can be done together and retest quality; cache the results of identical requests |
| The model is more capable than the task requires | Use a lightweight model such as Claude Haiku 5.5 or GPT-6 Luna for simple tasks |

### When Latency Is Too High

Measure each stage, then work on the slowest one:

| Bottleneck | What to do |
|------|------|
| Model inference | Use a faster model or lower the reasoning effort; streaming lets users see content sooner |
| Data retrieval | Optimize the index and cache common queries |
| Tool calls | Run independent calls in parallel |
| Long output | Limit the length or return results in pages |

## Practical Advice

- **Change one thing at a time**: If you change the prompt, model, and parameters together, you can't tell which change made the difference.
- **Keep failed samples**: Add them to the test set so the same problem doesn't return.
- **Test at a larger scale before launch**: 10–20 samples show only that an approach is workable. Before launch, use more data that is closer to real usage.
- **Reevaluate when you change models**: Examples and steps that used to help may no longer be needed.
