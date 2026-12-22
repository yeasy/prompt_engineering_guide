# Chapter 12: Automated Prompt Engineering

Once a prompt is in production, changing it is often harder than writing it was. Fixing one problem can create another, and a new model can change both behavior and cost. Trying a few examples by hand will not tell you whether a change is ready to release.

This chapter is about using data to decide every change to a prompt. Automatic optimization proposes candidates, evaluation judges them, PromptOps releases them safely and rolls them back, and cost analysis shows whether an optimization pays. Evaluation is the foundation: without reliable cases and pass criteria, the other three have nothing to stand on.

## Chapter Map

- [12.1 Automated Prompt Generation Techniques](12.1_auto_generation.md): How APE, OPRO, GEPA, and other methods propose and select candidate prompts.
- [12.2 Prompt Optimization and Tuning Tools](12.2_optimization_tools.md): What the tools for templates, version records, debugging, and automatic optimization are for, with starter code.
- [12.3 Evaluation Frameworks and Quality Metrics](12.3_evaluation.md): Metrics, test sets, judge models, and how to tell whether a difference is credible.
  - [12.3.8 Evaluation Tools and Platforms in Detail](12.3_1_evaluation_tools.md): Promptfoo, DeepEval, and other tools, plus a regression-check script for CI.
- [12.4 PromptOps: Managing Prompts in Production](12.4_promptops.md): Version control, staged environments, gradual rollout, and rollback.
- [12.5 A PromptOps Cost Management Framework: From Token Economics to Enterprise Optimization](12.5_promptops_cost_management.md): Billing rules, what caching and batch processing save, and whether an investment pays off.
- [12.6 Hands-On Exercises](12.6_practice.md): Five exercises with points to check.
- [Chapter Summary](summary.md)
