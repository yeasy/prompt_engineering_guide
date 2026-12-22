## Chapter Summary

**Every change to a prompt, whether made by a person or by automatic optimization, should pass the same evaluation, go out to a small share of traffic first, and leave a way back to the old version.**

- **Automatic generation (12.1)**: The model proposes candidates and the scoring function selects among them. Include the original prompt in the comparison, and report final results on a test set that took no part in the search.
- **Optimization tools (12.2)**: Tools can record versions, run evaluations, and select examples, but platforms may shut down. Keep your own code repository as the source of truth for prompts and test sets.
- **Evaluation methods (12.3)**: If a rule can decide, do not ask a model. A judge model should give its reasoning before its scores, and pairwise comparisons should swap positions. Compare versions with a confidence interval or a significance test.
- **Evaluation tools (12.3.8)**: Regression checks compare old and new results case by case. Failed calls and missing safety cases should both block a release.
- **PromptOps (12.4)**: Manage the prompt, model, and parameters as one version. Assign rollout groups by user and compare with the old version over the same period. Log rollbacks, and rehearse them.
- **Cost management (12.5)**: Calculate from the usage the API reports and compare cost per successful task. Caching saves money only above the break-even hit rate, and low volume rarely justifies a dedicated project.
- **Hands-on exercises (12.6)**: Apply these methods end to end, from generating candidates to release and rollback.

### Further Reading

- [Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910): the APE paper
- [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409): the OPRO paper
- [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457): rewriting prompts through written reflection
- [DSPy documentation](https://dspy.ai/current/): signatures, optimizers, and evaluation
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685): biases of judge models and how to handle them
- [Promptfoo documentation](https://www.promptfoo.dev/docs/intro/): configuration, assertions, and CI integration

---

[Next Chapter: Platform-Specific Strategies →](../13_platform_specific/README.md)
