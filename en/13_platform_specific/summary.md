## Chapter Summary

<!-- volatile-ref: openai-gpt-5.6 -->
<!-- volatile-ref: anthropic-sonnet-5 -->
<!-- volatile-ref: google-gemini-models -->

**You can share task descriptions, business rules, and examples across platforms. Message placement, reasoning controls, structured output, and stop states must be handled separately for each platform, and every change of model calls for a new evaluation.**

- **OpenAI (13.1)**: Put fixed rules in the developer message and enforce the format with Structured Outputs. When you migrate from GPT-5.6 or earlier, shorten the old prompt first, and remove "think step by step" and the sampling parameters.
- **Claude (13.2)**: Separate content with XML tags, and put long documents before the question. Claude Sonnet 5.6 and other current models don't accept prefill or thinking token budgets, so use structured outputs and `effort` instead.
- **Gemini (13.3)**: Say what each piece of material is for, set the media resolution for each one, and ask the question after the long material. In production, use a specific model marked Stable. Keep Preview models for experiments.
- **Open-source models (13.4)**: Follow the model card for the chat template, thinking switch, sampling parameters, and context length. If the output looks wrong, check these settings before you change the prompt.
- **Cross-model strategy (13.5)**: Adapters build requests and check responses. They keep each platform's own parameters and don't merge levels that mean different things.

Platform APIs change often. If you've seen a technique only in older tutorials, check the official documentation before you use it.

### Further Reading

- [OpenAI prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering): message roles, prompt structure, and caching.
- [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices): XML tags, long documents, thinking, and migration advice.
- [Gemini prompting strategies](https://aistudio.google.com/docs/prompting-strategies): few-shot examples, long contexts, and parameter settings.
- [Hugging Face chat template guide](https://huggingface.co/docs/transformers/main/chat_templating): how to use templates with open-source models.

---

[Next Chapter: Future Trends and Outlook →](../14_future/README.md)
