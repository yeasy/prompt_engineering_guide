## 本章小结

**写提示词，就是把模型无从得知的信息交代清楚：做什么，依据什么，结果写成什么样。交给程序使用的结果，还要由 Schema 约束、由代码校验。**

- **组成要素（3.1）**：角色、任务指令、上下文、输入数据、输出格式和示例各有用途，按需要选用，不必写全。
- **指令原则（3.2）**：写明动作、数量、标准和边界，优先说明要做什么，再根据测试结果修改。
- **上下文（3.3）**：只提供与任务有关且准确的信息，标明哪些必须遵守，材料冲突时写明以谁为准。
- **输出格式（3.4）**：逐项说明字段、类型和取值范围，样例必须合法，并与说明一致。
- **结构化输出（3.5）**：用 JSON Schema 定义字段，为信息不足留出口；先确认响应完整，再解析、校验和重试。

配套练习：在书稿仓库根目录运行 `python3 examples/01_basic_prompting.py`。对照直接提问、限定输出格式和补充背景的写法，找出每次新增的约束。[示例源码](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/01_basic_prompting.py)使用本地模拟响应，无需 API 密钥。

### 延伸阅读

- [OpenAI 提示词指南](https://developers.openai.com/api/docs/guides/prompt-engineering)和[结构化输出指南](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Anthropic 提示词最佳实践](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)和[结构化输出指南](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- [Google 提示词策略](https://aistudio.google.com/docs/prompting-strategies)和[结构化输出指南](https://aistudio.google.com/docs/structured-output)

---

[下一章：提示词设计最佳实践 →](../04_best_practices/README.md)
