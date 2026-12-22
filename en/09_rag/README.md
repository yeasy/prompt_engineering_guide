# Chapter 9: Retrieval-Augmented Generation

Retrieval-augmented generation (RAG) first finds relevant passages in external documents, then has the model answer from them. Retrieval determines what the model can see. The prompt determines how the model uses it. A prompt cannot recover what retrieval missed, and even with the right documents, a model may mix in its own memory or cite a source number that does not exist.

This chapter asks how to make every answer checkable against its sources. If an employee asks how many days they have to file an expense claim, a good answer gives the number of days with a source number. If the documents do not say, the answer is an agreed refusal sentence. A program can check that the source number is valid and that the refusal matches exactly.

## Chapter Map

- [9.1 Core Principles of RAG Systems](9.1_rag_principles.md): What RAG and fine-tuning each solve, and which rules a RAG prompt needs.
- [9.2 Advanced Retrieval Strategies and Context Assembly](9.2_retrieval_strategies.md): Hybrid search, reranking, query transformation, chunking, and the order of documents.
- [9.3 Prompt Optimization for RAG Systems](9.3_rag_prompt_optimization.md): How to put documents in a prompt and check citations and refusals in code, with a complete example.
- [9.4 Advanced RAG Architectures and Emerging Trends](9.4_advanced_rag.md): How Self-RAG, CRAG, GraphRAG, and Agentic RAG work, when they apply, and how to evaluate a RAG system.
- [9.5 Hands-On Exercises](9.5_practice.md): Design a citation format, handle conflicting documents, and test refusals.
- [Chapter Summary](summary.md)
