## Chapter Summary

**The model decides which tool to call and how to fill in its arguments. The program handles execution, authorization, limits, and acceptance. A prompt makes errors less likely but cannot replace access control.**

- **The ReAct framework (8.1)**: Reasoning and action alternate. This suits tasks that need outside information but does not always beat reasoning alone. Give the loop a step limit, and distinguish “done” from “limit reached.”
- **Function calling (8.2)**: Strict mode constrains the structure of arguments, not their correctness. Return a result for every call by ID, with a specific reason when it fails. Content returned by tools may carry injected instructions.
- **External knowledge sources (8.3)**: Use search for public, current information, SQL for structured data, and RAG for private documents. When sources conflict, let the type of fact decide which one prevails.
- **Agent prompts (8.4)**: State the limits, the stopping conditions, and what to record. Tie approval of a write operation to its exact arguments, and let tests confirm that a long-running task is complete.
- **Hands-on exercises (8.5)**: Write out one loop by hand, design a tool definition, and write handling rules for three kinds of errors.

### Further Reading

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629): The original ReAct paper
- [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling): OpenAI's function calling documentation
- [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview): Claude's tool use documentation
- [Function calling with the Gemini API](https://aistudio.google.com/docs/function-calling): Gemini's function calling documentation
- [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/): Lilian Weng's survey of planning, memory, and tool use in agents

---

[Next Chapter: Retrieval-Augmented Generation →](../09_rag/README.md)
