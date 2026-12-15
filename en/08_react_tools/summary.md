## Chapter Summary

ReAct agents combine reasoning with tool calls to retrieve external information and act on it. This chapter covered function calling, access to external knowledge, and the design of autonomous agents.

### Key Concepts

- **ReAct (Reason + Act)**: A framework that combines reasoning and action in a single workflow. The model explicitly states its reasoning before taking an action.
- **Function calling**: A model’s native ability to produce structured JSON for safe, reliable calls to external functions.
- **Agent**: An AI system that can perceive its environment, plan independently, select tools, and carry out multistep actions.
- **Atomic and composite tools**: Low-level functions that each perform a single task, and tools that orchestrate those functions into complex workflows.

### Key Takeaways

1. **Designing the ReAct Loop**
   - **Thought**: Analyze the current state and goal, then decide what to do next.
   - **Action**: Select a tool from the available set and generate the arguments for the call.
   - **Observation**: Parse the tool’s output and use it as context for the next round of reasoning.
   - **Loop**: Repeat the process until the model reaches a Final Answer.

2. **Function Calling Best Practices**
   - **Self-explanatory names**: Use verb–noun pairs that clearly convey the function’s purpose, such as `get_weather`.
   - **Schema descriptions**: Use Pydantic or standard JSON Schema to describe parameters, including units and bounds.
   - **Error handling**: Provide a fallback for arguments the model supplies that cannot be parsed. Return a human-readable error instead of raising an exception.

3. **Integrating Tools and Knowledge Bases**
   - **Separation of privileges**: Keep query tools separate from tools that write data to reduce security risks.
   - **Context compression**: Filter large tool outputs and pass only the essential information back to the model to avoid overwhelming its context window.

4. **Designing an Agent’s Prompt System**
   - **Capability boundaries**: Explicitly state in the system prompt what the agent may and may not do.
   - **Layered action space**: Isolate the layers of complex toolchains, such as atomic calls, sandboxed execution, and Python scripts.
   - **Self-reflection (Reflexion)**: Guide the model to identify the cause of a failed tool call and correct the error.

### Practical Checklist

- [ ] Do the tools available to the model serve distinct purposes, with little overlap?
- [ ] Does each tool parameter have a clear description and type constraints?
- [ ] Must the model explicitly output a Thought before taking an Action?
- [ ] Is there a limit on the number of reasoning steps per conversation to prevent infinite loops?
- [ ] Are high-risk operations such as deletions and payments subject to external auditing or human-in-the-loop confirmation?

### Further Reading

#### 8.1 The ReAct Framework

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) - The original ReAct paper
- [Prompting Guide: ReAct Prompting](https://www.promptingguide.ai/techniques/react) - A guide to ReAct prompting

#### 8.2 Function Calling

- [OpenAI Function Calling Guide](https://developers.openai.com/api/docs/guides/function-calling) - OpenAI’s official hands-on guide to function calling
- [Anthropic Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) - A guide to using tools with Claude

#### 8.3 Agent Architecture Design

- [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) - Lilian Weng’s authoritative survey of agents

### Coming Up Next

[Chapter 9](../09_rag/README.md) introduces retrieval-augmented generation (RAG) and shows how ReAct and tool calling can help enterprise question-answering systems ground their responses in a knowledge base and reduce hallucinations.

---

[Next Chapter: Retrieval-Augmented Generation →](../09_rag/README.md)
---

> 📝 **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
