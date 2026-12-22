## 本章小结

<!-- volatile-ref: openai-gpt-5.6 -->
<!-- volatile-ref: anthropic-sonnet-5 -->
<!-- volatile-ref: anthropic-fable-access -->
<!-- volatile-ref: google-gemini-models -->

提示词工程的基本原则（清晰、具体、提供示例等）对所有模型通用，但各主流模型的后训练策略（RLHF 机制、数据集差异、安全对齐强度）不同，在提示词的细微偏好上存在显著差异。本章分析了 OpenAI GPT、Anthropic Claude、Google Gemini 以及典型开源模型的提示词偏好，并给出各平台的优化策略。

### 关键概念

- **平台方言 (Platform Dialects)**：不同平台对于高亮、隔离、推理引导等指令的特殊格式偏好（如 Claude 的 XML 与 GPT 的 Markdown）。
- **预填充 (Prefilling)**：在支持的 API 中，预先写入 `Assistant` 角色的开头内容以强制模型按某种特定格式继续回答。**注：Claude Fable 5.2 / Fable 5.1 / Fable 5 / Mythos 5 / Mythos Preview / Opus 5.6 / Opus 5.5 / Opus 5 / Opus 4.8 / Opus 4.7 / Opus 4.6 / Sonnet 5.6 / Sonnet 5.5 / Sonnet 5 / Sonnet 4.6 / Haiku 5.5 已停止支持 prefill 并返回 400；Sonnet 4.5 仍是官方 Messages 文档中的 prefill 示例模型。详见 [13.2 节](13.2_anthropic_claude.md)。**
- **聊天模板 (Chat Template)**：开源模型中用于区分系统指令、用户提问和助手回复的特定词元结构（如 Llama 3 的 `<|start_header_id|>`）。

### 核心要点

1. **OpenAI GPT 系列（GPT-6.3 Astra / GPT-6.2 Sol / GPT-6.1 Terra / GPT-6 Luna，上一代 GPT-5.6 Sol / Terra / Luna，以及兼容期模型）**
   - **Markdown 亲和**：对 Markdown 的层级结构理解最佳，极其适合使用带有 `##` 和代码块的结构化提示词。
   - **JSON Schema 与结构化输出**：拥有最成熟和严格的 Structured Outputs（结构化输出）机制。
   - **系统提示词服从度极高**：对 `system` 角色的指令具有最高的服从性，适合放置极其严厉的行为约束。

2. **Anthropic Claude 系列 (Claude Fable 5.2, Claude Opus 5.6, Claude Sonnet 5.6, Claude Haiku 5.5)**
   - **XML 标签偏好**：官方强烈推荐用 `<document>` 等 XML 标签区分数据源、划定指令范围。
   - **长上下文支持**：Fable 5.2、Opus 5.6、Sonnet 5.6 以及 Fable 5.1、Fable 5、Opus 5.5、Sonnet 5.5、Sonnet 5、Opus 4.8 等 Legacy 型号支持 1M 上下文；Fable 5 已于 2026-07-01 恢复访问。在极长文本中仍要明确任务、证据边界和截断策略，成本评估需按目标模型的官方价格页和 token counting 结果测算。
   - **预填充兼容性收窄**：仍可用的 Claude 4.5 代模型（Opus 4.5、Haiku 4.5，以及在仍提供它的第三方平台上的 Sonnet 4.5（Claude API 已于 2026-11-30 退役））可用预填充技巧（提供大括号 `{` 作为 Assistant Response 开头）控制 JSON 输出，但 Claude Fable 5.2、Fable 5.1、Fable 5、Mythos 5、Mythos Preview、Opus 5.6、Opus 5.5、Opus 5、Opus 4.8、Opus 4.7、Opus 4.6、Sonnet 5.6、Sonnet 5.5、Sonnet 5、Sonnet 4.6、Haiku 5.5 已停止支持 prefill 并返回 400。新项目请优先评估 Structured Outputs、System Prompt 或 `output_config.format`（详见 13.2 节）。

