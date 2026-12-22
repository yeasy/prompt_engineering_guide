## Chapter Summary

<!-- volatile-ref: openai-gpt-5.6 -->
<!-- volatile-ref: anthropic-sonnet-5 -->
<!-- volatile-ref: anthropic-fable-access -->
<!-- volatile-ref: google-gemini-models -->

Clear instructions, specific requirements, and examples help across model families. Differences in training data, reinforcement learning from human feedback (RLHF), and safety alignment affect how models interpret the same prompt. The strategies below reflect these differences across OpenAI GPT, Anthropic Claude, Google Gemini, and several open-source models.

### Key Concepts

- **Platform dialects:** Each platform has specific formatting preferences for instructions that emphasize or separate content, guide reasoning, and serve similar purposes. Examples include Claude’s preference for XML and GPT’s preference for Markdown.
- **Prefilling:** In APIs that support it, you can supply the beginning of an `Assistant` message to force the model to continue its response in a specific format. **Note: Claude Fable 5.2 / Fable 5.1 / Fable 5 / Mythos 5 / Mythos Preview / Opus 5.6 / Opus 5.5 / Opus 5 / Opus 4.8 / Opus 4.7 / Opus 4.6 / Sonnet 5.6 / Sonnet 5.5 / Sonnet 5 / Sonnet 4.6 / Haiku 5.5 no longer support prefilling and return a 400 error. The official Messages documentation still uses Sonnet 4.5 in its prefilling example. See [Section 13.2](13.2_anthropic_claude.md).**
- **Chat template:** A specific token structure that open-source models use to distinguish system instructions, user questions, and assistant responses. One example is Llama 3’s `<|start_header_id|>`.

### Key Takeaways

1. **OpenAI GPT family (GPT-6.3 Astra / GPT-6.2 Sol / GPT-6.1 Terra / GPT-6 Luna, the previous generation of GPT-5.6 Sol / Terra / Luna, and models retained for compatibility)**
   - **Strong Markdown support:** These models understand Markdown hierarchies best and work particularly well with structured prompts that use `##` headings and code blocks.
   - **JSON Schema and structured output:** They offer the most mature and stringent Structured Outputs mechanism.
   - **Strong adherence to system prompts:** These models follow instructions in the `system` role most closely, making it a suitable place for particularly strict behavioral constraints.

2. **Anthropic Claude family (Claude Fable 5.2, Claude Opus 5.6, Claude Sonnet 5.6, Claude Haiku 5.5)**
   - **Preference for XML tags:** Anthropic strongly recommends using XML tags such as `<document>` to distinguish data sources and define the scope of instructions.
   - **Long-context support:** Fable 5.2, Opus 5.6, and Sonnet 5.6 support a 1M-token context window, as do legacy models such as Fable 5.1, Fable 5, Opus 5.5, Sonnet 5.5, Sonnet 5, and Opus 4.8. Access to Fable 5 was restored on 2026-07-01. For extremely long texts, you still need to specify the task, what counts as evidence, and how to handle truncation. Estimate costs using the target model’s official pricing page and token counts.
   - **Narrower support for prefilling:** Claude 4.5 models that remain available support prefilling to control JSON output by starting the assistant response with an opening brace `{`. These models include Opus 4.5, Haiku 4.5, and Sonnet 4.5 on third-party platforms that still offer it (the Claude API retired Sonnet 4.5 on 2026-11-30). However, Claude Fable 5.2, Fable 5.1, Fable 5, Mythos 5, Mythos Preview, Opus 5.6, Opus 5.5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Sonnet 5.6, Sonnet 5.5, Sonnet 5, Sonnet 4.6, and Haiku 5.5 no longer support prefilling and return a 400 error. For new projects, evaluate Structured Outputs, system prompts, or `output_config.format` first (see Section 13.2).

3. **Google Gemini family (Gemini 4 Carbon / Gemini 4 Neon / Gemini 4 Argon / Gemini 4 Hydrogen / Gemini 3.8 Flash / Gemini 3.6 Flash / Gemini 3.1 Pro Preview)**
   - **Distinguish stable models from previews:** Google’s model page lists four Gemini 4 reasoning models: `Gemini 4 Carbon` (the most capable), `Gemini 4 Neon`, `Gemini 4 Argon` (deprecation announced on 2026-12-01), and `Gemini 4 Hydrogen`. It lists the previous generation’s `Gemini 3.8 Flash` and `Gemini 3.6 Flash` as Stable and `Gemini 3.1 Pro Preview` as Preview. `Gemini 3.7 Flash` and `Gemini 3.5 Flash` are deprecated. Use stable models by default in production. Preview models are better suited to testing new features and evaluating capabilities.
   - **Strength in very long contexts:** The official model pages for Gemini 3.6 Flash, Gemini 3.5 Flash, and Gemini 2.5 Pro / Flash / Flash-Lite all list an input limit of 1,048,576 tokens. Check the current model pages for limits on Gemini 3.x previews or aliases that point to the latest models.
   - **Native support for interleaved multimodal inputs:** These models are particularly good at reasoning over interleaved inputs such as `[text instructions] -> [video frames] -> [table text] -> [audio track]`.

4. **Strategies for open-source models (Llama, Qwen, and others)**
   - **Match the training template exactly:** Failure to assemble inputs according to the exact Jinja2 or token template the developers used during training can cause formatting errors and severe hallucinations.
   - **Keep prompts focused and concise:** Small models (such as 7B/8B models) are more susceptible to the [Lost in the Middle](../09_rag/9.2_retrieval_strategies.md) effect and diluted attention in long prompts. Background information can bury the text the model needs to process. Remove pleasantries, keep only the most essential and direct action verbs, and place the text at the beginning or end of the prompt.

### Practical Checklist

- [ ] After switching underlying models, did you reevaluate or even rewrite any unusually long system prompts optimized for the previous model?
- [ ] When calling the Claude API, did you enclose long reference materials in XML tags and refer to them in the user prompt?
- [ ] If your application needs to work seamlessly with models from multiple major providers, does its architecture include middleware (such as LangChain PromptTemplate) that abstracts away differences between platform dialects and switches between them dynamically?
- [ ] When testing an open-source model, did you verify that the input assembled by your application code exactly matches the official chat template?

### Further Reading

#### 13.1 OpenAI and Structured Outputs

- [OpenAI Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI’s official best practices
- [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) - Technical documentation for Structured Outputs

#### 13.2 Claude Techniques for Long Texts and XML

- [Claude Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) - Highly recommended official interactive tutorial on prompting Claude
- [Claude Long Context Window Tips](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) - Techniques for processing extremely long documents

#### 13.3 Gemini Techniques for Native Multimodal Inputs

- [Google Gemini API Cookbook](https://github.com/google-gemini/cookbook) - Recipes and examples for a variety of multimodal prompts

#### 13.4 Prompt Examples for Open-Source Models

- [HuggingFace Chat Templates Guide](https://huggingface.co/docs/transformers/main/chat_templating) - An in-depth look at chat templates for open-source models

### Next Chapter

The final chapter, [Chapter 14](../14_future/README.md), steps back from technical details to explore how prompt engineering may evolve over the next year or two. It examines how context engineering for agent systems will gradually replace the practice of engineering individual prompts, as well as career paths for engineers in this rapidly changing field.

---

[Next Chapter: Future Trends and Outlook →](../14_future/README.md)
---

> 📝 **Found an error or have a suggestion for improvement?** Please submit an [Issue](https://github.com/yeasy/prompt_engineering_guide/issues) or [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
