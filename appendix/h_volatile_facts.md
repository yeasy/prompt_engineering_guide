# 附录 H：快变事实核验表

<!-- volatile-meta: verified_at=2026-12-21 expires_at=2027-01-20 ttl_days=30 -->

本表是模型、API、平台状态与已公布未来切换点的唯一快变事实入口。表头记录整表的 30 天复核周期，个别条目会随官方公告更新；最新状态与生效日期请以对应条目及官方来源为准。

## 状态约定

- `current`：核验日已经生效且官方来源一致。
- `future`：官方已公布、但尚未到生效日；必须记录 `effective_at`，不能写成已生效事实。
- `conflict`：官方一手来源暂时矛盾；必须记录 `next_review_at`，正文不得自行选边。
- `resolved-conflict`：先前冲突已被新公告解决；必须保留 `previous=conflict` 与 `resolved_at`，避免旧结论复活。`resolved_at` 记录本账本完成状态迁移核验的日期，厂商事件的实际发生日期仍写在事实行中。

## 当前事实

<!-- volatile-status: id=openai-gpt-5.6 status=current -->

| 提供方 | 当前维护口径 | 权威入口 | 编辑要求 |
| --- | --- | --- | --- |
| OpenAI | 官方模型目录推荐从旗舰 `gpt-6.3-astra`（2026-12-11 发布，短上下文标准价 $8/$40）开始，`gpt-6.2-sol`（2026-11-17，$2/$10）面向日常编码与大规模智能体，`gpt-6.1-terra`（2026-10-26，$1/$5）面向视觉推理、精确电脑操作与自然写作，`gpt-6-luna`（2026-09-22，$0.10/$0.50）面向大批量低成本任务，四者上下文均为 1,050,000。GPT-6.3 Astra 可在 Responses API 中直接接收音频，并用 `video_read` 检查视频片段。`gpt-6.2-astra`（2026-11-17，$8/$40）、`gpt-6-astra`（2026-09-03，$10/$50）与 `gpt-6.1-sol`（2026-09-29，$2/$10）已退出旗舰区，仍在目录中。GPT-6.2 Astra 与 GPT-6.2 Sol 支持 beta 的 multi-agent。上一代 GPT-5.6 系列于 2026-07-09 发布并仍在目录中：`gpt-5.6-sol` 面向前沿能力，`gpt-5.6-terra` 平衡能力与成本，`gpt-5.6-luna` 面向高吞吐；`gpt-5.6` 别名路由到 Sol；`gpt-5.6-sol` 的 $4/$20 促销价已结束，现价为 $5/$30。GPT-4o、GPT-4o mini、GPT-4.1 与 GPT-4.1 mini 的快照已宣布于 2027-01-14 下线（推荐替代 `gpt-6-luna`）。`o3` 与 `o3-pro` 已于 2026-12-11 关停，官方替代为 `gpt-6.2-sol`（o3-pro 对应 Responses API 的 `reasoning.mode: pro`）。Responses API 支持该系列，并新增 Programmatic Tool Calling、显式 prompt caching、持久化 reasoning，以及 beta 的 multi-agent orchestration。 | [Models](https://developers.openai.com/api/docs/models), [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [API changelog](https://developers.openai.com/api/docs/changelog), [GPT-6 model guidance](https://developers.openai.com/api/docs/guides/latest-model) | 新工作流以 Responses API 为主；multi-agent 必须标 beta。模型别名会隐藏具体路由，生产记录必须保存实际 model snapshot。 |

<!-- volatile-status: id=anthropic-sonnet-5 status=current -->
<!-- volatile-status: id=anthropic-fable-access status=resolved-conflict previous=conflict resolved_at=2026-07-10 -->

| 提供方 | 当前维护口径 | 权威入口 | 编辑要求 |
| --- | --- | --- | --- |
| Anthropic | `claude-opus-5-6`（$4/$20）与 `claude-sonnet-5-6`（$2/$10）于 2026-12-21 发布，均为 1M 上下文、128K 最大输出，Adaptive Thinking 常开且不可关闭（`disabled` 与 `between_tools` 都返回 400），默认 `effort=medium`；Opus 5.6 是官方模型页“不确定用哪个模型时”的起点，使用它须满足 30 天数据保留要求（符合零数据保留资格的组织除外）。`claude-opus-5-5`（2026-09-22 发布）与 `claude-sonnet-5-5`（2026-09-28 发布）随之移入 Legacy，单价与 5.6 相同；Opus 5.5 的思考同样常开，Sonnet 5.5 最低档为 `between_tools`。四者都不支持强制工具调用与 assistant prefill。`claude-haiku-5-5` 于 2026-10-07 发布，1M 上下文、128K 最大输出、Adaptive Thinking 默认开启，按提示长度分档计价（不超过 100,000 token 时 $0.10/$0.50，超过时 $0.50/$2.50），不接受非默认 sampling 参数与 assistant prefill。Legacy models 折叠区现含 Fable 5.1、Fable 5、Opus 5.5、Sonnet 5.5、Opus 5、Sonnet 5、Opus 4.8/4.7/4.6、Sonnet 4.6 与 Haiku 4.5（仍可用，建议迁移）；Opus 4.5 已于 2026-11-23 宣布弃用，将于 2027-01-22 在 Claude API 上退役；Sonnet 4.5 已于 2026-09-30 宣布弃用、2026-11-30 在 Claude API 退役。`claude-opus-5` 于 2026-07-24 发布，$5/$25、1M 上下文、128K 最大输出、Adaptive Thinking；`claude-opus-4-1-20250805` 已按官方 model deprecations 于 2026-08-05 退役（Retired），不再属于 Legacy 折叠区，请求会失败。`claude-sonnet-5` 于 2026-06-30 发布，1M 上下文、128K 最大输出，Adaptive Thinking 默认开启。Claude Fable 5 / Mythos 5 于 6 月 9 日发布、6 月 12 日暂停，并于 7 月 1 日恢复访问；Fable 5 为 GA，规格含 1M 上下文、128K 输出、Adaptive Thinking 常开和 $10/$50 价格，Mythos 5 现仅向通过 Anthropic 验证计划（如 Cyber Verification Program）的组织开放。**2026-09-01 Anthropic 发布 Claude Fable 5.1（`claude-fable-5-1`）与 Mythos 5.1，Fable 5 随之被移入 Legacy 折叠区**；**2026-11-09 Anthropic 发布 Claude Fable 5.2（`claude-fable-5-2`，$8/$40、1M 上下文、128K 最大输出、Adaptive Thinking 常开，不支持强制工具调用与 assistant prefill）与 Mythos 5.2，Fable 5.1 随之被移入 Legacy 折叠区**；Fable 5.2 / 5.1 与 Mythos 5.2 / 5.1 的缓存命中价为基础输入的 2.5%，Opus 与 Sonnet 的 5.6、5.5 为 5%，其余型号为 10%。 | [Claude release notes](https://platform.claude.com/docs/en/release-notes/overview), [Models overview](https://platform.claude.com/docs/en/models/overview), [Introducing Fable 5 and Mythos 5](https://platform.claude.com/docs/en/models/fable-5/introducing-claude-fable-5-and-claude-mythos-5), [Access statement](https://www.anthropic.com/news/fable-mythos-access), [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) | 不再沿用“Fable 5 访问暂停”的冲突期结论；不预测未发布模型，不把 beta 当 GA。“最强/旗舰”须区分 Fable 系当前型号（**现为 Fable 5.2**）与当前 Opus 档最新型号（现为 Opus 5.6）；Legacy 折叠区中的型号（**含 Fable 5.1 与 Fable 5**）不得写成最强或推荐，Fable 与 Sonnet 的 thinking、拒绝和可用性行为必须分别处理。 |

<!-- volatile-status: id=google-gemini-models status=current -->

| 提供方 | 当前维护口径 | 权威入口 | 编辑要求 |
| --- | --- | --- | --- |
| Google | Gemini 3.x、实时多模态与 Deep Think 以 Google AI 文档为准。Gemini Carbon、Neon、Helium、Hydrogen 均为 1M 上下文（实时系列另计：2026-12-16 GA 的 `gemini-live-1` 为 128K，2026-12-02 发布的 `gemini-4-live` 输入上限为 131,072，`gemini-4-live-translate` 为 16,384）：`gemini-4-carbon`（2026-11-10 GA）是能力最强的推理模型，不提供免费层，付费层 $4/$20（$2/$10 介绍价已于 2026-11-30 结束）；`gemini-4-neon`（2026-11-18 GA，$3/$15，不提供免费层）面向复杂软件工程、知识工作与科学工作流，主打前沿级智能与快速的端到端任务完成；`gemini-helium`（2026-12-18 GA，$1.50/$7.50，免费层可用，型号 ID 不带 `4`）面向大批量任务、并行子智能体与日常复杂任务，接替同价的 `gemini-4-hydrogen`（2026-11-12 GA，仍可用），官方提供从 Hydrogen 与 3.8 Flash 迁移的指南；`gemini-4-argon`（2026-10-13 GA）已于 2026-12-01 宣布弃用，12-15 起既有项目的请求自动转到 `gemini-4-carbon` 并按其价格计费，新项目不能调用。`gemini-3.8-flash`（2026-09-02 发布）现标为上一代 Flash（1,048,576 输入 / 65,536 输出 token）；`gemini-3.6-flash`（同样限制）与 `gemini-3.5-flash-lite` 为 Stable；`gemini-3.7-flash` 与 `gemini-3.5-flash` 已于 2026-10-08 弃用，不能再在 AI Studio 中选择，API 请求分别自动转到 `gemini-3.8-flash` 与 `gemini-3.6-flash`（端点不关停）；`gemini-2.5-pro` 与 `gemini-2.5-flash` 已弃用，2026-12-01 起请求分别自动转到 `gemini-3.8-flash` 与 `gemini-3.5-flash-lite`，`gemini-2.5-flash-lite` 未弃用；`gemini-3.1-pro-preview` 仍为 Preview；生产默认优先固定 Stable model ID，Preview 只用于接受预览变动的评测。 | [Gemini models](https://ai.google.dev/gemini-api/docs/models), [Gemini API release notes](https://ai.google.dev/gemini-api/docs/changelog), [Deprecations](https://ai.google.dev/gemini-api/docs/deprecations) | 同一书内只使用官方命名；不把 `latest` 别名或 Preview 当作固定生产快照，升级前记录精确 ID 并重跑评测。 |

<!-- volatile-status: id=anthropic-sonnet-pricing status=current -->

| 提供方 | 当前维护口径 | 权威入口 | 编辑要求 |
| --- | --- | --- | --- |
| Anthropic（Sonnet 5 价格） | 发布时按介绍价公布的 $2/$10 每百万 token，已于 2026-08-10 转为标准价；官方同时声明原定 2026-09-01 涨到 $3/$15 的调整**不会发生**。当前价格页对 Sonnet 5 列出输入 $2、输出 $10、缓存读取 $0.20 每百万 token；2026-09-28 发布的 Sonnet 5.5 输入、输出与缓存写入价与它相同，缓存读取已于 2026-10-07 下调为 $0.10；2026-12-21 发布的 Sonnet 5.6 各项单价与 Sonnet 5.5 相同。 | [Claude release notes](https://platform.claude.com/docs/en/release-notes/overview), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | 不得再把 $2/$10 写成有截止日的介绍价，也不得把 $3/$15 写成 Sonnet 5 的将来价或当前价。成本示例若沿用旧单价，必须在同处说明它只用于演示相对关系。 |

## 其他快变事实

<!-- volatile-status: id=kimi-api-context status=current -->

| 类别 | 当前维护口径 | 权威入口 | 编辑要求 |
| --- | --- | --- | --- |
| Kimi API 上下文 | 按 API 模型系列核对窗口上限；第 2.4 节分列 K3 与 K2；官方已公告计划 2026 年 12 月底下线全部 K2 系列。 | [Kimi 模型规格](https://platform.kimi.com/docs/pricing/chat) | 模型更新或退役时同步修订第 2.4 节。 |
| MCP | MCP prompt、resource、tool 与 server 的语义以当前规范为准。 | [MCP Specification](https://modelcontextprotocol.io/specification) | token 节省等数字必须有来源或标为示意。 |
| 评估与成本 | PromptOps、A/B eval、token 成本与 benchmark 只作为 dated snapshot。 | 官方 pricing、eval 工具文档和论文 | 不能把示例数据写成通用收益。 |

## 已公布的未来切换点

已公布的模型退役、请求改路由和价格切换日期，见上文 OpenAI、Claude 与 Gemini 的事实行。

## 维护规则

1. 每次核验只使用厂商官方文档、官方 changelog 或正式公告。
2. `verified_at + ttl_days` 必须精确等于 `expires_at`；TTL 固定为 30 天。
3. 任何 `future` 事项在生效日前不得改成 `current`；任何冲突从 `conflict` 迁移为 `resolved-conflict` 时必须保留解决证据与日期。
4. benchmark、价格、上下文和模型推荐只作为 dated snapshot；生产选择必须由自己的评测、成本和延迟预算决定。
