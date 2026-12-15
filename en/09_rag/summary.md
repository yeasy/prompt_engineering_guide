## Chapter Summary

RAG uses external knowledge bases to supply current information, fill gaps in domain knowledge, and reduce hallucinations. Prompts should specify how to cite the evidence for each claim.

### Key Concepts

- **Retrieval-augmented generation (RAG)**: A technique that combines information retrieval with text generation, using retrieved real-time and private data as context to improve generation.
- **Context assembly**: The process of combining retrieved chunks with the user’s original question into a complete prompt.
- **Citation**: A source reference included in the final answer to improve credibility and traceability.
- **Source-restricted answering**: A prompting technique that strictly requires the model to answer questions using only the supplied material and prohibits the use of pretrained knowledge.

### Key Takeaways

1. **RAG Fundamentals and Workflow**
   - **Indexing**: Split long documents into short chunks and convert them into vectors.
   - **Retrieval**: Use cosine similarity, BM25, or hybrid search to find chunks relevant to the user’s question.
   - **Generation**: Combine the retrieved chunks with the question and use a defensive prompt to guide answer generation.

2. **RAG Prompt Design**
   - **Source separation**: Use XML or dedicated delimiters to clearly separate reference material from instructions.
   - **Strict citations**: Instruct the model to cite the corresponding chunk ID for every sentence in its answer.
   - **Insufficient information**: Provide a standard fallback instruction: “If the supplied material is insufficient to answer the question, say you don’t know. Do not make anything up.”
   - **Conflicting information**: Instruct the model to resolve conflicts between sources based on recency, source authority, and business constraints. If it lacks grounds for choosing between sources, it should identify the conflicts in its answer.

3. **Advanced RAG Architectures**
   - **Query rewriting**: Use an LLM to rewrite the user’s conversational question as standard search terms better suited to vector matching.
   - **Multistep retrieval / routing**: Route queries to different indexes based on the type of question.
   - **Reranking**: Retrieve a large set of results, then use a cross-encoder or LLM to assess relevance in depth and rank the results.

4. **From Evaluation to Tuning**
   - Use frameworks such as RAGAS to evaluate four metrics: context precision, context recall, faithfulness, and answer relevance.
   - Dynamically adjust chunk size, the number of `Top-K` results to retrieve, and the strictness of prompt constraints based on evaluation results.

### Practical Checklist

- [ ] Are the retrieved results in the context clearly separated by delimiters?
- [ ] Does the prompt explicitly restrict the model to the supplied material?
- [ ] Have you tested whether the model honestly declines to answer when you deliberately withhold relevant material?
- [ ] Have you instructed the model to include document IDs in its answer so readers can trace claims to their sources?

For practice, run `python3 examples/05_rag_retrieval.py` from the repository root. In the company policy example, identify the user’s question and the documents the model receives. Check whether they support the answer. The [example code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/05_rag_retrieval.py) simulates responses locally and requires no API key.

### Further Reading

#### 9.1 RAG Principles and Architecture

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) - A foundational paper on RAG
- [LangChain RAG Documentation](https://docs.langchain.com/oss/python/deepagents/rag) - A guide to implementing standard RAG

#### 9.2 Advanced Prompting and Reranking Techniques

- [Advanced RAG Techniques](https://developers.llamaindex.ai/python/framework/optimizing/production_rag/) - Advanced RAG strategies from LlamaIndex
- [Anthropic Embeddings and RAG](https://platform.claude.com/docs/en/build-with-claude/embeddings) - Reference material on RAG with Claude

#### 9.3 Evaluation Frameworks

- [RAGAS: Automated Evaluation of RAG](https://github.com/vibrantlabsai/ragas) - A framework for automated RAG scoring

### Coming Up Next

[Chapter 10](../10_multimodal/README.md) explains how to design and refine prompts for images, charts, audio, and video.

---

[Next Chapter: Multimodal Prompt Engineering →](../10_multimodal/README.md)

---

> 📝 **Found an error or have a suggestion?** Submit an [Issue](https://github.com/yeasy/prompt_engineering_guide/issues) or [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
