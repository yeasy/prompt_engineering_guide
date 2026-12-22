# Appendix B: Glossary

This appendix lists common terms in prompt engineering and large language models in alphabetical order.

## A

**A2A Protocol (Agent2Agent Protocol)**
An open protocol for communication between agents, released by Google in 2025 and now managed by the Agentic AI Foundation. It defines how agents publish their capabilities, exchange messages, and deliver task results. See [Section 14.2](../14_future/14.2_multi_agent.md).

**Adaptive Thinking**
A Claude reasoning mode (`type: "adaptive"`) in which the model decides whether and how deeply to think based on the task. You can adjust it with `effort`. The default setting, and whether it can be turned off, vary by model; see [Appendix H](h_volatile_facts.md).

**Agent**
A system in which a model decides its next action based on the goal and the results so far, calling tools repeatedly until the task is done or a stopping condition is met.

**Agentic RAG**
RAG in which an agent decides whether to retrieve, what to retrieve, and whether to continue, possibly over several rounds.

**APE (Automatic Prompt Engineer)**
A method in which a model generates candidate prompts, which are then selected and improved based on evaluation results. See [Section 12.1](../12_automated_pe/12.1_auto_generation.md).

**API (Application Programming Interface)**
An interface through which programs call one another. Large language models are usually offered through APIs.

**Attention Mechanism**
The core mechanism of the Transformer. It computes how strongly the tokens in an input sequence relate to one another.

## B

**Beam Search**
A decoding strategy that keeps several of the most probable candidate sequences at each step and finally selects the one with the highest overall probability. It is common in machine translation, while chat models more often use sampling.

**Bias**
A systematic tendency in model output that may come from training data, labeling, or product design.

## C

**Chain-of-Thought**
Abbreviated as CoT. A prompting technique that has the model write out intermediate steps before the answer, used mainly for multistep tasks such as math and logic. See [Chapter 6](../06_chain_of_thought/README.md).

**ChatML**
A format that marks speaker roles and message boundaries in a conversation, used by some open-source models.

**Chunk**
A smaller segment that a RAG system creates by splitting a long document. It is the basic unit of retrieval.

**Context Engineering**
The practice of managing which information goes into each request, how it is arranged, and when it is cleared. It covers system instructions, retrieved content, tool results, memory, and more. See [Section 14.1](../14_future/14.1_context_engineering.md).

**Context Rot**
The decline in a model's ability to use information accurately as the input grows, even before it exceeds the window. See [Section 2.4](../02_llm_basics/2.4_context_window.md).

**Context Window**
The total number of tokens a model can process in one request, including input, thinking, and output.

## D

**Delimiter**
A marker that separates the parts of a prompt, such as triple quotation marks or XML tags.

## E

**Embedding**
A conversion of text or other content into a vector so that items with similar meanings are close together in vector space. Often used for retrieval.

**Extended Thinking**
A Claude feature that lets the model reason before answering. On earlier models, developers set a token budget for thinking with `budget_tokens`. Newer models use adaptive thinking instead. For support by model, see [Appendix H](h_volatile_facts.md).

## F

**Few-Shot Learning**
Providing a small number of examples in the prompt so the model can work out the task and the output format. See [Chapter 5](../05_few_shot/README.md).

**Fine-tuning**
Continuing to train a pretrained model on specific data to adapt it to a type of task.

**Function Calling**
Also called tool calling. The model generates a structured call request from the tool definitions it is given, and the application executes the call and returns the result. See [Section 8.2](../08_react_tools/8.2_function_calling.md).

## G

**Generative AI**
Artificial intelligence that can create new content such as text, images, and audio.

**Grounding**
Having a model answer from external sources that can be checked, in order to reduce hallucinations.

## H

**Hallucination**
Model output that sounds plausible but is wrong or unsupported. See [Section 11.2](../11_safety_reliability/11.2_hallucination.md).

**Harness Engineering**
The practice of building the runtime environment for an agent, including tools and permissions, context management, error recovery, safety checks, persistent state, and observability. See [Section 14.1.7](../14_future/14.1_context_engineering.md).

**HITL (Human-in-the-Loop)**
Having a person check high-risk operations or uncertain results before they are executed or published.

## I

