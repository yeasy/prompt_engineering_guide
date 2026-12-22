## Chapter Summary

**Write requirements as conditions you can check, keep rules, material, and input apart, and use a fixed test set to judge every change. Roles and delimiters are both useful, but a role does not guarantee accuracy, and a delimiter does not guarantee security.**

- **Clarity and specificity (4.1)**: Remove ambiguity and state quantities, standards, and purpose. If you ask for data to be cited, supply the material.
- **Delimiters (4.2)**: Separate parts with XML tags or Markdown headings and use them consistently. Defense against injection depends on permission checks in code.
- **Roles (4.3)**: Use a role to adjust tone and perspective, and use material and standards to ensure quality. Run a comparison before relying on a role for accuracy.
- **Iterative testing (4.4)**: Define standards and cases first, run them several times, change one thing at a time, and finish with a regression test.
- **System prompts (4.5)**: Put fixed rules first and changing content after them. Keep user input and external material out of the system prompt, and enforce hard limits in code.

### Further Reading

- [OpenAI: Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Google: Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies)

---

[Next Chapter: Few-Shot Learning and Example-Driven Prompting →](../05_few_shot/README.md)
