# Chapter 4: Prompt Design Best Practices

A role can change the tone of an answer without making it more accurate. Delimiters reduce misreading but don't stop malicious instructions. A prompt that works on one model may fail on another. Advice from provider guides and research papers holds only under certain conditions, so it should not be adopted wholesale.

This chapter explains how to write clear prompts and how to organize long prompts and system prompts. For each technique, it says what the technique does and where it stops working. Testing makes the final decision: prepare cases, run them several times, and compare versions.

## Chapter Map

- [4.1 Clarity and Specificity](4.1_clarity_specificity.md): Removing ambiguity and turning requirements into conditions you can check.
- [4.2 Delimiters and Structured Prompts](4.2_delimiters.md): Separating parts with tags and headings, and why delimiters are not a security boundary.
- [4.3 Assigning Roles and Personas](4.3_role_setting.md): What a role can and cannot change, and how to write a useful one.
- [4.4 Iterative Refinement and Testing Methods](4.4_iteration.md): Building a test set, running it repeatedly, diagnosing problems, and catching regressions.
- [4.5 System Prompt Design](4.5_system_prompt_design.md): What belongs in a system prompt, how to order it, and how to manage project instructions in files.
- [Chapter Summary](summary.md)
