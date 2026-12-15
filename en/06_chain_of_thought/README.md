# Chapter 6 Chain-of-Thought Prompting and Enhanced Reasoning

In 2022, researchers at Google found that prompting a language model to show intermediate steps could substantially improve its performance on complex reasoning tasks. Their findings changed how researchers understood the limits of language models.

**Chain-of-thought (CoT) prompting** asks a model to explain how it reached an answer. Breaking a problem into steps can help the model solve tasks that require several linked decisions.

This chapter covers the principles, variants, and advanced applications of chain-of-thought prompting.

---

## Learning Objectives

- Understand the chapter's core concepts and when to apply them.
- Master reusable prompting and workflow patterns.
- Apply these methods to your own tasks.

## Prerequisites

- Read the previous chapter or equivalent introductory material first.
- For code examples, you should know the basics of programming and making API calls.

## Chapter Contents

- [6.1 How Chain-of-Thought Prompting Works and Why It Helps](6.1_cot_principles.md)
- [6.2 Zero-Shot and Few-Shot Chain-of-Thought Prompting](6.2_zero_few_shot_cot.md)
- [6.3 Self-Consistency and Multipath Reasoning](6.3_self_consistency.md)
- [6.4 Tree of Thoughts and Advanced Reasoning Strategies](6.4_tree_of_thought.md)
- [6.5 Reasoning Models: The Built-In Reasoning Paradigm](6.5_reasoning_models.md)
- [6.6 A Decision Framework for Reasoning Models: When to Use Them and Best Practices](6.6_reasoning_decision_framework.md)
- [6.7 Hands-On Exercises](6.7_practice.md)
- [Chapter Summary](summary.md)

---

> **📚 Further Reading**: For details on how prompts are assembled automatically in an agent loop, see [Section 10.3 of *OpenClaw: From Beginner to Expert*](https://yeasy.gitbook.io/openclaw_guide). For a discussion of how context window management affects prompt effectiveness, see [*The Definitive Guide to Context Engineering for Language Models*](https://yeasy.gitbook.io/context_engineering_guide).
