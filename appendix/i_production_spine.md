# 附录 I：生产落地路径

本附录把分散在各章的内容组织成六个依次验收的阶段。当前阶段的产物可以复现、成本可以接受，才进入下一阶段；前面的阶段已经满足需求时，不必继续。

## 1. 提示词合同

<!-- production-stage: order=1 id=prompt-contract link=../03_prompt_structure/3.5_structured_output.md artifact=prompt.md+schema.json -->

按照[结构化输出](../03_prompt_structure/3.5_structured_output.md)一节，确定任务、输入边界、拒绝条件和输出 Schema。验收产物是纳入版本控制的 `prompt.md` 和严格的 `schema.json`。字段含义、必填项和失败时的处理方式都写清后，才能进入评测。

[structured_extraction 提示词](../examples/packages/structured_extraction/prompt.md) · [可运行示例与测试数据](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/structured_extraction)

## 2. 评测

<!-- production-stage: order=2 id=eval link=../12_automated_pe/12.3_evaluation.md artifact=cases.jsonl+grader-report.json -->

按照[评估体系](../12_automated_pe/12.3_evaluation.md)一节，编写正常、边界和应拒绝的用例，先运行由程序执行的确定性评分器。验收产物是 `cases.jsonl` 和 `grader-report.json`，后者记录评分器版本、通过率和失败样本。

## 3. 上下文

<!-- production-stage: order=3 id=context link=../09_rag/9.3_rag_prompt_optimization.md artifact=evidence-pack.json+citation-audit.json -->

离线测试通过后，再接入[检索](../09_rag/9.2_retrieval_strategies.md)并[组装上下文](../09_rag/9.3_rag_prompt_optimization.md)。验收产物是可重放的 `evidence-pack.json` 和逐条核对引用的 `citation-audit.json`。

[grounded_qa 提示词](../examples/packages/grounded_qa/prompt.md) · [可运行示例与测试数据](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/grounded_qa)

## 4. 确定性工作流

<!-- production-stage: order=4 id=deterministic-workflow link=../07_prompt_chaining/7.4_case_study.md artifact=workflow-trace.json+replay-result.json -->

分支、校验、重试和状态转换，凡能用普通代码实现的，先参照[多步骤工作流](../07_prompt_chaining/7.4_case_study.md)写成确定性流程。验收产物是 `workflow-trace.json` 和 `replay-result.json`，后者证明相同输入得到相同结果；重放时使用已保存的模型输出。

[deterministic_workflow 提示词](../examples/packages/deterministic_workflow/prompt.md) · [可运行示例与测试数据](https://github.com/yeasy/prompt_engineering_guide/tree/main/examples/packages/deterministic_workflow)

## 5. 单智能体

<!-- production-stage: order=5 id=single-agent link=../08_react_tools/8.4_agent_prompts.md artifact=tool-policy.json+agent-trace.json -->

任务需要模型在运行时选择工具或调整计划时，再采用[单智能体](../08_react_tools/8.4_agent_prompts.md)。验收产物是按最小权限编写的 `tool-policy.json`，以及记录调用、审批、成本、延迟和终止原因的 `agent-trace.json`。

## 6. 多智能体

<!-- production-stage: order=6 id=multi-agent link=../14_future/14.2_multi_agent.md artifact=task-graph.json+handoff-trace.json -->

任务可以拆成边界清楚、能够并行的独立部分，并且测试表明[多智能体](../14_future/14.2_multi_agent.md)优于单智能体基线时，才采用多智能体。验收产物是记录依赖关系的 `task-graph.json`，以及记录责任、输入、输出和汇总规则的 `handoff-trace.json`。

## 共同发布门

每个阶段都要记录准确的模型快照、试验次数、单次成本和延迟。付费试验只能由人工或定时任务启动，普通的推送和合并请求不得自动触发。某一阶段未通过时，退回最近一个已通过的阶段。
