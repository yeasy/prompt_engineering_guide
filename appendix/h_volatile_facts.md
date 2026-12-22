# 附录 H：快变事实核验表

<!-- volatile-meta: verified_at=2026-12-22 expires_at=2027-01-21 ttl_days=30 -->

本附录收录变化较快的事实，包括各厂商的型号、价格、限制和已公布的变更。整表每 30 天复核一次，个别条目随官方公告更新；最新状态和生效日期以官方来源为准。

读表时注意：

- **价格**：标准处理的输入/输出单价，按每百万 Token 计。Kimi 以人民币计价，其余为美元。
- **上下文与最大输出**：单位为 Token。
- **状态**：“现行”是厂商当前主推的型号；“旧型号”仍可调用，但已有后继型号，宜安排迁移；“预览”可能随时调整；“已弃用”是厂商已宣布退役，或已把请求转到其他型号。

## OpenAI

<!-- volatile-status: id=openai-gpt-5.6 status=current -->

| 型号 ID | 发布日期 | 价格 | 上下文/最大输出 | 定位 | 状态 |
| --- | --- | --- | --- | --- | --- |
| `gpt-6.3-astra` | 2026-12-11 | $8/$40 | 1,050,000/128,000 | 旗舰，用于复杂编码、视觉设计和研究 | 现行 |
| `gpt-6.2-sol` | 2026-11-17 | $2/$10 | 1,050,000/128,000 | 日常编码与大规模智能体 | 现行 |
| `gpt-6.1-terra` | 2026-10-26 | $1/$5 | 1,050,000/128,000 | 视觉推理、精确电脑操作与自然写作 | 现行 |
| `gpt-6-luna` | 2026-09-22 | $0.10/$0.50 | 1,050,000/128,000 | 大批量、低成本的小任务 | 现行 |
| `gpt-6.2-astra` | 2026-11-17 | $8/$40 | 1,050,000/128,000 | 编码、电脑操作与文档编辑 | 旧型号 |
| `gpt-6.1-sol` | 2026-09-29 | $2/$10 | 1,050,000/128,000 | 复杂编码与专业工作 | 旧型号 |
| `gpt-6-sol` | 2026-09-22 | $2/$10 | 1,050,000/128,000 | 复杂编码与智能体流程 | 旧型号 |
| `gpt-6-astra` | 2026-09-03 | $10/$50 | 1,050,000/128,000 | 复杂推理、编码和研究 | 旧型号 |
| `gpt-5.6-sol` | 2026-07-09 | $5/$30 | 1,050,000/128,000 | 上一代，面向前沿能力 | 旧型号 |
| `gpt-5.6-terra` | 2026-07-09 | $2/$12 | 1,050,000/128,000 | 上一代，平衡能力与成本 | 旧型号 |
| `gpt-5.6-luna` | 2026-07-09 | $0.20/$1.20 | 1,050,000/128,000 | 上一代，面向高吞吐 | 旧型号 |

- **选型**：模型目录建议，不确定用哪个时从 GPT-6.3 Astra 开始。选型指南则建议多数 API 工作流从 GPT-6.2 Sol 起步，推理强度设为 `medium`；重复的小任务用 GPT-6 Luna。
- **关闭推理**：GPT-6.1 Terra、GPT-6 Sol、GPT-6 Luna 和 GPT-5.6 的三个型号可以把推理强度设为 `none`，其余型号不能关闭推理。
- **采样参数**：GPT-6 各型号开启推理时，请求中不能带 `temperature`、`top_p` 和 `top_logprobs`。
- **工具调用**：GPT-6.2 Astra、GPT-6.2 Sol、GPT-6.1 Sol、GPT-6.1 Terra 和 GPT-6 Astra 只能通过 Responses API 调用工具；GPT-6 Sol 和 GPT-6 Luna 在 Chat Completions 中须关闭推理才能调用函数。新工作流应优先使用 Responses API。
- **长输入**：输入上限为 922,000 个 Token。超过 272,000 个 Token 时，整次请求的输入按 2 倍、输出按 1.5 倍计价。
- **音频与视频**：GPT-6.3 Astra 可以在 Responses API 中直接接收音频，并用 `video_read` 检查视频片段。
- **多智能体（beta）**：支持 GPT-6.3 Astra、GPT-6.2 Astra、GPT-6.2 Sol、GPT-6.1 Sol 和 GPT-5.6 的三个型号。
- **GPT-5.6 新增的能力**：程序化工具调用（Programmatic Tool Calling）、显式提示词缓存控制、推理内容跨轮保留（persisted reasoning），以及 beta 阶段的多智能体编排，均可在 Responses API 中使用。
- **别名**：`gpt-5.6` 指向 `gpt-5.6-sol`。别名不显示实际使用的版本，生产环境应记录响应中的模型快照。
- **促销价**：`gpt-5.6-sol` 的 $4/$20 促销价已经结束。
- **退役**：`o3` 和 `o3-pro` 已于 2026-12-11 关停，由 `gpt-6.2-sol` 替代，`o3-pro` 对应 Responses API 的 `reasoning.mode: pro`。GPT-4o、GPT-4o mini、GPT-4.1 和 GPT-4.1 mini 将于 2027-01-14 下线，官方建议改用 `gpt-6-luna`。

