# Chapter 7 Prompt Chaining and Task Decomposition

When a workflow is too complex for a single prompt, **prompt chaining** passes the output of one model call to the next as input.

Each prompt handles a smaller task. This division can improve accuracy at each step and makes the workflow easier to control and debug.

This chapter explains how to break down tasks, choose a chaining pattern, and build reliable multistep workflows.

---

## Chapter Objectives

- Understand the chapter’s core concepts and when to apply them
- Master reusable prompt and workflow patterns
- Apply these methods to your own tasks

## Prerequisites

- Read the previous chapter or equivalent introductory material first
- For code examples, have a basic understanding of programming and API calls

## Chapter Contents

- [7.1 The Art of Breaking Down Complex Tasks](7.1_task_decomposition.md)
- [7.2 Design Patterns for Prompt Chains](7.2_chaining_patterns.md)
- [7.3 Passing Context and Managing State](7.3_context_passing.md)
- [7.4 Case Study: Building a Multistep Workflow](7.4_case_study.md)
- [7.5 Managing Multiturn Conversations](7.5_multi_turn_dialogue.md)
  - [7.5.4 An In-Depth Guide to Managing Conversation History](7.5_1_dialogue_best_practices.md)
- [7.6 Hands-On Exercises](7.6_practice.md)
- [Chapter Summary](summary.md)
