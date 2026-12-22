## 本章小结

**模型根据上下文逐个生成 Token，输入的内容、所选的型号、参数和上下文长度都会影响结果；这些选择都要用自己的样本检验。**

- **工作原理（2.1）**：模型续写的是概率高的文本，不会自行核实事实，所以要给足资料，并写明信息缺失时怎么办。
- **主流模型（2.2）**：先定合格标准，再用同一组样本比较型号、推理强度和成本，并准备备用型号。
- **参数与输出控制（2.3）**：采样参数只影响变化的多少，许多推理模型已不支持；输出上限要为推理留出余量，程序要检查是否截断。
- **上下文窗口（2.4）**：能放下不等于能用好，长资料放在问题之前，只保留所需内容，并按实际长度测试。

### 延伸阅读

#### 2.1 原理与架构

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)：Transformer 的原始论文
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)：用图解说明 Transformer
- [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155)：InstructGPT 论文
- [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682) 与 [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004)：对涌现能力的两种看法

#### 2.2 主流模型

- [OpenAI](https://developers.openai.com/api/docs/models)、[Claude](https://platform.claude.com/docs/en/models/overview)、[Gemini](https://aistudio.google.com/docs/models)、[Meta](https://dev.meta.ai/docs/models)：各家官方模型目录

#### 2.3 参数与控制

- [OpenAI Chat Completions API 参考](https://developers.openai.com/api/reference/resources/chat)、[Claude Messages API 参考](https://platform.claude.com/docs/en/api/messages)：参数的取值范围和适用条件
- [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751)：提出核采样的论文

#### 2.4 上下文窗口

- [Lost in the Middle](https://arxiv.org/abs/2307.03172)：信息位置对长上下文任务的影响
- [Context Rot](https://www.trychroma.com/research/context-rot)：输入长度对 18 个模型的影响
- [Claude 上下文窗口文档](https://platform.claude.com/docs/en/build-with-claude/context-windows)：窗口的计算方式和超限处理

---

[下一章：提示词的基本结构 →](../03_prompt_structure/README.md)
