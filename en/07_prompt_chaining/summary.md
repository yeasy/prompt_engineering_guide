## Chapter Summary

**Splitting a task lets you check each step on its own, as long as the steps have clear interfaces and no failure is ever treated as success.**

- **Task decomposition (7.1)**: Establish a baseline with a single prompt and split the task only when you need to. Give each step one responsibility, clear inputs and outputs, and a way to verify it independently.
- **Design patterns (7.2)**: Choose a sequential, branching, parallel, iterative, validation, or hierarchical chain based on how the steps depend on one another. Limit the attempts in iterative and validation chains, and report failure when the limit is reached.
- **Context and state (7.3)**: Pass only what later steps need, validate each output in code before passing it on, and keep the state of long workflows in external storage.
- **Case study (7.4)**: The competitive analysis runs in six steps. Code checks intermediate results for valid JSON and required fields. A revised report is checked again, and one that still fails goes to a person.
- **Multi-turn conversations (7.5)**: Sliding windows, dynamic summaries, and structured state each involve tradeoffs, and you can combine them. Repeat important rules in the latest turn and check them in code. Use a state machine for conversations with distinct stages.
- **Exercises (7.6)**: Design a sequential chain, a parallel chain that checks for conflicts, and a flight booking conversation that updates its state on every turn.

Companion exercise: Run `python3 examples/04_prompt_chaining.py` from the root of the book's repository. Follow the outline, draft, and editing steps of the writing workflow, and find where each step uses the output of the previous one. The [sample code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/04_prompt_chaining.py) uses locally simulated responses and requires no API key.

### Further Reading

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents): Anthropic's description of prompt chaining, routing, parallelization, and other workflows
- [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents): How to build similar workflows with LangGraph
- [Least-to-Most Prompting](https://arxiv.org/abs/2205.10625): Breaking a hard problem into subproblems and solving them in order
- [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120): How performance drops over multi-turn conversations
- [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state): OpenAI's guide to managing conversation state
- [Mem0](https://github.com/mem0ai/mem0): An open source project that gives AI applications long-term memory

---

[Next Chapter: ReAct and Tool Use →](../08_react_tools/README.md)
