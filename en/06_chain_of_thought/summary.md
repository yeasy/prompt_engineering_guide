## Chapter Summary

Chain-of-thought prompting and its variants can improve performance on complex tasks by asking the model to work through intermediate steps.

### Key Concepts

- **Chain of thought (CoT)**: A technique that guides a model to show intermediate reasoning steps
- **Zero-shot CoT**: Uses a trigger phrase to elicit reasoning without examples
- **Few-shot CoT**: Uses worked examples to demonstrate reasoning patterns
- **Self-consistency**: Sampling multiple paths and taking a majority vote
- **Tree of Thoughts**: Exploratory reasoning organized as a tree

### Key Takeaways

1. **How chain of thought works and why it helps**
   - Breaks complex problems into simpler steps
   - Uses intermediate results to guide subsequent reasoning
   - Activates reasoning patterns the model learned during training
   - Trades longer output for greater computational depth by spreading reasoning compressed into a single step across multiple steps
   - Produces more pronounced gains on larger language models

2. **Zero-shot vs. few-shot CoT**

   | Feature | Zero-shot CoT | Few-shot CoT |
   |------|-----------|-----------|
   | Method | Trigger phrase | Worked examples |
   | Token usage | Low | Higher |
   | Format control | Weaker | Stronger |
   | General applicability | High | Requires tailored examples |

3. **Self-consistency**
   - Samples multiple times to generate different reasoning paths
   - Selects the final answer by majority vote
   - Provides a measure of confidence
   - The original paper reported absolute gains of +3.9% to +17.9%, depending on the benchmark and model

4. **Advanced reasoning strategies**
   - Tree of Thoughts: Explore multiple branches
   - Recursive self-improvement: Review and refine repeatedly
   - Decomposition and composition: Break the task down and handle each part separately
   - Multiperspective reasoning: Analyze the problem from different angles

5. **Strategies for reasoning models**
   - Paradigm shift: Models have a built-in thinking phase, so prompts can be shorter
   - Prompt design: State constraints and objectives clearly and omit explicit chain-of-thought instructions
   - Budget management: Control the time and cost of thinking tokens
   - System architecture: Use a routing gateway (router) to direct requests based on difficulty

### Choosing a Reasoning Strategy

```text
Task characteristic                 Recommended strategy
─────────────────────────────────────────────────────────
Standard reasoning task             Zero-shot CoT
Specific format requirements        Few-shot CoT
High accuracy requirements          Self-consistency
Exploratory problem                 Tree of Thoughts
Can be refined iteratively          Recursive self-improvement
Large problem that can be divided   Decomposition and composition
```

### Practical Tips

1. **Choosing a trigger phrase**: “Let’s think step by step” is simple and effective. For user-facing output, ask the model to “list only the key steps or checks” to keep the reasoning concise.
2. **Setting temperature**: For self-consistency, use about 0.7 (recommended range: 0.5–0.8).
3. **Limiting the number of steps**: Ask the model to “use 3–5 steps” to keep the response concise.
4. **Extracting the answer**: Make sure you can reliably extract the answer from the reasoning output.

For practice, run `python3 examples/03_chain_of_thought.py` from the repository root. Write the two equations for the chickens and rabbits problem, then check your answer against the head and leg counts. The [example code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/03_chain_of_thought.py) simulates responses locally and requires no API key.

### Further Reading

#### 6.1 Chain-of-Thought Fundamentals

- [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) - The original paper on chain-of-thought prompting
- [Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916) - Research on zero-shot chain-of-thought prompting
- [Towards Understanding Chain-of-Thought Prompting](https://arxiv.org/abs/2212.10001) - An in-depth analysis of how chain-of-thought prompting works

#### 6.2 Zero-Shot and Few-Shot Prompting

- [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) - The original paper on chain-of-thought prompting
- [Prompting Guide CoT](https://www.promptingguide.ai/techniques/cot) - A detailed guide to chain-of-thought techniques

#### 6.3 Advanced Techniques

- [Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171) - The original paper on self-consistency
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601) - The original paper on Tree of Thoughts

### Next Chapter

[Chapter 7](../07_prompt_chaining/README.md) shows how to automate a complex workflow by breaking it into tasks and chaining the corresponding prompts.

---

[Next Chapter: Prompt Chaining and Task Decomposition →](../07_prompt_chaining/README.md)

---

> 📝 **Found an error or have a suggestion?** Please open an [issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
