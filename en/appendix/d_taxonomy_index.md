# Appendix D: Index of Prompting Techniques by Category

Several years of rapid development in prompt engineering have produced a wide range of techniques and methods. A clear taxonomy helps readers understand and apply them. Drawing on the recent survey by [Sahoo et al. (2024)](https://arxiv.org/abs/2402.07927), this appendix presents a systematic classification of prompting techniques for large language models.

## D.1 Why a Taxonomy Matters

The proliferation of techniques such as *CoT*, *ReAct*, and *RAG* can confuse beginners. A taxonomy helps readers:

1.  **See the big picture** by understanding how techniques relate to and differ from one another.
2.  **Choose a technique** by matching the category to the task requirements.
3.  **Learn systematically** by following a clear sequence as they develop each skill.

## D.2 A Map of Prompting Techniques

Prompting techniques can be classified along three main dimensions: **interaction paradigms**, **application strategies**, and **execution mechanisms**.

```mermaid
mindmap
  root((Taxonomy of<br/>Prompting Techniques))
    Interaction Paradigms
      Zero-Shot
      Few-Shot
      Chain-of-Thought
    Application Strategies
      Decomposition
        Task Decomposition
        Step-by-Step Reasoning
      Ensemble
        Self-Consistency
        Voting Across Multiple Paths
      Augmentation
        Retrieval-Augmented Generation RAG
        Tool Use
    Execution Mechanisms
      Code Generation PAL
      Self-Correction
```

*Figure D-1: Taxonomy of Prompt Engineering Techniques*

## D.3 Core Categories in Detail

### D.3.1 Basic Interaction Paradigms

These basic forms of prompting determine how the model learns from examples.

| Paradigm | Definition | Typical Use Cases | Strengths | Limitations |
|------|------|----------|------|------|
| **[Zero-Shot](../05_few_shot/5.1_zero_shot_few_shot.md)** | Ask directly without examples | General question answering, translation, summarization | Simple and fast, with low token costs | Inconsistent results on complex tasks |
| **One-Shot** | Provide a single example | Format conversion, simple classification | Balances performance and cost | Results depend heavily on the example |
| **[Few-Shot](../05_few_shot/5.1_zero_shot_few_shot.md)** | Provide 2–6 examples | Complex classification, information extraction | Greater control over results and consistent formatting | Takes up space in the context window |

For sufficiently standardized tasks such as translation, try zero-shot prompting first. If the task requires a specific output format or special handling of edge cases, gradually increase the number of examples. See [Chapter 5](../05_few_shot/README.md).

### D.3.2 Reasoning Enhancement Strategies

For complex tasks that require logical reasoning, these strategies guide the model to show its reasoning process.

| Strategy | Core Mechanism | Best Use Cases | Example Prompt |
|------|----------|----------|-----------|
| **[Chain-of-Thought](../06_chain_of_thought/6.1_cot_principles.md)** | Show intermediate steps explicitly | Mathematical calculations, logical reasoning | “Let’s think step by step.” |
| **[Tree-of-Thought](../06_chain_of_thought/6.4_tree_of_thought.md)** | Explore multiple reasoning paths | Creative problems, planning tasks | “List 3 possible approaches.” |
| **Decomposition** | Break a large problem into subproblems | Complex workflows, multistep tasks | “First... then... finally...” |

These strategies all **make implicit reasoning explicit**. Research suggests that chain-of-thought prompting primarily benefits language models with roughly 100B parameters or more. The size of the improvement varies by task. For example, in experiments by [Wei et al. 2022](https://arxiv.org/abs/2201.11903), PaLM 540B’s accuracy on GSM8K rose from 17.9% to 56.9%. See [Chapter 6](../06_chain_of_thought/README.md) and [Chapter 7](../07_prompt_chaining/README.md).

### D.3.3 Extending Capabilities with External Resources

These techniques address limits in a model’s knowledge and capabilities by giving it access to real-time information and the means to perform specific actions.

| Technique | Problem Addressed | How It Works | Typical Tools |
|------|-----------|----------|----------|
| **[RAG](../09_rag/9.1_rag_principles.md)** | Knowledge cutoff, lack of access to private data | Retrieve relevant documents and add them to the context | Vector databases, embedding models |
| **[Tool Use](../08_react_tools/README.md)** | Inability to perform calculations or take actions | Call external APIs to perform tasks | Search engines, calculators, code interpreters |
| **Code Execution** | Complex calculations, data processing | Generate and execute code | Python sandboxes, Jupyter |

Choose a technique based on what the task requires:
- Current information or private knowledge → RAG ([Chapter 9](../09_rag/README.md))
- Precise calculations or external actions → Tool Use ([Chapter 8](../08_react_tools/README.md))
- Complex data processing → Code Execution ([Chapter 8](../08_react_tools/README.md))

### D.3.4 Ensemble Strategies for Reliability

These strategies improve output consistency and accuracy through verification across multiple paths and self-review.

| Strategy | Core Idea | Use Cases | Cost Considerations |
|------|----------|----------|----------|
| **[Self-Consistency](../06_chain_of_thought/6.3_self_consistency.md)** | Sample multiple times and take a majority vote | Math problems, logical reasoning | Requires multiple API calls |
| **Self-Correction** | Review and correct the output after generation | Code generation, fact-checking | Adds a round of conversation |
| **Verification Chain** | Use independent verification steps | Critical business decisions | Requires designing verification logic |

These strategies all **use redundancy to improve reliability instead of relying on a single output**. See [Chapter 6](../06_chain_of_thought/README.md) and [Chapter 7](../07_prompt_chaining/README.md).

## D.4 Decision Process for Choosing a Technique

Use the following process to choose a technique for a specific task:

```mermaid
flowchart TD
    Start["Begin task analysis"] --> Q1{"Is current or private knowledge required?"}
    Q1 -->|Yes| RAG["Use RAG"]
    Q1 -->|No| Q2{"Does the task require specific actions?"}
    Q2 -->|Yes| Tool["Use tools"]
    Q2 -->|No| Q3{"Is multistep reasoning required?"}
    Q3 -->|Yes| CoT["Use chain-of-thought prompting"]
    Q3 -->|No| Q4{"Are there strict output format requirements?"}
    Q4 -->|Yes| FewShot["Use few-shot prompting"]
    Q4 -->|No| ZeroShot["Use zero-shot prompting"]

    RAG --> Q5{"Is high reliability required?"}
    Tool --> Q5
    CoT --> Q5
    FewShot --> Q5
    ZeroShot --> Q5

    Q5 -->|Yes| Ensemble["Add consistency checks"]
    Q5 -->|No| Done["Complete the design"]
    Ensemble --> Done
```

*Figure D-2: Decision Process for Choosing a Prompting Technique*

## D.5 How the Book’s Structure Maps to the Taxonomy

The chapters follow a general progression from basic to advanced topics:

- **Fundamentals (Chapters 1–4)** cover the role of prompt engineering, model fundamentals, basic prompt structure, and design principles.
- **Techniques (Chapters 5–7)** examine few-shot prompting, chain-of-thought prompting, and other reasoning enhancement strategies in depth.
- **Applications (Chapters 8–11)** explore tool use, RAG, multimodal techniques, and other ways to extend model capabilities, along with security and reliability.
- **Advanced Topics (Chapters 12–14)** focus on automation, platform differences, and future integration strategies.

### Discussion

1. Use the taxonomy above to analyze a requirement you recently encountered in an AI application. Which technical approach should you choose?
2. If your budget allowed you to study only one category in depth, would you prioritize reasoning enhancement or extending capabilities with external resources? Why?
