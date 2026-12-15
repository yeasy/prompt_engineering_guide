## Chapter Summary

The five practices in this chapter draw on official guidance from major AI providers and experience from industry.

### Key Concepts

- **Clarity**: Use simple, direct, unambiguous language.
- **Specificity**: Quantify requirements, define criteria, and state the purpose.
- **Delimiters**: Use markers to distinguish different parts of a prompt.
- **Role definition**: Give the model a specific identity and rules of conduct.
- **Iterative refinement**: Continuously improve prompts through systematic testing.

### Key Takeaways

1. **Principles of Clarity and Specificity**
   - Use simple, direct language.
   - Avoid ambiguous wording.
   - Quantify all requirements.
   - State the purpose and intended audience.
   - Be concise without sacrificing clarity.

2. **Delimiters and Structured Prompts**

   | Delimiter type | Example | When to use it |
   |----------------|---------|----------------|
   | Triple quotation marks | `"""content"""` | Enclosing text |
   | XML tags | `<tag>content</tag>` | The most structured option, preferred by Claude |
   | Markdown | `## Heading` | Document-style prompts |
   | Symbols | `###`, `===` | General-purpose separation |

3. **Role Definition Framework**
   - Identity: Profession or role
   - Professional background: Domain knowledge and experience
   - Core capabilities: Skills and tasks the model excels at
   - Communication style: Tone and distinctive traits
   - Rules of conduct: What to do and what to avoid
   - Target audience: Who the model serves

4. **Five Steps for Iterative Refinement**
   - Establish a baseline: Define success criteria and test cases.
   - Test systematically: Run multiple trials and compare versions.
   - Diagnose problems: Identify the root causes of output defects.
   - Refine the prompt: Add detail gradually, provide examples, and strengthen constraints.
   - Validate and finalize: Run regression tests and document the results.
5. **System Prompt Design**
   - Core role: High priority and global scope
   - Structured approach: Identity and mission, capability limits, business logic, and output format
   - Long prompt management: Assemble prompts from modules and put critical instructions last.
   - Coordinating messages: Put stable rules in the system message and the current task input in the user message.

### Best Practices Quick Reference

```text
✓ Lead with the task: State the task directly in the first sentence.
✓ Quantify requirements: Specify quantities, lengths, and ranges.
✓ Use positive phrasing: Tell the model what to do rather than what to avoid.
✓ Use delimiters: Clearly distinguish the parts of the prompt.
✓ Provide examples: The most effective way to eliminate ambiguity.
✓ Define a role: Focus the model on a professional perspective and style.
✓ Test iteratively: Keep refining the prompt until the results are satisfactory.
```

### Common Problems and Solutions

| Problem | Solution |
|---------|----------|
| Output is too long | Specify a word or character limit |
| Formatting is inconsistent | Provide an exact output template |
| Key points are missing | List all required content in a checklist |
| The model misinterprets the task | Simplify the language and add examples |
| Style is inappropriate | Clarify the role and style requirements |
| Results are inconsistent | Lower the temperature and add constraints |

### Further Reading

#### 4.1 Clarity and Specificity

- [Write Clear Instructions](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's guide to writing clear instructions
- [Be Specific and Direct](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#be-clear-and-direct) - Anthropic's principles for clear, direct instructions
- [Prompt Engineering Best Practices](https://ai.google.dev/gemini-api/docs/prompting-strategies) - Google's best practices

#### 4.2 Delimiters

- [Use Delimiters](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's tips for using delimiters
- [Use XML Tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) - Anthropic's guide to XML tags

#### 4.3 Role Definition

- [System Prompt Examples](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's role definition examples
- [Give Claude a Role](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role) - Anthropic's guide to defining roles

#### 4.4 Iterative Refinement

- [Test Changes Systematically](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's strategies for systematic testing
- [Iterate on Prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) - Anthropic's guide to iterating on prompts

### Coming Up Next

[Chapter 5](../05_few_shot/README.md) opens Part II with few-shot prompting. A few well-chosen examples can improve performance across a wide range of tasks.

---

[Next Chapter: Few-Shot Learning and Example-Driven Prompting →](../05_few_shot/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