**In-Context Learning**
A model's ability to perform a new task from the instructions and examples in a prompt without updating its parameters.

**Instruction Tuning**
Training a model on many instruction-response pairs to improve its ability to follow instructions.

## J

**JSON (JavaScript Object Notation)**
A lightweight data interchange format, often used for structured output.

## L

**LangChain**
An open-source framework for building LLM applications and agents.

**LLM (Large Language Model)**
A language model trained on large volumes of text.

## M

**MCP (Model Context Protocol)**
An open protocol that defines how AI applications connect to external tools, data, and prompt templates. Anthropic released it in 2024, and it is now managed by the Agentic AI Foundation. See [Appendix G](g_mcp_and_prompt_engineering.md).

**Meta-Prompting**
Using a prompt to generate or improve other prompts.

**MoE (Mixture of Experts)**
A model architecture that activates only some of its expert networks for each token, reducing computation.

**Multimodal**
Able to process or generate several types of data, such as text, images, and audio.

## O

**One-Shot Learning**
Providing a single example in the prompt.

## P

**Parameter**
A weight that a model learns during training. The number of parameters is often used to describe model size.

**Prefill**
Writing the beginning of the model's response in advance so that it continues in a specific format. Current Claude models no longer support this, so use structured output instead. See [Section 13.2](../13_platform_specific/13.2_anthropic_claude.md).

**Prompt**
The input sent to a model, describing the task, background, and requirements. It may include text, images, and other content.

**Prompt Caching**
A feature in which the provider stores a prompt prefix it has already processed and reuses it when a later request begins with the same prefix, reducing cost and latency. See [Section 12.5](../12_automated_pe/12.5_promptops_cost_management.md).

**Prompt Engineering**
Methods for designing, testing, and improving prompts so that a model performs a task reliably.

**Prompt Injection**
An attack that hides instructions in user input or external material to divert a model from its intended task. See [Chapter 11](../11_safety_reliability/README.md).

**PromptOps**
Managing prompts with software operations practices, including version control, evaluation, release, monitoring, and rollback.

## R

**RAG (Retrieval-Augmented Generation)**
Retrieving relevant material first and then having the model generate an answer from it. See [Chapter 9](../09_rag/README.md).

**ReAct**
Short for Reasoning and Acting. A method in which the model alternates between reasoning and action, using the result of each action in its next reasoning step. See [Chapter 8](../08_react_tools/README.md).

**RLHF (Reinforcement Learning from Human Feedback)**
A method of training a model on human preferences about its output.

**Role**
The identity or area of expertise a prompt assigns to the model, which affects the style and perspective of its responses. In an API, "role" instead identifies the sender of a message, such as system or user.

## S

**Self-Consistency**
Sampling several responses to the same question and voting on the final answer to improve reasoning accuracy. See [Section 6.3](../06_chain_of_thought/6.3_self_consistency.md).

**Structured Outputs**
A platform feature that guarantees output conforms to a specified JSON Schema. Programs still need to handle refusals, truncation, and incorrect content. See [Section 3.5](../03_prompt_structure/3.5_structured_output.md).

**System Prompt**
The overall rules and behavior set by the application developer, usually placed at the start of a conversation.

## T

**Temperature**
A parameter that controls randomness in sampling. Lower values make output more stable. Some reasoning models don't let you change it; see [Section 2.3](../02_llm_basics/2.3_parameters.md).

**Token**
The basic unit of text a model processes. It can be a word, part of a word, or a punctuation mark.

**Top-k Sampling**
Sampling at each step only from the k most probable tokens.

**Top-p Sampling (Nucleus Sampling)**
Sampling at each step only from the smallest set of tokens whose cumulative probability reaches p.

**ToT (Tree of Thoughts)**
A method that organizes reasoning as a tree and evaluates, expands, and backtracks among intermediate states. See [Section 6.4](../06_chain_of_thought/6.4_tree_of_thought.md).

**Transformer**
A neural network architecture built around attention. Most large language models are based on it.

## V

**Vector Database**
A database that stores vectors and retrieves them by similarity, often used for RAG.

**VLM (Vision-Language Model)**
A model that can understand both images and text.

## Z

**Zero-Shot Learning**
Describing a task in words without giving examples. See [Chapter 5](../05_few_shot/README.md).
