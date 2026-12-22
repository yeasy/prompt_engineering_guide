# Appendix C: Resources, Tools, and References

This appendix lists official documentation, major papers, and common tools. Products and links change quickly, so check the official websites before use.

## C.1 Official Guides and Documentation

### C.1.1 OpenAI

- **[Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering)**: OpenAI's official prompting guide.
- **[OpenAI Cookbook](https://developers.openai.com/cookbook)**: Official sample code.

### C.1.2 Anthropic

- **[Claude Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)**: Official best practices and examples.
- **[Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)**: An official interactive tutorial with nine chapters and exercises. It was written for Claude 3 models and is no longer maintained. Where it differs from the best practices, follow the best practices.

### C.1.3 Google

- **[Prompt Design Strategies](https://aistudio.google.com/docs/prompting-strategies)**: A prompt design guide for the Gemini API.

## C.2 Key References and Research Papers

### C.2.1 Foundational Papers and Surveys

- **[Attention Is All You Need](https://arxiv.org/abs/1706.03762)** (Vaswani et al., 2017): Introduced the Transformer architecture.
- **[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)** (Brown et al., 2020): The GPT-3 paper, which showed that a model can perform many tasks from examples in the prompt without updating its parameters.
- **[A Systematic Survey of Prompt Engineering in Large Language Models: Techniques and Applications](https://arxiv.org/abs/2402.07927)** (Sahoo et al., 2024): Organizes prompting techniques by application area.
- **[Unleashing the Potential of Prompt Engineering for Large Language Models](https://arxiv.org/abs/2310.14735)** (Chen et al., 2023): Reviews basic and advanced prompting techniques, multimodal prompting, and security.
- **[The Prompt Report: A Systematic Survey of Prompt Engineering Techniques](https://arxiv.org/abs/2406.06608)** (Schulhoff et al., 2024): Catalogs 33 terms, 58 text-based prompting techniques, and 40 techniques for other modalities.

### C.2.2 Reasoning and Chain-of-Thought

- **[Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)** (Wei et al., 2022): Introduced chain-of-thought prompting.
- **[Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171)** (Wang et al., 2022): Introduced self-consistency, which takes a majority vote over several samples.
- **[Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601)** (Yao et al., 2023): Extended chain of thought to tree search for tasks that require exploration and backtracking.

### C.2.3 Tool Calling and Agents

- **[ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)** (Yao et al., 2022): Introduced a method that alternates between reasoning and action.

### C.2.4 Automation and Evaluation

- **[Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910)** (Zhou et al., 2022): Introduced APE (Automatic Prompt Engineer), which uses a model to generate and select instructions.

### C.2.5 Retrieval-Augmented Generation

- **[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)** (Lewis et al., 2020): The original RAG paper.

## C.3 Open-Source Frameworks and Development Tools

### C.3.1 Development Frameworks

- **[LangChain](https://github.com/langchain-ai/langchain)**: A framework for building agents and LLM applications, with integrations for many models and tools. [LangGraph](https://github.com/langchain-ai/langgraph) orchestrates stateful workflows.
- **[LlamaIndex](https://github.com/run-llama/llama_index)**: A framework for data ingestion and RAG, with data connectors, indexes, and query engines.
- **[DSPy](https://github.com/stanfordnlp/dspy)**: A framework started at Stanford University. You declare tasks in code, and it optimizes the prompts based on evaluation metrics.
- **[Microsoft Agent Framework](https://github.com/microsoft/agent-framework)**: Microsoft's framework for agents and multi-agent systems. It is the successor to AutoGen, which is no longer maintained.
- **[CrewAI](https://github.com/crewAIInc/crewAI)**: A framework that organizes multiple agents by role and task.

### C.3.2 Testing and Evaluation Tools

- **[Promptfoo](https://github.com/promptfoo/promptfoo)**: An open-source tool for prompt evaluation and red teaming. Test cases are defined in configuration files, and models can serve as judges.
- **[LangSmith](https://www.langchain.com/langsmith/observability)**: LangChain's platform for tracing, monitoring, and evaluation.
- **[PromptLayer](https://www.promptlayer.com/)**: A platform for prompt versioning, request logs, and evaluation.

For how to compare and choose these tools, see [Section 12.3.8](../12_automated_pe/12.3_1_evaluation_tools.md).

### C.3.3 Vector Databases

- **[Pinecone](https://www.pinecone.io/)**: A managed service.
- **[Weaviate](https://weaviate.io/)** and **[Qdrant](https://qdrant.tech/)**: Open source, available for self-hosting or as managed services.
- **[Chroma](https://www.trychroma.com/)**: Open source, can run embedded in an application, and works well for prototypes.
- **[pgvector](https://github.com/pgvector/pgvector)**: A PostgreSQL extension for systems that already use PostgreSQL.

### C.3.4 Other Projects

- **[Awesome Prompt Engineering](https://github.com/promptslab/Awesome-Prompt-Engineering)**: A community-maintained list of learning resources.
- **[prompts.chat](https://github.com/f/prompts.chat)**: A community collection of prompts, formerly Awesome ChatGPT Prompts.

## C.4 Platforms and Testing Tools

### C.4.1 Prompt Testing

- **[OpenAI Playground](https://platform.openai.com/playground)**: Test OpenAI models.
- **[Claude Console](https://platform.claude.com/)**: Test Claude models and manage API keys.
- **[Google AI Studio](https://aistudio.google.com/)**: Test Gemini models, including multimodal input.

### C.4.2 Token Counting

The [OpenAI Tokenizer](https://platform.openai.com/tokenizer) shows on a web page how text is split into tokens. In code, you can use [tiktoken](https://github.com/openai/tiktoken):

```python
# If tiktoken is not installed, run: pip install tiktoken
import tiktoken

# GPT-4o through GPT-5 use o200k_base; GPT-4 and GPT-3.5 use cl100k_base
encoding = tiktoken.get_encoding("o200k_base")
tokens = encoding.encode("your text")
print(len(tokens))
```

tiktoken doesn't list the GPT-6 series, and it doesn't support other models such as Claude and Gemini. For these, use each provider's token counting API; see [Section 2.4.2](../02_llm_basics/2.4_context_window.md).

### C.4.3 Prompt Optimization

For how to use prompt optimization tools, see [Section 12.2](../12_automated_pe/12.2_optimization_tools.md).

## C.5 Further Learning Resources

### C.5.1 Online Courses

- **[ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/courses/chatgpt-prompt-eng)**: An introductory course from DeepLearning.AI and OpenAI.
- **[Prompt Engineering Guide](https://www.promptingguide.ai/)**: A guide to prompting techniques maintained by DAIR.AI.

### C.5.2 Blogs and Communities

- **[Lil'Log](https://lilianweng.github.io/)**: Lilian Weng's technical blog, with in-depth surveys of agents, prompt engineering, and other topics.
- **[r/PromptEngineering](https://www.reddit.com/r/PromptEngineering/)**: A prompt engineering community on Reddit.
- **[LangChain Forum](https://forum.langchain.com/)**: LangChain's official forum.

### C.5.3 Datasets and Benchmarks

- **[MMLU](https://arxiv.org/abs/2009.03300)**: 57 multiple-choice tasks covering subjects such as math, history, and law.
- **[HumanEval](https://github.com/openai/human-eval)**: A set of Python programming problems graded by unit tests.
- **[GSM8K](https://github.com/openai/grade-school-math)**: Grade-school math word problems that test multistep reasoning.
- **[SuperGLUE](https://arxiv.org/abs/1905.00537)**: A set of natural language understanding tasks.

These benchmarks have been public for years. Their questions may have entered training data, and newer models often score too high for the results to set them apart. They are useful for understanding papers, but don't choose a model based on them alone.

### C.5.4 Keeping Up to Date

- **Papers**: The cs.CL and cs.AI categories on arXiv. [Hugging Face Papers](https://huggingface.co/papers/trending) lists recent papers by popularity.
- **News**: [The Batch](https://www.deeplearning.ai/the-batch/) and [AI Weekly](https://aiweekly.co/).
- **Video**: [Andrej Karpathy's](https://www.youtube.com/@AndrejKarpathy) channel, for understanding how large language models work.
