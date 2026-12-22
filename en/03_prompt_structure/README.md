# Chapter 3: Basic Prompt Structure

Suppose a prompt says only, “Help me reply to this email.” The model doesn't know what you sell or how long the warranty lasts, so it can only give a generic answer. Add the product lines, the warranty policy, and the tone you want, and the reply becomes something you can send. A prompt has to supply the information that the model cannot know and that changes the result.

This chapter sorts that information into six elements: role, task instructions, context, input data, output format, and examples. The first three sections cover the task and its background. The last two cover the output. A template is enough for text that people will read. Data that a program will parse needs a schema, plus checks in code.

## Chapter Map

- [3.1 Core Components of a Prompt](3.1_core_elements.md): What goes into each element and how to combine them.
- [3.2 Basic Principles of Instruction Design](3.2_instruction_principles.md): Seven principles for writing instructions, with an example revised step by step.
- [3.3 Providing Context and Background Information](3.3_context.md): Which background to provide, and what to do when it is too long, contradictory, or ignored.
- [3.4 Defining and Constraining Output Formats](3.4_output_format.md): How to specify common formats without contradicting yourself.
- [3.5 Defining and Constraining Structured Output](3.5_structured_output.md): Designing a schema, using each provider's API settings, and handling refusals and truncation.
- [Chapter Summary](summary.md)
