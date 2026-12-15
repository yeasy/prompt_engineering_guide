## Chapter Summary

A few well-chosen examples can show a model how to handle a task, including edge cases that are difficult to describe in words.

### Key Concepts

- **Zero-shot prompting**: Describe the task through instructions alone, without examples.
- **Few-shot prompting**: Provide 2–6 examples to demonstrate the task pattern.
- **In-context learning**: During inference, examples help the model recognize the task and draw on existing capabilities without updating its parameters. In some studies, even incorrect labels had little effect on benchmark performance.

### Key Takeaways

1. **Comparison of Three Prompting Methods**

   | Feature | Zero-Shot | One-Shot | Few-Shot |
   |------|--------|--------|--------|
   | Number of examples | 0 | 1 | 2–6+ |
   | Control over results | Low | Moderate | High |
   | Token usage | Lowest | Low | Relatively high |
   | Best suited for | Standard tasks | Simple tasks | Complex tasks |

2. **Four Characteristics of Good Examples**
   - Representativeness: Cover typical inputs.
   - Diversity: Include different types of cases and edge cases.
   - Clarity: Make each example correct and unambiguous.
   - Consistency: Use a uniform format and style.

3. **Strategies for Designing Examples**
   - Quantity: 3–5 examples usually work well.
   - Coverage: Include edge cases.
   - Balance: Represent each class equally in classification tasks.
   - Order: Arrange examples from simplest to most complex.

4. **Common Applications**
   - Text classification: Sentiment analysis and intent recognition.
   - Information extraction: Entity and relation extraction.
   - Format conversion: Converting text to JSON and generating SQL.
   - Style transfer: Making text more formal or simpler.
   - Translation and localization: Translating terminology consistently.
   - Creative writing: Generate headlines.

### Quick Troubleshooting Guide

| Problem | Solution |
|------|----------|
| Too few examples | Add examples and test to find the best balance. |
| Inconsistent formatting | Make the formatting instructions more explicit and lower the temperature. |
| Copying instead of learning | Vary the examples and add instructions to generalize from them. |
| Poor handling of edge cases | Add examples of edge cases. |
| Token limits | Simplify the examples and use a compact format. |

### Best Practices Checklist

When designing a few-shot prompt, check the following:
- [ ] Do you have 3–5 examples?
- [ ] Do the examples cover the main types of tasks?
- [ ] Do any examples show how to handle edge cases?
- [ ] Do all examples follow the same format?
- [ ] For classification tasks, are the classes balanced?
- [ ] Are the examples arranged from simplest to most complex?
- [ ] Is token usage within an acceptable range?

Companion exercise: Run `python3 examples/02_few_shot_learning.py` from the root of the book's repository. Review the sentiment classification example. Identify the labels in the examples and the final input to classify. The [sample code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/02_few_shot_learning.py) uses locally simulated responses and requires no API key.

### Further Reading

#### 5.1 Fundamentals

- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) - The GPT-3 paper that laid the groundwork for few-shot learning.
- [Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?](https://arxiv.org/abs/2202.12837) - An in-depth study of the role of examples and the mechanisms behind in-context learning.

#### 5.2 Example Design and Applications

- [Few-Shot Prompting Guide](https://www.promptingguide.ai/techniques/fewshot) - A detailed explanation of few-shot prompting techniques.

### Coming Up Next

[Chapter 6](../06_chain_of_thought/README.md) examines how chain-of-thought prompting can improve performance on complex reasoning tasks. It explains how the technique works, compares variants, and shows when to use them.

---

[Next Chapter: Chain-of-Thought Prompting and Enhanced Reasoning →](../06_chain_of_thought/README.md)

---

> 📝 **Found an error or have a suggestion?** Submit an [issue](https://github.com/yeasy/prompt_engineering_guide/issues) or a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
