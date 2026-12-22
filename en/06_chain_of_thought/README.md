# Chapter 6: Chain-of-Thought Prompting and Enhanced Reasoning

Ask a model for the answer to a problem that takes several steps, and it will often get it wrong. Have it write out the steps first, and accuracy usually improves. This is chain-of-thought (CoT) prompting. With reasoning models, much of this work moved inside the model, and the job of the prompt changed with it.

This chapter addresses three questions. Which tasks benefit from more reasoning? Should you get it through the prompt or by using a reasoning model? And do the extra tokens and time buy better results? The first four sections cover chain-of-thought prompting and its extensions. Sections 6.5 and 6.6 cover how to use and choose reasoning models.

## Chapter Map

- [6.1 How Chain-of-Thought Prompting Works and Why It Helps](6.1_cot_principles.md): Why it works, which tasks it helps, and how far to trust the visible reasoning.
- [6.2 Zero-Shot and Few-Shot Chain-of-Thought Prompting](6.2_zero_few_shot_cot.md): When to add a trigger phrase and when to provide worked examples.
- [6.3 Self-Consistency and Multipath Reasoning](6.3_self_consistency.md): Sampling several answers and voting, including how to handle ties and parsing failures.
- [6.4 Tree of Thoughts and Advanced Reasoning Strategies](6.4_tree_of_thought.md): Branching, evaluation, and pruning, and the limits of self-revision.
- [6.5 Reasoning Models: The Built-In Reasoning Paradigm](6.5_reasoning_models.md): How to prompt reasoning models and control how much they reason.
- [6.6 A Decision Framework for Reasoning Models: When to Use Them and Best Practices](6.6_reasoning_decision_framework.md): Using evaluations to decide whether you need a reasoning model, and escalating only when necessary.
- [6.7 Hands-On Exercises](6.7_practice.md): Five exercises with points to check.
- [Chapter Summary](summary.md)
