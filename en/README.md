# Prompt Engineering Guide

How to write structured prompts and build AI applications you can evaluate and maintain.

**[Read online](https://baohua.ai/books/prompt_engineering_guide/en/)** · [Chinese edition](https://baohua.ai/books/prompt_engineering_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/prompt_engineering_guide/di-yi-bu-fen-ji-chu-pian/01_introduction)

[Contents on GitHub](https://github.com/yeasy/prompt_engineering_guide/blob/main/en/SUMMARY.md) · [Download PDF](https://github.com/yeasy/prompt_engineering_guide/releases/download/preview-pdf/prompt_engineering_guide-en.pdf)

<img src="cover.png" width="210" alt="Prompt Engineering Guide cover">

## About This Book

Large language models (LLMs) such as [OpenAI’s GPT series](https://chatgpt.com/), [Anthropic’s Claude](https://anthropic.com/claude), [Google’s Gemini](https://gemini.google.com/), and their open-source counterparts are changing how people work, create, and solve problems.

The quality of a response depends in part on how the task is described. **Prompt engineering** turns a general request into precise instructions. A good prompt defines the expected result, breaks complex work into steps, and reduces the likelihood of errors.

This book explains how prompts work and how to design them. It starts with the structure of a prompt, then covers chain-of-thought reasoning, multimodal inputs, agent design, and how organizations manage prompts in production.

## Where to Start

- **Write your first structured prompt** · Follow [Core Elements of a Prompt](03_prompt_structure/3.1_core_elements.md) to rewrite “Summarize these meeting minutes” as a prompt that extracts action items. Specify a table with three columns labeled “Action Item,” “Owner,” and “Due Date.” Use “Not specified” for missing information. Test both prompts on the same meeting minutes. “Lin will send the quote by Friday. Chen will verify the address. The date is still to be determined.” Check that both action items appear, the owners are correct, and the due date for the second item reads “Not specified.”
- **Study prompt engineering systematically** · Start with [Chapter 1](01_introduction/README.md). Read Chapters 1–4 to learn the fundamentals of language models, prompt structure, and iterative refinement. Then follow the outline below.
- **Use prompts in production systems** · Start with [Appendix I · A Framework for Production Deployment](appendix/i_production_spine.md). Define inputs, outputs, and failure handling before building evaluation cases. As the task requires, use the appendix’s acceptance criteria to expand your system in stages to cover context management, deterministic workflows, single agents, and multiple agents.

<details>

<summary>Reading Paths by Interest</summary>

- **AI beginners** · Read Chapters 1–5 and practice structuring prompts, writing instructions, and providing few-shot examples.
- **Software development and data work** · Read Chapters 1–3 and 6–10 to learn reasoning strategies, task decomposition, tool calling, retrieval augmentation, and multimodal prompting. See [Chapter 12](12_automated_pe/README.md) for testing and evaluation.
- **Content creation and knowledge work** · Read Chapters 1–3, then explore multimodal prompting in [Chapter 10](10_multimodal/README.md) and industry case studies in [Chapter 14](14_future/README.md).
- **Product development and enterprise applications** · Read Chapters 1–3, then [Chapter 11](11_safety_reliability/README.md) through Chapter 13 to learn about AI safety governance, prompt operations, and adapting prompts across platforms.

</details>

## Book Structure

- **Fundamentals (Chapters 1–4)** · Learn how large language models process prompts. Practice writing instructions, organizing context, constraining output, and testing iteratively. Start with [Chapter 1 · Introduction to Prompt Engineering](01_introduction/README.md).
- **Core Techniques (Chapters 5–7)** · Learn about few-shot prompting, chain-of-thought reasoning and reasoning models, task decomposition, and prompt chaining. Start with [Chapter 5 · Few-Shot Learning and Example-Driven Prompting](05_few_shot/README.md).
- **Advanced Applications (Chapters 8–11)** · Apply prompts to tool calling, agents, retrieval-augmented generation, and multimodal tasks. Address safety and reliability issues. Start with [Chapter 8 · ReAct and Tool Use](08_react_tools/README.md).
- **Advanced Topics and Future Directions (Chapters 12–14)** · Learn about automated optimization, evaluation, prompt operations, and adapting prompts across platforms. Explore context engineering and industry case studies. Start with [Chapter 12 · Automated Prompt Engineering](12_automated_pe/README.md).

Each chapter ends with a summary. The appendices include [common prompt templates](appendix/a_templates.md), decision trees for choosing techniques, a troubleshooting guide, and [resources, tools, and references](appendix/c_resources.md).

## Further Reading

- [AI for Beginners](https://yeasy.gitbook.io/ai_beginner_guide/) · An introduction to basic AI concepts and everyday applications. A good starting point before reading this book.
- [The Definitive Guide to Context Engineering for Language Models](https://yeasy.gitbook.io/context_engineering_guide/) · Learn how to organize retrieval results, historical information, and other task context for a model.
- [The Definitive Guide to Language Model Security](https://yeasy.gitbook.io/ai_security_guide/) · Explore prompt injection defenses and secure design in depth.

<details>

<summary>More Books in the Series</summary>

- [Claude Technical Guide](https://yeasy.gitbook.io/claude_guide/) · Practice prompting techniques on the Claude platform.
- [The Definitive Guide to Agentic AI](https://yeasy.gitbook.io/agentic_ai_guide/) · Learn about agent system design and collaboration.
- [Mastering OpenClaw](https://yeasy.gitbook.io/openclaw_guide/) · Get hands-on experience with an open-source agent framework.
- [Language Model Principles and Architectures](https://yeasy.gitbook.io/llm_internals/) · Explore large language model training, architecture, and inference in depth.
- [Agent Harness Engineering Guide](https://yeasy.gitbook.io/harness_engineering_guide/) · Learn how to manage agent runtime environments and govern their outputs.

</details>

## Feedback and Contributions

Report errors or suggest improvements through [GitHub Issues](https://github.com/yeasy/prompt_engineering_guide/issues). You can also [submit a pull request](https://github.com/yeasy/prompt_engineering_guide/pulls) to contribute practical examples and reusable templates.

<details>

<summary>Local Development and Preview</summary>

Install [mdPress](https://github.com/yeasy/mdpress), start the local preview server from the repository root, and open `http://localhost:9000`.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve
```

The [preview PDF for the default branch](https://github.com/yeasy/prompt_engineering_guide/releases/download/preview-pdf/prompt_engineering_guide-en.pdf) tracks changes to the main branch. See the releases page for official editions.

</details>

## License

This book is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
