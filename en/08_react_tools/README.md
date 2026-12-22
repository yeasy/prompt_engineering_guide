# Chapter 8: ReAct and Tool Use

A language model cannot look up live data, run code, or change an external system by itself. The application describes its tools to the model, the model requests a call, and the program runs the call and returns the result. The model then decides what to do next. This chapter is about the division of work in that loop: what prompts and tool descriptions can guide, and what the program must guarantee.

Take canceling an order for a customer. The model works out which order the customer means, picks the tool, and fills in the arguments. The program decides whether the order belongs to that customer, who approves the cancellation, and how many times to retry. If those last rules exist only in the prompt, one misjudgment by the model cancels a real order.

## Chapter Map

- [8.1 The ReAct Framework: Combining Reasoning and Action](8.1_react_framework.md): How reasoning and action alternate, which tasks the paper's findings cover, and how to write a text-based loop.
- [8.2 Function Calling and Tool Integration](8.2_function_calling.md): Tool definitions, strict mode, parallel calls, returning errors, and indirect injection.
- [8.3 Connecting to External Knowledge Sources](8.3_external_knowledge.md): Prompts and limits for web search, database queries, and knowledge base retrieval.
- [8.4 Prompt Design for Agent Systems](8.4_agent_prompts.md): Four prompt templates, plus approvals, stopping conditions, and progress checks for long-running tasks.
- [8.5 Hands-On Exercises](8.5_practice.md): Write a ReAct log by hand, design a tool definition, and handle tool errors.
- [Chapter Summary](summary.md)
