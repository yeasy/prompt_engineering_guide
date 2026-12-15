## Chapter Summary

Limited visibility into how large language models (LLMs) reach their answers makes their behavior difficult to control in production. Prompt injection can compromise security, and hallucinations can undermine reliability. The safeguards in this chapter apply to both prompt design and system architecture.

### Key Concepts

- **Prompt injection**: A malicious user crafts input that overrides or alters the developer's system prompt to control the model's behavior.
- **Jailbreaking**: Bypassing the model's built-in ethical and safety policies to force it to produce prohibited or sensitive content.
- **Hallucination**: The model generates fluent content that is factually inaccurate, unsupported, or inconsistent with common sense or logic.
- **Data leakage**: The model inadvertently reveals sensitive business data or private personal information from its training context in its output.

### Key Takeaways

1. **Take a systematic approach to defending against prompt injection**
   - Delimiters: Use XML tags or sequences of randomly chosen characters (such as `###` or `%%%`) to separate system instructions completely from untrusted user data.
   - Instructions at the end: Restate the core safety boundaries at the very end of the context, even immediately adjacent to the `user` prompt, to use the attention mechanism to counteract recent injection attempts.
   - Allowlists: Apply the strictest possible allowlist checks to the data formats the model is expected to process and the response formats it must produce.

2. **Mitigate different forms of hallucination**
   - For hallucinations caused by knowledge gaps, use techniques such as RAG to supplement the model's knowledge with external sources. Give the model explicit instructions to state its limitations or acknowledge when it does not know the answer.
   - For hallucinations caused by faulty reasoning, use task decomposition (CoT, prompt chaining) to break long chains of reasoning into short, manageable steps.

3. **Integrate content moderation**
   - Supplement the model's built-in safeguards with a validation gateway (such as the OpenAI Moderation API) or a separate review model (LLM-as-a-Judge) dedicated to checking the final output.

4. **Protect enterprise privacy**
   - Whenever possible, mask personally identifiable information (PII) to anonymize it before sending it to the language model.
   - Statements such as “Do not store or share sensitive information” serve only as reminders to the model. They provide no enforceable controls. Enforce sensitive data retention and access policies outside the model through data masking, storage policies, and permissions.

### Practical Checklist

- [ ] Is raw user input enclosed in XML tags or custom delimiters, with escape characters removed before processing?
- [ ] If you use RAG, does the prompt explicitly instruct the model to “respond with ‘I'm not sure’ if the answer is inconsistent with the reference material”?
- [ ] Could the system inadvertently disclose its system prompt, or could a user extract it? Have you implemented appropriate filtering?
- [ ] When the agent calls third-party APIs or accesses databases, does its execution environment enforce the principle of least privilege?

### Further Reading

#### 11.1 Security Vulnerabilities and Defenses

- [OWASP Top 10 for Large Language Models](https://owasp.org/www-project-top-10-for-large-language-model-applications/) - An authoritative guide to LLM security vulnerabilities and defenses
- [Prompt Injection Attacks](https://simonwillison.net/series/prompt-injection/) - Simon Willison's well-known series on prompt injection
- [NVIDIA NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) - A framework for adding safeguards to LLM conversations

#### 11.2 Model Alignment and Jailbreaking

- [Training language models to follow instructions with human feedback (InstructGPT)](https://arxiv.org/abs/2203.02155) - Principles of RLHF and alignment with human preferences
- [Jailbreaking ChatGPT via Prompt Engineering](https://arxiv.org/abs/2305.13860) - A survey of techniques for jailbreaking large language models

### Coming Up Next

Large language models have moved beyond casual conversation. The “magic spells” scattered throughout developers' notes need to become engineering pipelines. [Chapter 12](../12_automated_pe/README.md) traces the evolution of prompt engineering into PromptOps and explains how to use frameworks to automate prompt optimization and evaluation at scale.

---

[Next Chapter: Automated Prompt Engineering →](../12_automated_pe/README.md)
---

> 📝 **Found an error or have a suggestion?** Please open an [Issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
