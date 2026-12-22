## 本章小结

<!-- volatile-ref: openai-gpt-5.6 -->
<!-- volatile-ref: anthropic-sonnet-5 -->
<!-- volatile-ref: google-gemini-models -->

**任务说明、业务规则和示例可以跨平台共用；消息位置、推理控制、结构化输出和停止状态要按平台实现，更换模型后要重新评估。**

- **OpenAI（13.1）**：固定规则写进开发者消息，格式用 Structured Outputs 约束。从 GPT-5.6 及更早型号迁移时，先精简旧提示词，删去“逐步思考”和采样参数。
- **Claude（13.2）**：用 XML 标签分隔内容，长文档在前，问题在后。Claude Sonnet 5.6 等现行型号不接受预填充和思考 Token 预算，应改用结构化输出和 `effort`。
- **Gemini（13.3）**：说明每份材料的用途，按材料设置媒体分辨率，长资料之后再提问。生产环境选标为 Stable 的具体型号，Preview 型号只用于试验。
- **开源模型（13.4）**：聊天模板、思考开关、采样参数和上下文长度都以模型卡为准。输出异常时，先查这些配置，再改提示词。
- **跨模型策略（13.5）**：适配器负责构造请求和检查响应，保留各平台特有的参数，不把含义不同的档位合并。

平台接口经常变化。一条技巧如果只在旧教程中见过，使用前应先查官方文档。

### 延伸阅读

- [OpenAI 提示词工程指南](https://developers.openai.com/api/docs/guides/prompt-engineering)：消息角色、提示词结构和缓存。
- [Claude 提示词最佳实践](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)：XML 标签、长文档、思考和迁移建议。
- [Gemini 提示策略](https://aistudio.google.com/docs/prompting-strategies)：少样本、长上下文和参数设置。
- [Hugging Face 聊天模板指南](https://huggingface.co/docs/transformers/main/chat_templating)：开源模型的模板用法。

---

[下一章：未来趋势与展望 →](../14_future/README.md)
