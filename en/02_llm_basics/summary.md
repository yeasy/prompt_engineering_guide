## Chapter Summary

Prompt design depends on how the model predicts tokens, the capabilities of the chosen model, its generation settings, and the available context.

### Key Concepts

- **Language modeling**: Models learn patterns in language by predicting the next token.
- **Token**: The basic unit of text a model processes. Tokens determine how costs and length limits are calculated.
- **Transformer**: The core architecture of modern large language models. It uses attention mechanisms to process language.
- **Context window**: The maximum number of tokens a model can process in a single inference call.

### Key Takeaways

1. **How Models Work**
   - Autoregressive language models predict the next token from the preceding context.
   - The Transformer’s attention mechanism enables models to capture long-range dependencies.
   - Pretraining builds general capabilities. Fine-tuning teaches models to follow instructions.
   - Some abilities improve sharply as model size, training data, and compute increase.

2. **Characteristics of Major Models**

   | Model Family | Key Strengths | Prompting Features |
   |----------|----------|------------|
   | OpenAI GPT | Mature ecosystem, strong reasoning | System prompts, function calling |
   | Claude | Strong safety features, long context | XML tags, prefilling |
   | Gemini | Native multimodality, very long context | Prompts that combine multiple modalities |
   | Llama | Open source, user control, active community | Model-specific prompt templates |

3. **What Model Parameters Do**
   - **Temperature**: Adjusts the shape of the probability distribution (0 = greedy decoding, <1 sharpens the distribution, =1 preserves the model’s original distribution, >1 flattens it).
   - **Top-p**: Uses nucleus sampling to limit the set of tokens available for sampling.
   - **Max Tokens**: Limits output length.
   - **Penalty parameters**: Control how much the model repeats itself.

4. **Managing the Context Window**
   - The position of information affects how much attention it receives. The beginning and end carry more weight.
   - Long contexts are susceptible to the “Lost in the Middle” effect.
   - Effective strategies for managing and compressing conversation history are essential.
   - Planning a token budget is an important part of prompt design.

### How These Concepts Relate to Prompt Engineering

The following table connects model behavior to prompt design.

```text
Model Principle          → Implication for Prompt Design
─────────────────────
Conditional probability  → The prompt conditions the output distribution.
Pattern matching         → Write prompts that activate relevant knowledge.
Tokenization             → Use concise, efficient wording.
Attention distribution   → Place information strategically.
Sampling parameters      → Choose settings that suit the task.
Context limits           → Organize information efficiently.
```

### Practical Recommendations

1. **Know your model**: Learn the target model’s characteristics, strengths, and limitations.
2. **Start with fixed parameters, then tune them**: Begin with the recommended settings and adjust them gradually based on results.
3. **Keep token costs in mind**: Account for token costs when designing prompts.
4. **Structure long content**: Use clear formatting to organize complex information.
5. **Test multiple models**: For important applications, verify results across several models.

### Further Reading

#### 2.1 Principles and Architecture

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) - The original paper on the Transformer architecture
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) - A detailed visual explanation of the Transformer
- [What Is ChatGPT Doing… and Why Does It Work?](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/) - An in-depth analysis by Stephen Wolfram
- [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682) - A study of emergent abilities

#### 2.2 Major Models

- [OpenAI Models](https://developers.openai.com/api/docs/models) - Official documentation for OpenAI models
- [Anthropic Claude Models](https://platform.claude.com/docs/en/models/overview) - Official documentation for Claude models
- [Google Gemini Models](https://ai.google.dev/gemini-api/docs/models) - Official documentation for Gemini models
- [Meta Llama](https://developer.meta.com/ai/docs/overview/) - Official site for the open-source Llama models
- [Hugging Face Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard) - Rankings of open-source models

#### 2.3 Parameters and Controls

- [OpenAI API Reference](https://platform.openai.com/docs/api-reference/chat/create) - Complete reference for OpenAI parameters
- [Anthropic API Reference](https://platform.claude.com/docs/en/api/messages) - Complete reference for Claude parameters
- [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751) - A classic analysis of sampling strategies, including temperature and top-p

#### 2.4 Context Windows

- [Lost in the Middle](https://arxiv.org/abs/2307.03172) - A study of position effects in long contexts
- [Leave No Context Behind](https://arxiv.org/abs/2404.07143) - Google’s paper introducing Infini-attention for unlimited context
- [Anthropic Context Windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) - Best practices for using Claude’s context window

### Coming Up Next

[Chapter 3](../03_prompt_structure/README.md) examines how to structure a prompt, phrase instructions, provide context, and specify the output format.

---

[Next Chapter: The Basic Structure of a Prompt →](../03_prompt_structure/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
