## 本章小结

**RAG 的回答要能对照资料检查：检索提供依据，提示词规定怎样引用和拒答，程序核对格式，评测发现内容错误。**

- **基本原理（9.1）**：RAG 改变模型能看到的资料，微调改变模型的行为。提示词要规定资料的边界、依据、引用、冲突和拒答。
- **检索策略（9.2）**：混合检索兼顾语义和精确匹配，重排筛选候选，改写补全含糊的问题。分块大小和检索数量没有通用值，要用自己的问题评测。
- **提示词优化（9.3）**：资料写入前转义并编号，拒答语全系统统一。程序能发现编号错误和缺失，不能判断引用是否真正支持结论。
- **高级架构（9.4）**：Self-RAG 依靠训练，CRAG 处理检索失败，GraphRAG 适合概括整个语料库，Agentic RAG 适合多步查询。先用评估指标找出瓶颈，再决定是否增加复杂度。
- **实战练习（9.5）**：分别检查引用是否齐全、冲突是否说明、资料之外的问题是否拒答。

配套练习：在书稿仓库根目录运行 `python3 examples/05_rag_retrieval.py`。在公司政策问答示例中，分别找出提供给模型的资料和用户问题，检查资料是否足以支持答案。[示例源码](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/05_rag_retrieval.py)使用本地模拟响应，无需 API 密钥。

### 延伸阅读

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)：RAG 原始论文
- [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)：Anthropic 对分块背景、混合检索和重排效果的测试
- [Building Performant RAG Applications for Production](https://developers.llamaindex.ai/python/framework/optimizing/production_rag/)：LlamaIndex 的 RAG 优化建议
- [Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings)：Claude 文档中的嵌入模型选用说明，以 Voyage AI 为例
- [Ragas](https://github.com/vibrantlabsai/ragas)：RAG 评估框架

---

[下一章：多模态提示词工程 →](../10_multimodal/README.md)
