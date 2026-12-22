## 本章小结

**拆分任务能让每一步单独检查，前提是步骤之间的约定明确，任何一步失败都不会被当成成功。**

- **任务分解（7.1）**：先用单个提示词建立基线，确有必要再拆分；每步职责单一、输入输出明确、可以独立验证。
- **设计模式（7.2）**：按依赖关系选择顺序、分支、并行、循环、验证或层级链；循环和验证须限制次数，达到上限时报告失败。
- **上下文与状态（7.3）**：只传后续步骤需要的信息，每步输出经代码校验后再往下传，长流程的状态存入外部存储。
- **实战案例（7.4）**：竞品分析拆成六步，中间结果校验 JSON 和必需字段；报告修订后重新质检，仍未通过则转人工处理。
- **多轮对话（7.5）**：滑动窗口、动态摘要和结构化状态各有取舍，可以组合使用；重要规则在最新一轮重申并用代码检查，阶段明确的对话用状态机管理。
- **实战练习（7.6）**：设计顺序链、带冲突检查的并行链，以及逐轮更新状态的订票对话。

配套练习：在书稿仓库根目录运行 `python3 examples/04_prompt_chaining.py`。沿写作流程追踪提纲、初稿和编辑三个步骤，找出每一步如何使用上一步的输出。[示例源码](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/04_prompt_chaining.py)使用本地模拟响应，无需 API 密钥。

### 延伸阅读

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)：Anthropic 对提示词链、路由、并行等工作流的说明
- [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：用 LangGraph 实现同类工作流
- [Least-to-Most Prompting](https://arxiv.org/abs/2205.10625)：把难题分解为子问题并依次求解
- [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120)：多轮对话中的性能下降
- [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)：OpenAI 对话状态管理指南
- [Mem0](https://github.com/mem0ai/mem0)：为 AI 应用提供长期记忆的开源项目

---

[下一章：ReAct 与工具使用 →](../08_react_tools/README.md)
