## Chapter Summary

**A RAG answer must be checkable against its sources. Retrieval supplies the evidence, the prompt says how to cite and when to refuse, the program checks the format, and evaluation finds errors in the content.**

- **Core principles (9.1)**: RAG changes what the model can see, and fine-tuning changes how it behaves. The prompt should set rules for document boundaries, evidence, citations, conflicts, and refusals.
- **Retrieval strategies (9.2)**: Hybrid search covers both meaning and exact matches, reranking filters the candidates, and rewriting completes ambiguous questions. No chunk size or number of results suits every system, so evaluate with your own questions.
- **Prompt optimization (9.3)**: Escape and number the documents before inserting them, and use one refusal sentence throughout the system. A program can find invalid or missing citations but cannot tell whether a source really supports a conclusion.
- **Advanced architectures (9.4)**: Self-RAG relies on training, CRAG handles failed retrieval, GraphRAG suits overviews of a whole corpus, and Agentic RAG suits questions that need several lookups. Use evaluation metrics to find the bottleneck before adding complexity.
- **Hands-on exercises (9.5)**: Check that citations are complete, conflicts are explained, and questions outside the documents are refused.

For practice, run `python3 examples/05_rag_retrieval.py` from the repository root. In the company policy example, identify the user's question and the documents the model receives. Check whether they support the answer. The [example code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/05_rag_retrieval.py) simulates responses locally and requires no API key.

### Further Reading

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401): The original RAG paper
- [Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval): Anthropic's tests of chunk context, hybrid search, and reranking
- [Building Performant RAG Applications for Production](https://developers.llamaindex.ai/python/framework/optimizing/production_rag/): LlamaIndex's advice on improving RAG
- [Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings): Guidance on choosing embedding models in the Claude documentation, with Voyage AI as the example
- [Ragas](https://github.com/vibrantlabsai/ragas): A RAG evaluation framework

---

[Next Chapter: Multimodal Prompt Engineering →](../10_multimodal/README.md)