官方来源：[模型目录](https://developers.openai.com/api/docs/models) · [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [选型指南](https://developers.openai.com/api/docs/guides/model-selection) · [价格](https://developers.openai.com/api/docs/pricing) · [弃用公告](https://developers.openai.com/api/docs/deprecations) · [更新日志](https://developers.openai.com/api/docs/changelog) · [GPT-6 使用指南](https://developers.openai.com/api/docs/guides/latest-model) · [多智能体](https://developers.openai.com/api/docs/guides/responses-multi-agent)

## Anthropic

<!-- volatile-status: id=anthropic-sonnet-5 status=current -->
<!-- volatile-status: id=anthropic-fable-access status=resolved-conflict previous=conflict resolved_at=2026-07-10 -->
<!-- volatile-status: id=anthropic-sonnet-pricing status=current -->

| 型号 ID | 发布日期 | 价格 | 上下文/最大输出 | 定位 | 状态 |
| --- | --- | --- | --- | --- | --- |
| `claude-fable-5-2` | 2026-11-09 | $8/$40 | 1M/128K | 高难度推理与长时间运行的智能体 | 现行 |
| `claude-opus-5-6` | 2026-12-21 | $4/$20 | 1M/128K | 智能体编码与知识工作，多数任务的起点 | 现行 |
| `claude-sonnet-5-6` | 2026-12-21 | $2/$10 | 1M/128K | 兼顾速度与能力 | 现行 |
| `claude-haiku-5-5` | 2026-10-07 | 提示词不超过 100,000 Token 时 $0.10/$0.50，超过时 $0.50/$2.50 | 1M/128K | 分类、抽取和路由等轻量任务 | 现行 |
| `claude-mythos-5-2` | 2026-11-09 | $8/$40 | 1M/128K | 仅向通过验证的组织开放 | 现行 |
| `claude-fable-5-1`、`claude-mythos-5-1` | 2026-09-01 | $10/$50 | 1M/128K | Fable 5.2、Mythos 5.2 的前代 | 旧型号 |
| `claude-fable-5`、`claude-mythos-5` | 2026-06-09 | $10/$50 | 1M/128K | Fable 5.1、Mythos 5.1 的前代 | 旧型号 |
| `claude-opus-5-5` | 2026-09-22 | $4/$20 | 1M/128K | Opus 5.6 的前代 | 旧型号 |
| `claude-opus-5` | 2026-07-24 | $5/$25 | 1M/128K | Opus 5.5 的前代 | 旧型号 |
| `claude-sonnet-5-5` | 2026-09-28 | $2/$10 | 1M/128K | Sonnet 5.6 的前代 | 旧型号 |
| `claude-sonnet-5` | 2026-06-30 | $2/$10 | 1M/128K | Sonnet 5.5 的前代 | 旧型号 |
| `claude-opus-4-8` | 2026-05-28 | $5/$25 | 1M/128K | 早期 Opus | 旧型号 |
| `claude-opus-4-7` | 2026-04-16 | $5/$25 | 1M/128K | 早期 Opus | 旧型号 |
| `claude-opus-4-6` | 2026-02-05 | $5/$25 | 1M/128K | 早期 Opus | 旧型号 |
| `claude-sonnet-4-6` | 2026-02-17 | $3/$15 | 1M/128K | 早期 Sonnet | 旧型号 |
| `claude-haiku-4-5` | 2025-10-15 | $1/$5 | 200K/64K | Haiku 5.5 的前代 | 旧型号 |
| `claude-opus-4-5` | 2025-11-24 | $5/$25 | 200K/64K | 早期 Opus | 已弃用 |

- **选型**：官方模型页建议多数任务从 Opus 5.6 开始；高难度推理和长时间运行的智能体，或提高 `effort` 后 Opus 5.6 仍不能达标时，改用 Fable 5.2。
- **关闭思考**：
  - Fable 与 Mythos 各型号、Opus 5.6、Opus 5.5 和 Sonnet 5.6 始终开启，传入 `disabled` 返回 400。
  - Sonnet 5.5 同样不能关闭，但在 `effort` 不高于 `high` 时可用 `between_tools` 省去回答前的思考；其他型号传入 `between_tools` 返回 400。
  - Haiku 5.5 和 Opus 5 默认开启，`effort` 不高于 `high` 时可以关闭；Sonnet 5 默认开启，可以关闭。
  - Opus 4.5 至 4.8、Sonnet 4.6 和 Haiku 4.5 默认关闭。
- **思考预算**：Claude 4.7 及以后的型号不接受 `budget_tokens`，返回 400；4.6 仍接受，但已弃用；Opus 4.5 和 Haiku 4.5 只支持这种方式。
- **默认 `effort`**：Opus 5.6、Opus 5.5、Sonnet 5.6 和 Haiku 5.5 为 `medium`，其他支持该参数的型号为 `high`。
- **强制工具调用**：Fable、Mythos 的 5.2 和 5.1，以及 Opus、Sonnet 的 5.6 和 5.5 都不支持。
- **预填充**：Claude 4.6 及以后的型号都不支持。
- **采样参数**：Claude 4.7 及以后的型号不接受非默认的 `temperature`、`top_p` 和 `top_k`。使用 API 版本 `2026-10-21` 时，任何型号只要传入这三个参数就返回 400。
- **数据保留**：使用 Fable、Mythos 各型号和 Opus 5.6，须允许 Anthropic 保留数据 30 天，符合零数据保留条件的组织除外。
- **缓存命中价**：Fable、Mythos 的 5.2 和 5.1 为基础输入价的 2.5%，Opus、Sonnet 的 5.6 和 5.5 为 5%，其余型号为 10%。
- **Sonnet 价格**：Sonnet 5 发布时的介绍价 $2/$10 已于 2026-08-10 转为标准价，原定 2026-09-01 涨到 $3/$15 的计划取消；缓存读取为 $0.20。Sonnet 5.5 的输入、输出和缓存写入价与它相同，缓存读取自 2026-10-07 起降为 $0.10。Sonnet 5.6 的各项单价与 Sonnet 5.5 相同。
- **Mythos 的访问范围**：只向通过 Anthropic 验证计划（如 Cyber Verification Program）的组织开放。
- **Fable 5 的访问记录**：Claude Fable 5 与 Mythos 5 于 2026-06-09 发布，06-12 暂停访问，07-01 恢复。
- **退役**：Opus 4.5 于 2026-11-23 宣布弃用，2027-01-22 退役。Sonnet 4.5 于 2026-09-30 宣布弃用，已于 2026-11-30 退役；`claude-opus-4-1-20250805` 已于 2026-08-05 退役。请求已退役的型号会失败。

官方来源：[模型概览](https://platform.claude.com/docs/en/models/overview) · [价格](https://platform.claude.com/docs/en/about-claude/pricing) · [弃用公告](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [发布说明](https://platform.claude.com/docs/en/release-notes/overview) · [思考配置](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration) · [数据保留](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) · [Fable 5](https://platform.claude.com/docs/en/models/fable-5/overview) · [Fable 5 与 Mythos 5 访问声明](https://www.anthropic.com/news/fable-mythos-access)

## Google

<!-- volatile-status: id=google-gemini-models status=current -->

| 型号 ID | 发布日期 | 价格 | 上下文/最大输出 | 定位 | 状态 |
| --- | --- | --- | --- | --- | --- |
| `gemini-4-carbon` | 2026-11-10 | $4/$20 | 1,048,576/65,536 | 能力最强的推理模型 | 现行 |
| `gemini-4-neon` | 2026-11-18 | $3/$15 | 1,048,576/65,536 | 复杂软件工程、知识工作与科学工作流，完成任务快 | 现行 |
| `gemini-helium` | 2026-12-18 | $1.50/$7.50 | 1,048,576/65,536 | 大批量任务、并行子智能体与日常复杂任务 | 现行 |
| `gemini-3.5-flash-lite` | 2026-07-21 | $0.30/$2.50 | 1,048,576/65,536 | 低延迟、低成本的通用任务 | 现行 |
| `gemini-live-1` | 2026-12-16 | 文本 $0.75/$4.50，音频 $3/$12 | 131,072/65,536 | 实时语音与多模态对话 | 现行 |
| `gemini-4-live-translate` | 2026-12-02 | 音频 $3.50/$21 | 16,384/32,768 | 实时翻译 | 现行 |
| `gemini-4-live` | 2026-12-02 | 文本 $0.75/$4.50，音频 $3/$12 | 131,072/65,536 | 实时对话，生产环境推荐改用 `gemini-live-1` | 旧型号 |
| `gemini-4-hydrogen` | 2026-11-12 | $1.50/$7.50 | 1,048,576/65,536 | Helium 的前代 | 旧型号 |
| `gemini-3.8-flash` | 2026-09-02 | $0.75/$3.75，2027-01-01 起 $1.50/$7.50 | 1,048,576/65,536 | 上一代 Flash | 旧型号 |
| `gemini-3.6-flash` | 2026-07-21 | $0.75/$3.75，2027-01-01 起 $1.50/$7.50 | 1,048,576/65,536 | 更早的 Flash | 旧型号 |
| `gemini-2.5-flash-lite` | 2025-07-22 | $0.10/$0.40 | 1,048,576/65,536 | 仅限用过 Gemini 2.5 的项目 | 旧型号 |
| `gemini-3.1-pro-preview` | 2026-02-19 | 提示词不超过 200,000 Token 时 $2/$12，超过时 $4/$18 | 1,048,576/65,536 | 只宜用于能接受变动的评测 | 预览 |

以下型号已弃用，请求自动转到替代型号：

| 型号 ID | 发布日期 | 宣布弃用或转发日期 | 替代型号 |
| --- | --- | --- | --- |
| `gemini-4-argon` | 2026-10-13 | 2026-12-01 宣布弃用，12-15 起转发 | `gemini-4-carbon` |
| `gemini-3.7-flash` | 2026-08-13 | 2026-10-08 弃用 | `gemini-3.8-flash` |
| `gemini-3.5-flash` | 2026-05-19 | 2026-10-08 弃用 | `gemini-3.6-flash` |
| `gemini-2.5-pro` | 2025-06-17 | 2026-12-01 起转发 | `gemini-3.8-flash` |
| `gemini-2.5-flash` | 2025-06-17 | 2026-12-01 起转发 | `gemini-3.5-flash-lite` |

- **弃用型号的使用**：这些型号不能再在 AI Studio 中选择。`gemini-3.7-flash` 和 `gemini-3.5-flash` 的 API 端点不关停；`gemini-4-argon`、`gemini-2.5-pro` 和 `gemini-2.5-flash` 的请求按替代型号计费。`gemini-4-argon` 只转发既有项目的请求，新项目不能调用。
- **免费层**：Carbon、Neon 和 3.1 Pro Preview 不提供；Helium 和 Hydrogen 提供。
- **价格变动**：Carbon 的 $2/$10 介绍价已于 2026-11-30 结束；3.8 Flash 和 3.6 Flash 的半价优惠到 2026-12-31 为止。自 2027-01-12 起，Gemini 4 各型号的缓存写入按输入价的 1.25 倍计费，可以在请求中关闭写入。
- **上下文**：Carbon、Neon、Helium 和 Hydrogen 的 1,048,576 个 Token 由输入、思考和输出共用；最大输出默认为 65,536，使用长输出（long decode）时最高可达 1,048,576。
- **关闭思考**：除 2.5 Flash-Lite 默认关闭外，其他文本型号都不能完全关闭思考。Helium、3.6 Flash 和 3.5 Flash-Lite 可以设为 `minimal`，效果接近关闭；Carbon、Neon、Hydrogen、3.8 Flash 和 3.1 Pro Preview 最低为 `low`。
- **默认思考强度**：Carbon、3.8 Flash 和 3.6 Flash 为 `medium`，Neon、Helium、Hydrogen 和 3.1 Pro Preview 为 `high`，3.5 Flash-Lite 为 `minimal`。
- **采样参数**：Gemini 3.5 Flash、3.5 Flash-Lite 及此后发布的型号会忽略取值范围内的 `temperature` 和 `top_p`，超出范围时返回 400；在 Interactions API 中传入 `top_k` 也返回 400。
- **迁移**：Helium 接替同价的 Hydrogen，型号 ID 中没有 `4`。官方提供从 Hydrogen 和 3.8 Flash 迁移的[指南](https://aistudio.google.com/docs/whats-new-gemini-helium)。
- **版本固定**：生产环境应使用具体的稳定版型号 ID，第一张表中除 `gemini-3.1-pro-preview` 外都是稳定版。预览版弃用前至少提前两周通知，`latest` 别名会随新版本切换。

官方来源：[模型目录](https://aistudio.google.com/docs/models) · [价格](https://aistudio.google.com/docs/pricing) · [思考配置](https://aistudio.google.com/docs/thinking) · [缓存](https://aistudio.google.com/docs/caching) · [弃用公告](https://aistudio.google.com/docs/deprecations) · [更新日志](https://aistudio.google.com/docs/changelog)

## Kimi

<!-- volatile-status: id=kimi-api-context status=current -->

| 型号 ID | 发布日期 | 价格 | 上下文 | 定位 | 状态 |
| --- | --- | --- | --- | --- | --- |
| `kimi-k3.1-pro` | 2026-10-24 | ¥13/¥68 | 1,048,576 | 旗舰，用于编码、3D 创作与金融研究 | 现行 |
| `kimi-k3.1-pro-highspeed` | 2026-10-24 | ¥26/¥136 | 1,048,576 | K3.1 Pro 的高速版，输出速度约为 2–3 倍 | 现行 |
| `kimi-k3` | 2026-07-16 | ¥20/¥100 | 1,048,576 | 上一代旗舰 | 旧型号 |
| `kimi-k2.7-code` | 2026-06 | ¥6.50/¥27 | 262,144 | 编码 | 已弃用 |
| `kimi-k2.7-code-highspeed` | 2026-06 | ¥13/¥54 | 262,144 | K2.7 Code 的高速版 | 已弃用 |
| `kimi-k2.6` | 2026-04-20 | ¥6.50/¥27 | 262,144 | 通用 | 已弃用 |

- **退役**：K2 系列自 2026-10-31 起不再向新用户开放，计划 2026 年 12 月底全部下线。
- **思考**：K3 和 K3.1 Pro 始终开启思考，用 `reasoning_effort` 调节强度，默认为 `max`。
- **最大输出**：K3 和 K3.1 Pro 的 `max_completion_tokens` 默认为 131,072，最高 1,048,576。
- **尚未开放的型号**：`kimi-k3.2-flash` 已于 2026-12-22 发布，API 尚未开放。

官方来源：[模型列表](https://platform.kimi.com/docs/models) · [价格与规格](https://platform.kimi.com/docs/pricing/chat) · [更新记录](https://platform.kimi.com/docs/changelog/index)

## 其他快变事实

- **MCP**：提示模板、资源、工具和服务器的定义以当前 [MCP 规范](https://modelcontextprotocol.io/specification)为准。
- **评测与成本**：基准测试成绩、价格、上下文长度和模型推荐只代表核验当日的情况。生产环境应根据自己的评测、成本和延迟要求选择模型。

## 维护规则

本节供修订本书时使用。各小节的源文件注释标明事实的状态：

- `current`：核验日已经生效且官方来源一致。
- `future`：官方已公布、但尚未到生效日；必须记录 `effective_at`，不能写成已生效事实。
- `conflict`：官方一手来源暂时矛盾；必须记录 `next_review_at`，正文不得自行选边。
- `resolved-conflict`：先前冲突已被新公告解决；必须保留 `previous=conflict` 与 `resolved_at`，以免重新采用旧结论。`resolved_at` 记录本表核实状态变化的日期，厂商事件的实际日期写在正文中。

核验时遵守以下规则：

1. 只使用厂商官方文档、官方更新日志或正式公告。
2. `verified_at + ttl_days` 必须等于 `expires_at`，`ttl_days` 固定为 30。
3. `future` 事项在生效日前不得改成 `current`；`conflict` 改为 `resolved-conflict` 时，必须保留解决证据与日期。

正文引用这些事实时：

- 只用官方名称，不预测未发布的型号，不把 beta 功能写成正式发布。
- 写“最强”或“旗舰”时，区分 Fable 系列（现为 Fable 5.2）和 Opus 系列（现为 Opus 5.6）；旧型号不写成最强或推荐。
- Fable 与 Sonnet 的思考、拒绝和可用性分别说明，不再沿用 Fable 5 暂停访问期间的结论。
- 不把 `latest` 别名或预览版当作固定的生产快照；升级前记录精确的型号 ID，并重跑评测。
- 成本示例沿用旧单价时，在同处说明它只用于演示相对关系。Sonnet 5 的 $2/$10 不写成有截止日的介绍价，$3/$15 也不写成它的当前价或将来价。
- Token 节省等数字须注明来源或标为示意；示例数据和某一天的评测结果不写成通用收益。
- Kimi 型号更新或退役时，同步修订第 2.4 节。
