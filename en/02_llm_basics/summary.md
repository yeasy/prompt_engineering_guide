## Chapter Summary

**A model generates tokens one at a time from its context, so the input, the model you choose, the parameters, and the context length all affect the result. Check each of these choices on your own samples.**

- **How models work (2.1)**: A model continues text with what is likely and doesn’t verify facts on its own, so provide enough information and say what to do when some is missing.
- **Major models (2.2)**: Set the pass criteria first, compare models, reasoning effort, and cost on the same samples, and keep a backup model ready.
- **Parameters and output control (2.3)**: Sampling parameters only affect how much the output varies, and many reasoning models no longer support them. Leave room for reasoning in the output limit, and have your program check for truncation.
- **Context windows (2.4)**: Fitting in the window doesn’t mean the model will use it well. Put long material before the question, keep only what you need, and test at realistic lengths.

### Further Reading

#### 2.1 Principles and Architecture

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762): The original Transformer paper.
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/): A visual explanation of the Transformer.
- [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155): The InstructGPT paper.
- [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682) and [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004): Two views of emergent abilities.

#### 2.2 Major Models

- [OpenAI](https://developers.openai.com/api/docs/models), [Claude](https://platform.claude.com/docs/en/models/overview), [Gemini](https://aistudio.google.com/docs/models), and [Meta](https://dev.meta.ai/docs/models): Official model catalogs.

#### 2.3 Parameters and Controls

- [OpenAI Chat Completions API Reference](https://developers.openai.com/api/reference/resources/chat) and [Claude Messages API Reference](https://platform.claude.com/docs/en/api/messages): Parameter ranges and conditions.
- [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751): The paper that introduced nucleus sampling.

#### 2.4 Context Windows

- [Lost in the Middle](https://arxiv.org/abs/2307.03172): How the position of information affects long-context tasks.
- [Context Rot](https://www.trychroma.com/research/context-rot): How input length affects 18 models.
- [Claude Context Windows](https://platform.claude.com/docs/en/build-with-claude/context-windows): How the window is counted and what happens at the limit.

---

[Next Chapter: The Basic Structure of a Prompt →](../03_prompt_structure/README.md)
