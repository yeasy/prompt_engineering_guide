## 本章小结

**提示词仍是起点，但系统能否稳定工作，还取决于上下文管理、任务分工和程序约束；每增加一项技术，都要用评测证明它有用。**

- **上下文工程（14.1）**：上下文越长，越容易出现中毒、分心、混淆和冲突。应按需加载，把冗长内容移到文件中，先做可逆的紧凑化，再做摘要。Harness 工程进一步管理权限、错误恢复和状态。
- **多智能体协作（14.2）**：子任务能够并行、需要隔离上下文，或工具相互冲突时，才值得拆分；前后依赖的任务拆分后可能变差。MCP 连接工具与数据，A2A 连接智能体。
- **职业发展（14.3）**：提示词能力已经分散到开发、产品、安全和业务等岗位，最有力的证明是可核实的测试数据。
- **行业应用（14.4）**：提示词写明职责、资料范围和拒绝条件；权限、合规和事实核查由程序和人负责。衡量效果时，质量与效率要同时统计。

### 延伸阅读

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)：何时用固定工作流，何时用智能体
- [Effective Context Engineering for AI Agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)：Anthropic 的上下文工程方法
- [How We Built Our Multi-Agent Research System](https://www.anthropic.com/research/multi-agent-research-system)：多智能体研究系统的设计和经验
- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296)：任务结构怎样影响多智能体的效果
- [Model Context Protocol](https://modelcontextprotocol.io/)与[A2A Protocol](https://a2a-protocol.org/latest/)：两种协议的官方文档

---

*全书正文到此结束，感谢阅读。常用模板、术语和决策树见[附录](../appendix/a_templates.md)。*
