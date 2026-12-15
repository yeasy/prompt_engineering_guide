# Appendix I: Path to Production

This path preserves the existing chapter numbering and organizes material from across the book into six successive acceptance gates. Advance only when you can reproduce the current stage’s acceptance artifacts and the budget is acceptable. Complexity is no substitute for maturity.

## 1. Prompt Contract

<!-- production-stage: order=1 id=prompt-contract link=../03_prompt_structure/3.5_structured_output.md artifact=prompt.md+schema.json -->

Start by defining the task, input boundaries, refusal conditions, and output schema as described in [Structured Output](../03_prompt_structure/3.5_structured_output.md). The acceptance artifacts are a version-controlled `prompt.md` and a strict `schema.json`. Do not proceed to evaluation until field definitions, required fields, and failure behavior are clear.

[structured_extraction prompt](../examples/packages/structured_extraction/prompt.md) · [Runnable example and test data](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/structured_extraction)

## 2. Evaluation

<!-- production-stage: order=2 id=eval link=../12_automated_pe/12.3_evaluation.md artifact=cases.jsonl+grader-report.json -->

Follow the [Evaluation Framework](../12_automated_pe/12.3_evaluation.md) to create normal, boundary, and refusal cases. Run deterministic graders first. The acceptance artifacts are `cases.jsonl` and `grader-report.json`, which records the grader version, pass rate, and failed cases.

## 3. Context

<!-- production-stage: order=3 id=context link=../09_rag/9.3_rag_prompt_optimization.md artifact=evidence-pack.json+citation-audit.json -->

Integrate [Retrieval and Context Assembly](../09_rag/9.3_rag_prompt_optimization.md) only after the contract passes offline tests. The acceptance artifacts are a replayable `evidence-pack.json` and a `citation-audit.json` that checks citation coverage item by item.

[grounded_qa prompt](../examples/packages/grounded_qa/prompt.md) · [Runnable example and test data](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/grounded_qa)

## 4. Deterministic Workflow

<!-- production-stage: order=4 id=deterministic-workflow link=../07_prompt_chaining/7.4_case_study.md artifact=workflow-trace.json+replay-result.json -->

Follow [Multistep Workflows](../07_prompt_chaining/7.4_case_study.md) to first implement any branching, validation, retries, and state transitions you can express in ordinary code as a deterministic workflow. The acceptance artifacts are `workflow-trace.json` and `replay-result.json`, which shows that identical inputs produce identical results.

[deterministic_workflow prompt](../examples/packages/deterministic_workflow/prompt.md) · [Runnable example and test data](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/deterministic_workflow)

## 5. Single Agent

<!-- production-stage: order=5 id=single-agent link=../08_react_tools/8.4_agent_prompts.md artifact=tool-policy.json+agent-trace.json -->

Move on to [Single-Agent Prompt Design](../08_react_tools/8.4_agent_prompts.md) only when the task requires the model to select tools or revise its plan at runtime. The acceptance artifacts are a `tool-policy.json` that grants the minimum necessary permissions and an `agent-trace.json` that records calls, approvals, costs, latency, and the reason for termination.

## 6. Multiple Agents

<!-- production-stage: order=6 id=multi-agent link=../14_future/14.2_multi_agent.md artifact=task-graph.json+handoff-trace.json -->

Move to multiple agents only when independent workflows have clear boundaries and can run in parallel, and when [Multi-Agent Orchestration](../14_future/14.2_multi_agent.md) delivers measurable gains over the single-agent baseline. The acceptance artifacts are a `task-graph.json` that records dependencies and a `handoff-trace.json` that tracks responsibilities, inputs, outputs, and aggregation rules.

## Release Gate for All Stages

At every stage, record the exact model snapshot, number of trials, cost per trial, and latency. Only a person or a scheduled job may initiate paid trials. Routine pushes and pull requests must not automatically consume the trial budget. If any stage fails, return to the most recent simpler stage that passed.
