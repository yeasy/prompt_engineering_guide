## Chapter Summary

**Examples can make a task's boundaries and output format clear, but only tests on your target model can tell you whether they help, which ones to use, and how to order them.**

- **Zero-shot and few-shot prompting (5.1)**: Try zero-shot first and add examples only if the results fall short. Reasoning models often don't need them. In-context learning doesn't update parameters, and wrong labels can mislead larger models.
- **Example design (5.2)**: Choose representative, varied, clear, and consistently formatted examples. Start with 3–5, balance the classes, and cover edge cases. When selecting examples dynamically, limit the number per class and remove test samples before evaluating.
- **Applications (5.3)**: For classification, list every category and include “Other.” For extraction and format conversion, say how to handle missing values.
- **Common problems (5.4)**: Rely on structured output for valid JSON where you can. Order affects results, so interleave the classes and test again when you change models.
- **Exercises (5.5)**: Compare prompting approaches on the same labeled data, and check that no example also appears in the test set.

Companion exercise: Run `python3 examples/02_few_shot_learning.py` from the root of the book's repository. Review the sentiment classification example. Identify the labels in the examples and the final input to classify. The [sample code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/02_few_shot_learning.py) uses locally simulated responses and requires no API key.

### Further Reading

- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165): The GPT-3 paper, which compares zero-shot, one-shot, and few-shot prompting
- [Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?](https://arxiv.org/abs/2202.12837): What labels, input distribution, and format each contribute
- [Larger language models do in-context learning differently](https://arxiv.org/abs/2303.03846): How models of different sizes respond to flipped labels
- [Few-Shot Prompting Guide](https://www.promptingguide.ai/techniques/fewshot): A detailed explanation of few-shot prompting

---

[Next Chapter: Chain-of-Thought Prompting and Enhanced Reasoning →](../06_chain_of_thought/README.md)
