# 附录 C：资源、工具与参考文献

本附录收录官方文档、主要论文和常用工具。产品和链接变化较快，使用前以官网为准。

## C.1 官方指南与文档

### C.1.1 OpenAI

- **[Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering)**：官方提示词指南。
- **[OpenAI Cookbook](https://developers.openai.com/cookbook)**：官方示例代码。

### C.1.2 Anthropic

- **[Claude Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)**：官方提示词最佳实践与示例。
- **[Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)**：官方互动教程，共 9 章并附练习。教程按 Claude 3 时代的模型编写，已停止维护；与最佳实践不一致时，以最佳实践为准。

### C.1.3 Google

- **[Prompt Design Strategies](https://aistudio.google.com/docs/prompting-strategies)**：Gemini API 的提示词设计指南。

## C.2 核心参考文献与研究论文

### C.2.1 基础与综述类

- **[Attention Is All You Need](https://arxiv.org/abs/1706.03762)**（Vaswani et al., 2017）：提出 Transformer 架构。
- **[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)**（Brown et al., 2020）：GPT-3 论文，展示了不更新参数、只靠提示词中的示例完成多种任务。
- **[A Systematic Survey of Prompt Engineering in Large Language Models: Techniques and Applications](https://arxiv.org/abs/2402.07927)**（Sahoo et al., 2024）：按应用领域梳理提示技术。
- **[Unleashing the Potential of Prompt Engineering for Large Language Models](https://arxiv.org/abs/2310.14735)**（Chen et al., 2023）：综述基础与高级提示技术、多模态提示和安全问题。
- **[The Prompt Report: A Systematic Survey of Prompt Engineering Techniques](https://arxiv.org/abs/2406.06608)**（Schulhoff et al., 2024）：整理了 33 个术语、58 种文本提示技术和 40 种其他模态的技术。

### C.2.2 推理与思维链

- **[Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)**（Wei et al., 2022）：提出思维链提示。
- **[Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171)**（Wang et al., 2022）：提出多次采样加多数投票的自洽性方法。
- **[Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601)**（Yao et al., 2023）：把思维链扩展为树状搜索，用于需要试探和回溯的任务。

### C.2.3 工具调用与智能体

- **[ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)**（Yao et al., 2022）：提出推理与行动交替进行的方法。

### C.2.4 自动化与评测

- **[Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910)**（Zhou et al., 2022）：提出 APE（Automatic Prompt Engineer），用模型生成并筛选指令。

### C.2.5 检索增强生成

- **[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)**（Lewis et al., 2020）：RAG 的原始论文。

## C.3 开源框架与开发工具

### C.3.1 开发框架

- **[LangChain](https://github.com/langchain-ai/langchain)**：智能体和 LLM 应用开发框架，集成了多家模型和工具；[LangGraph](https://github.com/langchain-ai/langgraph) 用于编排有状态的流程。
- **[LlamaIndex](https://github.com/run-llama/llama_index)**：数据接入和 RAG 框架，提供多种数据连接器、索引和查询引擎。
- **[DSPy](https://github.com/stanfordnlp/dspy)**：斯坦福大学发起的框架，用代码声明任务，根据评测指标自动优化提示词。
- **[Microsoft Agent Framework](https://github.com/microsoft/agent-framework)**：微软的智能体与多智能体框架，是 AutoGen 的后继项目。AutoGen 已停止维护。
- **[CrewAI](https://github.com/crewAIInc/crewAI)**：以角色和任务组织多个智能体的框架。

### C.3.2 测试与评测工具

- **[Promptfoo](https://github.com/promptfoo/promptfoo)**：开源的提示词评测和红队测试工具，用配置文件定义用例，支持模型评审。
- **[LangSmith](https://www.langchain.com/langsmith/observability)**：LangChain 的调用追踪、监控和评测平台。
- **[PromptLayer](https://www.promptlayer.com/)**：提示词版本管理、调用日志和评测平台。

比较和选用方法见 [12.3.8 节](../12_automated_pe/12.3_1_evaluation_tools.md)。

### C.3.3 向量数据库

- **[Pinecone](https://www.pinecone.io/)**：托管服务。
- **[Weaviate](https://weaviate.io/)**、**[Qdrant](https://qdrant.tech/)**：开源，可自行部署，也有托管版本。
- **[Chroma](https://www.trychroma.com/)**：开源，可嵌入应用直接运行，适合原型。
- **[pgvector](https://github.com/pgvector/pgvector)**：PostgreSQL 扩展，适合已经使用 PostgreSQL 的系统。

### C.3.4 其他项目

- **[Awesome Prompt Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering)**：社区维护的学习资源列表。
- **[prompts.chat](https://github.com/f/prompts.chat)**：社区提示词集合，原名 Awesome ChatGPT Prompts。

## C.4 实用平台与测试工具

### C.4.1 提示词测试

- **[OpenAI Playground](https://platform.openai.com/playground)**：测试 OpenAI 模型。
- **[Claude Console](https://platform.claude.com/)**：测试 Claude 模型，管理 API 密钥。
- **[Google AI Studio](https://aistudio.google.com/)**：测试 Gemini 模型，支持多模态输入。

### C.4.2 Token 计算

[OpenAI Tokenizer](https://platform.openai.com/tokenizer) 可以在网页上查看文本的切分结果。在代码中可使用 [tiktoken](https://github.com/openai/tiktoken)：

```python
# 若未安装，先执行：pip install tiktoken
import tiktoken

# GPT-4o 至 GPT-5 系列使用 o200k_base，GPT-4 和 GPT-3.5 使用 cl100k_base
encoding = tiktoken.get_encoding("o200k_base")
tokens = encoding.encode("your text")
print(len(tokens))
```

tiktoken 没有收录 GPT-6 系列，也不支持 Claude、Gemini 等其他模型。计算这些模型的用量，应使用各服务商的计数接口，见 [2.4.2 节](../02_llm_basics/2.4_context_window.md)。

### C.4.3 提示词优化

提示词优化工具的用法见 [12.2 节](../12_automated_pe/12.2_optimization_tools.md)。

## C.5 扩展学习资源

### C.5.1 在线课程

- **[ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng)**：DeepLearning.AI 与 OpenAI 合作的入门课程。
- **[Prompt Engineering Guide](https://www.promptingguide.ai/)**：DAIR.AI 维护的提示技术指南。

### C.5.2 博客与社区

- **[Lil'Log](https://lilianweng.github.io/)**：Lilian Weng 的技术博客，对智能体、提示词工程等主题有系统综述。
- **[r/PromptEngineering](https://www.reddit.com/r/PromptEngineering/)**：Reddit 上的提示词工程社区。
- **[LangChain Forum](https://forum.langchain.com/)**：LangChain 官方论坛。

### C.5.3 数据集与 Benchmark

- **[MMLU](https://arxiv.org/abs/2009.03300)**：57 项选择题任务，涵盖数学、历史、法律等学科。
- **[HumanEval](https://github.com/openai/human-eval)**：一组 Python 编程题，用单元测试判定对错。
- **[GSM8K](https://github.com/openai/grade-school-math)**：小学数学应用题，测试多步推理。
- **[SuperGLUE](https://arxiv.org/abs/1905.00537)**：一组自然语言理解任务。

这些基准发布较早，题目可能已进入训练数据，新模型的得分也往往很高，难以拉开差距。它们适合用来理解论文，不宜单独作为选型依据。

### C.5.4 持续学习

- **论文**：arXiv 的 cs.CL 和 cs.AI 分类；[Hugging Face Papers](https://huggingface.co/papers/trending) 按热度列出近期论文。
- **资讯**：[The Batch](https://www.deeplearning.ai/the-batch/)、[AI Weekly](https://aiweekly.co/)。
- **视频**：[Andrej Karpathy](https://www.youtube.com/@AndrejKarpathy) 的频道，适合了解大语言模型的原理。
