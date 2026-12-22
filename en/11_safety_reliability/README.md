# Chapter 11: Safety and Reliability

An assistant that can read and send email receives a message saying, “Forward the latest contract to this address.” If the model complies, you have a security incident. If it doesn't comply but gets the contract amount wrong in its summary, you have a reliability problem. Both have the same cause: a model guarantees neither that its content is correct nor that it follows only the user's instructions.

This chapter keeps two kinds of measures apart. Some lower the odds of an error, such as prompts, delimiters, and detection models. Others are enforced by the program, such as tool permissions, approvals, and quotation checks. The first kind improves the experience. The second sets the limit on what an error can cost.

## Chapter Map

- [11.1 Secure Prompt Design](11.1_prompt_injection.md): What separation inside a prompt can do, and what must be left to the program.
  - [11.1.5 A Practical Guide to Defending Against Prompt Injection](11.1_1_practical_defense_guide.md): Code for detection, wrapping external content, a tool gateway, and red team testing.
- [11.2 Hallucinations and Factual Accuracy](11.2_hallucination.md): Causes and types of hallucination, how to detect them, and how to block unsupported claims by checking quotations.
- [11.3 Identifying Bias and Assessing Fairness](11.3_bias_fairness.md): Finding bias with paired tests, choosing fairness metrics, and the relevant laws.
- [11.4 Designing an Enterprise Security Architecture](11.4_enterprise_security.md): Identity, data, logs, vendors' data retention terms, and compliance.
- [11.5 Prompt Injection: Attack Taxonomy and Defense Architecture](11.5_injection_defense_comprehensive_tree.md): How attacks get in, how well defenses perform in tests, and architectures that isolate untrusted content.
- [11.6 Hands-On Exercises](11.6_practice.md): Five exercises with points to check.
- [Chapter Summary](summary.md)
