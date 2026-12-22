# Appendix D: Index of Prompting Techniques by Category

This appendix groups prompting techniques into four categories by purpose. It explains what problem each category solves and what it costs, with links to the relevant chapters. For help choosing a technique for a specific task, see [Appendix F](f_decision_tree.md).

## D.1 Why a Taxonomy Matters

There are many techniques, but they address only a few kinds of problems: an unclear task, faulty reasoning, missing information or capabilities, and inconsistent results. If you identify the problem first and then choose from the matching category, you can avoid piling on techniques blindly.

Surveys classify techniques in different ways. [Sahoo et al.](https://arxiv.org/abs/2402.07927) group them by application area, such as reasoning and logic, reducing hallucination, and code generation and execution. [*The Prompt Report*](https://arxiv.org/abs/2406.06608) sorts 58 text-based techniques into six major categories, including zero-shot, few-shot, thought generation, decomposition, ensembling, and self-criticism. This book regroups them to make selection easier and adds RAG and tool use.

## D.2 A Map of Prompting Techniques

The table maps the four problems in D.1 to four categories of techniques:

| Problem | Category | Techniques | Details |
|------|------|----------|------|
| An unclear task | **Basic interaction** | Zero-shot, one-shot, few-shot | D.3.1 |
| Faulty reasoning | **Reasoning** | Chain of thought (CoT), tree of thoughts (ToT), decomposition | D.3.2 |
| Missing information or capabilities | **External capabilities** | Retrieval-augmented generation (RAG), tool use, code execution | D.3.3 |
| Inconsistent results | **Reliability** | Self-consistency, self-correction, verification chain | D.3.4 |

## D.3 Core Categories in Detail

### D.3.1 Basic Interaction Paradigms

These techniques determine whether you provide examples, and how many.

| Paradigm | Definition | Typical Use Cases | Strengths | Limitations |
|------|------|----------|------|------|
| **[Zero-shot](../05_few_shot/5.1_zero_shot_few_shot.md)** | Instructions only, no examples | General question answering, translation, summarization | Simple; uses few tokens | Inconsistent when the format or criteria are hard to describe |
| **One-shot** | One example | Format conversion | Uses few tokens and shows the format | The single example strongly affects the results |
| **[Few-shot](../05_few_shot/5.2_example_design.md)** | A few examples; start with 3–5 | Complex classification, information extraction | Shows boundaries; more consistent format | Takes up context; wrong examples mislead the model |

Try zero-shot first, and add examples if the results fall short. See [Chapter 5](../05_few_shot/README.md).

### D.3.2 Reasoning Enhancement Strategies

These techniques have the model write out or search through intermediate steps. Use them when the answer can't be reached in one step.

| Strategy | Core Mechanism | Use Cases | How to Implement It |
|------|----------|----------|-----------|
| **[Chain of thought](../06_chain_of_thought/6.1_cot_principles.md)** | Write intermediate steps before the answer | Math, logical reasoning | The phrase “Let's think step by step,” or examples that include reasoning |
| **[Tree of thoughts](../06_chain_of_thought/6.4_tree_of_thought.md)** | Generate several intermediate states, evaluate them, then expand or backtrack | Planning and puzzles that require exploration | A program controls the search and calls the model many times |
| **[Decomposition](../07_prompt_chaining/7.1_task_decomposition.md)** | Split a large task into smaller ones run in sequence | Multistep workflows | A prompt chain, with each step checked separately |

The effect of chain-of-thought prompting depends on the model and the task. In their 2022 experiments, [Wei et al.](https://arxiv.org/abs/2201.11903) found that only models with roughly 100 billion parameters or more benefited clearly. PaLM 540B's accuracy on GSM8K math problems rose from 17.9% to 56.9%. Reasoning models reason on their own and usually don't need such prompts; see [Section 6.5](../06_chain_of_thought/6.5_reasoning_models.md).

### D.3.3 Extending Capabilities with External Resources

These techniques give the model information it doesn't have or let it carry out operations.

| Technique | Problem Addressed | How It Works | Common Components |
|------|-----------|----------|----------|
| **[RAG](../09_rag/9.1_rag_principles.md)** | Missing current or private information | Retrieve relevant documents and add them to the context | Vector database, embedding model |
| **[Tool use](../08_react_tools/8.2_function_calling.md)** | Can't query systems or carry out operations | The model generates a call request, and a program executes it | Search APIs, business APIs |
| **Code execution** | Imprecise calculation, large amounts of data | The model writes code, which runs in an isolated environment | Python sandbox |

If a tool has write access, the program must validate its arguments, and a person must approve high-risk operations (human-in-the-loop, or HITL). See [Section 8.4](../08_react_tools/8.4_agent_prompts.md).

### D.3.4 Ensemble Strategies for Reliability

These techniques use repeated sampling or extra checks to limit the impact of a single bad output, at the price of higher cost and latency.

| Strategy | Core Idea | Use Cases | Costs and Limitations |
|------|----------|----------|----------|
| **[Self-consistency](../06_chain_of_thought/6.3_self_consistency.md)** | Sample several times and vote on the answer | Reasoning problems with a single, easily compared answer | Cost grows with the number of samples; the majority can be wrong |
| **[Self-correction](../06_chain_of_thought/6.4_tree_of_thought.md)** | Revise a draft based on feedback | Tasks with tests or checks to draw on, such as code | Accuracy may drop without external feedback |
| **[Verification chain](../07_prompt_chaining/7.2_chaining_patterns.md)** | Use a separate step to check whether the output passes | Extraction and generation with clear criteria | Adds at least one call; criteria must be written in advance |

If a program can check something, such as the format, a calculation, or whether a citation exists, let the program do it.

## D.4 Decision Process for Choosing a Technique

[Appendix F](f_decision_tree.md) contains a decision tree, recommended approaches for common tasks, and advice on what to do when accuracy, cost, or latency misses the target.

## D.5 How the Book’s Structure Maps to the Taxonomy

- **Fundamentals (Chapters 1–4)**: The role of prompts, model basics, basic structure, and design principles.
- **Core techniques (Chapters 5–7)**: Few-shot prompting, reasoning, and prompt chains, corresponding to D.3.1, D.3.2, and D.3.4.
- **Advanced applications (Chapters 8–11)**: Tools, RAG, and multimodal prompting, corresponding to D.3.3, along with safety and reliability.
- **Advanced topics and outlook (Chapters 12–14)**: Automation and evaluation, platform differences, context engineering, and multiple agents.

### Discussion

1. Think of the last time a model gave you a wrong answer. Which of the problems in D.1 was it, and which category of techniques would you choose from?
2. If a task lacks information and is also prone to reasoning errors, which would you fix first, and how would you verify the fix?