3. **Google Gemini 系列 (Gemini 4 Carbon / Gemini 4 Neon / Gemini 4 Argon / Gemini 4 Hydrogen / Gemini 3.8 Flash / Gemini 3.6 Flash / Gemini 3.1 Pro Preview)**
   - **稳定与预览要分开**：Google 模型页的 Gemini 4 一代推理模型为 `Gemini 4 Carbon`（能力最强）、`Gemini 4 Neon`、`Gemini 4 Argon`（已于 2026-12-01 宣布弃用）与 `Gemini 4 Hydrogen`，将上一代 `Gemini 3.8 Flash` 与 `Gemini 3.6 Flash` 标为 Stable，将 `Gemini 3.1 Pro Preview` 标为 Preview，`Gemini 3.7 Flash` 与 `Gemini 3.5 Flash` 已弃用；生产默认优先使用稳定型号，预览型号更适合前沿验证和能力评估。
   - **超长上下文强项**：Gemini 3.6 Flash、Gemini 3.5 Flash 与 Gemini 2.5 Pro / Flash / Flash-Lite 的官方模型页都列出 1,048,576 输入 token；Gemini 3.x 预览或最新别名的限制应以最新模型页为准。
   - **原生多模态混合交织**：非常擅长交错排列的处理，如 `[文本指令] -> [视频帧] -> [表格文本] -> [音频轨]` 的穿插式推理。

4. **开源模型策略（Llama / Qwen 等）**
   - **精确的模板闭环**：不严格按开发者训练时的 Jinja2 或特定 Token 模板组装输入，会导致输出格式错乱和严重幻觉。
   - **提纯与去冗余**：小模型（如 7B/8B）在长提示词下更容易“中间迷失”（[Lost in the Middle](../09_rag/9.2_retrieval_strategies.md)）与注意力稀释，待处理的文本会被淹没在背景叙述里。因此必须去掉客套寒暄，只保留最核心、直接的动作动词，并把待处理文本放在开头或结尾。

### 实践检查清单

- [ ] 是否在切换底层模型后，重新评测甚至重写了基于前一个模型调优的超长系统提示词？
- [ ] 在调用 Claude API 时，是否将其长参考资料用 XML 切实包裹并在 User prompt 中进行了引用？
- [ ] 如果需要在应用中无缝兼容多个大厂模型，是否在架构侧准备了可以统一抹平并动态切换语言方言（如 LangChain PromptTemplate）的中间件？
- [ ] 测试开源模型时，是否确保应用代码拼装的输入完全匹配官方公布的对话模板（Chat Template）？

### 延伸阅读

#### 13.1 OpenAI 与结构化输出

- [OpenAI Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI 官方最佳实践
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) - 结构化输出技术文档

#### 13.2 Claude 与长文本/XML 技巧

- [Claude Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) - 强烈推荐，Claude 官方互动式提示词教程
- [Claude Long Context Window Tips](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) - 处理超长文档的使用技巧

#### 13.3 Gemini 原生混合技巧

- [Google Gemini API Cookbook](https://github.com/google-gemini/cookbook) - 涵盖各种多模态提示词的配方与范例

#### 13.4 开源模型提示词范例

- [HuggingFace Chat Templates Guide](https://huggingface.co/docs/transformers/main/chat_templating) - 开源模型对话模板深入解析

### 下一章预告

最后一章[第十四章](../14_future/README.md)跳出具体技术细节，探讨未来一两年内提示词工程的走向（基于 Agent 系统的 Context Engineering 将逐渐替代单点 Prompt Engineering），以及工程师在这一快速变化领域中的职业发展路径。

---

[下一章：未来趋势与展望 →](../14_future/README.md)
---

> 📝 **发现错误或有改进建议？** 欢迎提交 [Issue](https://github.com/yeasy/prompt_engineering_guide/issues) 或 [PR](https://github.com/yeasy/prompt_engineering_guide/pulls)。
