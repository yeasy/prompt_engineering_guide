## 本章小结

**提示词、检测模型和训练只能降低出错的概率；权限、审批、外发控制和引文核对由程序执行，决定了模型出错或受骗时的损失上限。**

- **提示词安全设计（11.1）**：模型不区分指令和数据，分隔符只是约定。外部内容要转义并标明来源，系统提示词按可公开的内容编写。
- **防护实战（11.1.5）**：模式匹配会漏掉改写、多语言和分片的内容，只用于告警。工具网关检查归属、参数和一次性审批，红队测试看实际发生的副作用。
- **幻觉（11.2）**：允许模型回答“不知道”，要求附上原文，再由程序核对引文和数字。意思是否相符，仍需另行核查。
- **偏见与公平性（11.3）**：只改变一项个人特征，成对比较结果，并保证样本足够大。不同的公平性指标往往不能同时满足。
- **企业级安全（11.4）**：用户身份要一直传到检索和工具，日志能还原每次操作，供应商的数据保留条款以合同为准。
- **攻击分类与防御架构（11.5）**：静态测试的结果往往过于乐观。读过不可信内容的模型，不能自行触发有后果的操作。

设计完成后，可以用一个问题检验：如果模型明天完全听从攻击者，系统还能守住什么？

### 延伸阅读

- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)：大模型应用的主要风险与对策。
- [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837)：六种智能体隔离模式和十个案例。
- [The Attacker Moves Second](https://arxiv.org/abs/2510.09023)：自适应攻击对 12 种防御的测试。
- [Prompt injection 系列文章](https://simonwillison.net/series/prompt-injection/)：Simon Willison 对提示词注入的长期跟踪。
- [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664)：从统计和评测方式解释幻觉。

---

[下一章：自动化提示词工程 →](../12_automated_pe/README.md)
