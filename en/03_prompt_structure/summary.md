## Chapter Summary

**Writing a prompt means supplying what the model cannot know: what to do, what to base it on, and what the result should look like. Results that a program will use also need a schema and checks in code.**

- **Elements (3.1)**: Role, instructions, context, input data, output format, and examples each have a purpose. Use the ones the task needs.
- **Instructions (3.2)**: State the action, quantities, standards, and boundaries. Say what to do before what to avoid, then revise based on test results.
- **Context (3.3)**: Provide only accurate information that bears on the task. Mark what must be followed and which source wins in a conflict.
- **Output format (3.4)**: Describe each field, its type, and its allowed values. The sample must be valid and match the description.
- **Structured output (3.5)**: Define fields with JSON Schema and leave a way to report missing information. Confirm that the response is complete before you parse, validate, or retry.

Companion exercise: Run `python3 examples/01_basic_prompting.py` from the root of the book's repository. Compare three approaches—asking a direct question, specifying the output format, and adding background information—and identify the constraints each version adds. The [sample code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/01_basic_prompting.py) simulates responses locally and requires no API key.

### Further Reading

- OpenAI: [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) and [Structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- Anthropic: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) and [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
- Google: [Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies) and [Structured outputs](https://aistudio.google.com/docs/structured-output)

---

[Next Chapter: Prompt Design Best Practices →](../04_best_practices/README.md)
