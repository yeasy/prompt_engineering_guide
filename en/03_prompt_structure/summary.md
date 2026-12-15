## Chapter Summary

An effective prompt distinguishes instructions from the material to process. Context, examples, and an explicit output format help the model complete the task consistently.

### Key Concepts

- **Prompt structure** consists of six components: role, instructions, context, input, format, and examples.
- **Instruction design** calls for clear, specific, action-oriented instructions phrased in positive terms.
- **Context** provides the model with background knowledge, constraints, and reference materials.
- **Output format** uses templates and constraints to control the structure and form of the output.

### Key Takeaways

1. **Six Core Components**

   | Component | Purpose | Design Guidelines |
   |------|------|----------|
   | Role | Establish a professional perspective and style | Specify the field of expertise and level of experience |
   | Instructions | Define the task objectives | Use action verbs and be specific |
   | Context | Provide background information | Keep it relevant, concise, and well organized |
   | Input | Supply the content to process | Clearly separate and label the input |
   | Format | Specify the form of the output | Provide a template and explicit constraints |
   | Examples | Show the desired pattern | Choose representative and varied examples |

2. **Seven Principles of Instruction Design**
   - Clarity: Avoid vague language.
   - Specificity: Specify quantities and quality standards.
   - Action orientation: Use precise verbs.
   - Logical order: Organize instructions in a logical sequence.
   - Positive phrasing: Tell the model what to do.
   - Edge cases: Account for exceptional situations.
   - Iterative refinement: Keep testing and improving.

3. **Context Management**
   - Types: Background knowledge, scenario descriptions, target audience, constraints, and reference materials
   - Organization: Use tags to separate sections and present information in a hierarchy.
   - Principles: Keep context relevant, concise, and internally consistent.

4. **Output Format Control**
   - Common formats: JSON, Markdown, tables, and lists
   - Control methods: Sample templates, length limits, and ranges of allowed values
   - Advanced techniques: Prefilling and format validation

5. **Structured Output**
   - Format comparison: When to use JSON, XML, or YAML
   - JSON mode: Give clear instructions, provide a schema, and define a fallback.
   - Platform features: OpenAI Structured Outputs, Claude XML, and Gemini JSON
   - Error recovery strategies: Automatic cleanup, multiple retries, and self-correction through reflection

### Prompt Structure Template

```markdown

# Role Definition

[The role the model should assume and the capabilities it should have]

# Task Background

[Context and relevant information for the task]

# Specific Task

[Clear task instructions and requirements]

# Constraints

[Rules and limits the model must observe]

# Output Format

[Desired output structure and form]

# Examples (Optional)

[Sample inputs and outputs]

# Content to Process

[Actual input data]
```

### Practical Checklist

Use this checklist to review your prompt:

- [ ] Does the assigned role help the model complete the task?
- [ ] Are the instructions clear, specific, and unambiguous?
- [ ] Have you provided the necessary context?
- [ ] Is the input data clearly marked?
- [ ] Is the output format clearly defined?
- [ ] Would examples help resolve any ambiguity?
- [ ] Have you considered how to handle edge cases?
- [ ] Is the prompt a reasonable length?

Companion exercise: Run `python3 examples/01_basic_prompting.py` from the root of the book's repository. Compare three approaches—asking a direct question, specifying the output format, and adding background information—and identify the constraints each version adds. The [sample code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/01_basic_prompting.py) simulates responses locally and requires no API key.

### Further Reading

#### 3.1 Core Components

- [OpenAI Prompt Engineering Guide](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's official guide to prompting
- [Anthropic Prompt Design](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#general-principles) - A guide to structuring prompts for Claude
- [Google Prompt Design Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies) - Prompting strategies for Gemini

#### 3.2 Instruction Design

- [Tactic: Include Details](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's techniques for making instructions more specific
- [Give Claude a Role](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#give-claude-a-role) - Anthropic's guide to assigning roles

#### 3.3 Context

- [Provide Reference Text](https://developers.openai.com/api/docs/guides/prompt-engineering) - OpenAI's techniques for providing reference text
- [Use XML Tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags) - Anthropic's guide to using XML tags
- [Long Context Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#long-context-prompting) - Techniques for working with long contexts in Claude

#### 3.4 Output Format

- [Control Output Format](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#control-the-format-of-responses) - Anthropic's guidance on controlling output format
- [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) - OpenAI's guide to structured outputs
- [JSON Mode](https://developers.openai.com/api/docs/guides/structured-outputs#json-mode) - OpenAI's JSON mode

### Up Next

[Chapter 4](../04_best_practices/README.md) covers precise instructions, delimiters, roles, and iterative refinement.

---

[Next Chapter: Prompt Design Best Practices →](../04_best_practices/README.md)

---

> 📝 **Found an error or have a suggestion?** Please submit an [issue](https://github.com/yeasy/prompt_engineering_guide/issues) or a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
