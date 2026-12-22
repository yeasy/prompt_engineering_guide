# Appendix I: Path to Production

This appendix organizes material from across the book into six stages, each with its own acceptance criteria. Move on only when you can reproduce the current stage's artifacts and the cost is acceptable. If an earlier stage already meets your needs, stop there.

## 1. Prompt Contract

<!-- production-stage: order=1 id=prompt-contract link=../03_prompt_structure/3.5_structured_output.md artifact=prompt.md+schema.json -->

Define the task, input boundaries, refusal conditions, and output schema as described in [Structured Output](../03_prompt_structure/3.5_structured_output.md). The acceptance artifacts are a version-controlled `prompt.md` and a strict `schema.json`. Do not proceed to evaluation until field definitions, required fields, and failure behavior are clear.

[structured_extraction prompt](../examples/packages/structured_extraction/prompt.md) · [Runnable example and test data](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/structured_extraction)

## 2. Evaluation

<!-- production-stage: order=2 id=eval link=../12_automated_pe/12.3_evaluation.md artifact=cases.jsonl+grader-report.json -->

Follow the [Evaluation Framework](../12_automated_pe/12.3_evaluation.md) to create normal, boundary, and refusal cases. Run deterministic, code-based graders first. The acceptance artifacts are `cases.jsonl` and `grader-report.json`, which records the grader version, pass rate, and failed cases.

## 3. Context

<!-- production-stage: order=3 id=context link=../09_rag/9.3_rag_prompt_optimization.md artifact=evidence-pack.json+citation-audit.json -->

Once the prompt passes offline tests, add [retrieval](../09_rag/9.2_retrieval_strategies.md) and [context assembly](../09_rag/9.3_rag_prompt_optimization.md). The acceptance artifacts are a replayable `evidence-pack.json` and a `citation-audit.json` that checks each citation.

[grounded_qa prompt](../examples/packages/grounded_qa/prompt.md) · [Runnable example and test data](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/grounded_qa)

## 4. Deterministic Workflow

<!-- production-stage: order=4 id=deterministic-workflow link=../07_prompt_chaining/7.4_case_study.md artifact=workflow-trace.json+replay-result.json -->

If ordinary code can handle the branching, validation, retries, and state transitions, build them as a deterministic workflow first, following [Multistep Workflows](../07_prompt_chaining/7.4_case_study.md). The acceptance artifacts are `workflow-trace.json` and `replay-result.json`, which shows that identical inputs produce identical results. Use saved model outputs for the replay.

[deterministic_workflow prompt](../examples/packages/deterministic_workflow/prompt.md) · [Runnable example and test data](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/deterministic_workflow)

## 5. Single Agent

<!-- production-stage: order=5 id=single-agent link=../08_react_tools/8.4_agent_prompts.md artifact=tool-policy.json+agent-trace.json -->

Use a [single agent](../08_react_tools/8.4_agent_prompts.md) only when the task requires the model to select tools or revise its plan at runtime. The acceptance artifacts are a `tool-policy.json` that grants the minimum necessary permissions and an `agent-trace.json` that records calls, approvals, costs, latency, and the reason for termination.

## 6. Multiple Agents

<!-- production-stage: order=6 id=multi-agent link=../14_future/14.2_multi_agent.md artifact=task-graph.json+handoff-trace.json -->

Use [multiple agents](../14_future/14.2_multi_agent.md) only when the task divides into independent parts that have clear boundaries and can run in parallel, and when tests show an improvement over the single-agent baseline. The acceptance artifacts are a `task-graph.json` that records dependencies and a `handoff-trace.json` that tracks responsibilities, inputs, outputs, and aggregation rules.

## Release Gate for All Stages

At every stage, record the exact model snapshot, number of trials, cost per trial, and latency. Only a person or a scheduled job may start paid trials; routine pushes and pull requests must not trigger them. If a stage fails, return to the most recent stage that passed.
