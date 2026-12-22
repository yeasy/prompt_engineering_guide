## Chapter Summary

**Prompts, detection models, and training only lower the odds of an error. Permissions, approvals, outbound controls, and quotation checks are enforced by the program, and they limit the damage when the model is wrong or has been fooled.**

- **Secure prompt design (11.1)**: A model does not separate instructions from data, and delimiters are only a convention. Escape external content and label its source, and write the system prompt as if it were public.
- **Defense in practice (11.1.5)**: Pattern matching misses paraphrases, other languages, and split content, so use it only for alerts. The tool gateway checks ownership, arguments, and single-use approvals. Red team tests look at the side effects that actually occur.
- **Hallucinations (11.2)**: Let the model say “I don't know,” require the original text, and have a program check quotations and numbers. Whether the meaning matches still needs a separate check.
- **Bias and fairness (11.3)**: Change one personal characteristic at a time, compare results in pairs, and use a large enough sample. Different fairness metrics often cannot be met together.
- **Enterprise security (11.4)**: Carry the user's identity through to retrieval and tools, keep logs that can reconstruct every operation, and rely on the contract for vendors' data retention terms.
- **Attack taxonomy and defense architecture (11.5)**: Static tests tend to be too optimistic. A model that has read untrusted content must not trigger consequential actions by itself.

When your design is finished, test it with one question: if the model did whatever an attacker said tomorrow, what could the system still protect?

### Further Reading

- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/): The main risks in LLM applications and how to address them
- [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837): Six isolation patterns for agents and ten case studies
- [The Attacker Moves Second](https://arxiv.org/abs/2510.09023): Tests of 12 defenses under adaptive attack
- [Prompt injection series](https://simonwillison.net/series/prompt-injection/): Simon Willison's long-running coverage of prompt injection
- [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664): Explains hallucination through statistics and the way models are evaluated

---

[Next Chapter: Automated Prompt Engineering →](../12_automated_pe/README.md)
