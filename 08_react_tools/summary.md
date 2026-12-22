## 本章小结

**模型决定调用什么工具、怎样填写参数，程序负责执行、授权、限额和验收；提示词只能降低出错的概率，不能代替权限控制。**

- **ReAct 框架（8.1）**：推理与行动交替进行，适合需要外部信息的任务，但并不总是优于只推理的方法。循环要有步数上限，并区分“已完成”和“达到上限”。
- **函数调用（8.2）**：严格模式约束参数结构，不保证取值正确。每个调用都要按 ID 回传结果，失败时附上具体原因；工具返回的内容可能带有注入的指令。
- **外部知识源（8.3）**：公开的实时信息用搜索，结构化数据用 SQL，私有文档用 RAG。来源冲突时，按事实的类型决定以谁为准。
- **智能体提示词（8.4）**：写清边界、停止条件和记录方式。写操作的审批绑定具体参数，长期任务的完成状态由测试核对。
- **实战练习（8.5）**：手写一次循环，设计一个工具定义，再为三种错误分别写出处理规则。

### 延伸阅读

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)：ReAct 原始论文
- [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling)：OpenAI 函数调用文档
- [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)：Claude 工具使用文档
- [Function calling with the Gemini API](https://aistudio.google.com/docs/function-calling)：Gemini 函数调用文档
- [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/)：Lilian Weng 对智能体规划、记忆和工具使用的综述

---

[下一章：检索增强生成 →](../09_rag/README.md)
