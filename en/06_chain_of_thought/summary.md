## Chapter Summary

**More reasoning usually helps with multistep tasks such as math and logic, and helps much less elsewhere. Whether to get it through the prompt or from a reasoning model should depend on accuracy, latency, and cost measured on the same samples.**

- **How chain of thought works and its limits (6.1)**: Steps must come before the answer so that later steps can use intermediate results. The reasoning a model writes may not be how it reached the answer, so it is not audit evidence.
- **Zero-shot and few-shot prompting (6.2)**: Try a trigger phrase first, and add examples when you need fixed steps or a fixed format. When you ask the model to check its work, say how.
- **Self-consistency (6.3)**: Sample independently and vote. Keep parsing failures in the denominator, and return no answer when there is a tie or weak agreement.
- **Tree of Thoughts (6.4)**: Use it for problems that need exploration and have intermediate states you can evaluate, and let a program handle the search and the final check. Self-revision without external feedback can lower accuracy.
- **Reasoning models (6.5)**: State the goal, constraints, and deliverables clearly. Control depth with API parameters, and check for truncated responses.
- **Selection and escalation (6.6)**: Confirm that the errors really come from reasoning, and then choose the cheapest configuration that meets your targets. If a program can check the result, start with a fast model and escalate when the check fails.

For practice, run `python3 examples/03_chain_of_thought.py` from the repository root. Write the two equations for the chickens and rabbits problem, then check your answer against the head and leg counts. The [example code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/03_chain_of_thought.py) simulates responses locally and requires no API key.

### Further Reading

- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903): The original paper on chain-of-thought prompting
- [To CoT or not to CoT? Chain-of-thought helps mainly on math and symbolic reasoning](https://arxiv.org/abs/2409.12183): Which tasks benefit from chain-of-thought prompting
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171): The original paper on self-consistency
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601): One of the papers that introduced Tree of Thoughts
- [Reasoning Models Don't Always Say What They Think](https://arxiv.org/abs/2505.05410): Whether a reasoning model's chain of thought is faithful

---

[Next Chapter: Prompt Chaining and Task Decomposition →](../07_prompt_chaining/README.md)
