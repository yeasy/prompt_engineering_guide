# Chapter 7: Prompt Chaining and Task Decomposition

When one prompt has to organize the source material, analyze it, write a report, and check the result, it is hard to tell which part went wrong. **Prompt chaining** splits the task into several model calls. The output of each step is checked before it goes to the next one.

Splitting a task adds calls and latency, and it raises new questions. Which step failed? Can the workflow continue after a failure? How much earlier context does each step need? This chapter covers how to split a task, how to connect the steps, and how to make failures visible early. Multi-turn conversations raise the same questions about context and state, and Section 7.5 covers them.

## Chapter Map

- [7.1 The Art of Breaking Down Complex Tasks](7.1_task_decomposition.md): When to split a task, where to split it, and how finely.
- [7.2 Design Patterns for Prompt Chains](7.2_chaining_patterns.md): Six ways to connect steps, and what to do when a step fails.
- [7.3 Passing Context and Managing State](7.3_context_passing.md): What to pass between steps, where to keep state, and how to validate interfaces.
- [7.4 Case Study: Building a Multistep Workflow](7.4_case_study.md): Prompts and code for a competitive analysis report generator.
- [7.5 Managing Multi-Turn Conversations](7.5_multi_turn_dialogue.md): Compressing history, instruction drift, and state machines.
  - [7.5.4 An In-Depth Guide to Managing Conversation History](7.5_1_dialogue_best_practices.md): Implementing sliding windows, summaries, structured state, and budgets.
- [7.6 Hands-On Exercises](7.6_practice.md): A sequential chain, a parallel review, and a flight booking conversation.
- [Chapter Summary](summary.md)
