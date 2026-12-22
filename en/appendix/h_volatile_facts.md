# Appendix H: Verification Checklist for Rapidly Changing Facts

<!-- volatile-meta: verified_at=2026-12-22 expires_at=2027-01-21 ttl_days=30 -->

This appendix records facts that change quickly: each provider's models, prices, limits, and announced changes. The whole appendix is reviewed every 30 days, and individual entries are updated as vendors make announcements. For the latest status and effective dates, consult the official sources.

When you read the tables:

- **Price** is the standard input/output price per million tokens. Kimi prices are in Chinese yuan, and all others are in US dollars.
- **Context and maximum output** are in tokens.
- **Status** is one of four values. “Current” models are the ones the provider now recommends. “Older” models can still be called but have a successor, so plan to migrate. “Preview” models may change at any time. “Deprecated” means the provider has announced retirement or already routes requests to another model.

## OpenAI

<!-- volatile-status: id=openai-gpt-5.6 status=current -->

| Model ID | Released | Price | Context/max output | Best for | Status |
| --- | --- | --- | --- | --- | --- |
| `gpt-6.3-astra` | 2026-12-11 | $8/$40 | 1,050,000/128,000 | Flagship for complex coding, visual design, and research | Current |
| `gpt-6.2-sol` | 2026-11-17 | $2/$10 | 1,050,000/128,000 | Everyday coding and agents at scale | Current |
| `gpt-6.1-terra` | 2026-10-26 | $1/$5 | 1,050,000/128,000 | Visual reasoning, precise computer use, and natural writing | Current |
| `gpt-6-luna` | 2026-09-22 | $0.10/$0.50 | 1,050,000/128,000 | Small tasks in high volume at low cost | Current |
| `gpt-6.2-astra` | 2026-11-17 | $8/$40 | 1,050,000/128,000 | Coding, computer use, and document editing | Older |
| `gpt-6.1-sol` | 2026-09-29 | $2/$10 | 1,050,000/128,000 | Complex coding and professional work | Older |
| `gpt-6-sol` | 2026-09-22 | $2/$10 | 1,050,000/128,000 | Complex coding and agentic workflows | Older |
| `gpt-6-astra` | 2026-09-03 | $10/$50 | 1,050,000/128,000 | Complex reasoning, coding, and research | Older |
| `gpt-5.6-sol` | 2026-07-09 | $5/$30 | 1,050,000/128,000 | Previous generation, frontier capability | Older |
| `gpt-5.6-terra` | 2026-07-09 | $2/$12 | 1,050,000/128,000 | Previous generation, balance of capability and cost | Older |
| `gpt-5.6-luna` | 2026-07-09 | $0.20/$1.20 | 1,050,000/128,000 | Previous generation, high throughput | Older |

- **Choosing a model**: The model catalog suggests GPT-6.3 Astra if you aren't sure where to start. The model selection guide recommends starting most API workflows with GPT-6.2 Sol at `medium` reasoning effort and using GPT-6 Luna for small, repeatable tasks.
- **Turning reasoning off**: GPT-6.1 Terra, GPT-6 Sol, GPT-6 Luna, and the three GPT-5.6 models accept a reasoning effort of `none`. Reasoning can't be turned off in the others.
- **Sampling parameters**: With reasoning on, requests to GPT-6 models can't include `temperature`, `top_p`, or `top_logprobs`.
- **Tool calling**: GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Sol, GPT-6.1 Terra, and GPT-6 Astra can call tools only through the Responses API. In Chat Completions, GPT-6 Sol and GPT-6 Luna can call functions only with reasoning off. Prefer the Responses API for new workflows.
- **Long input**: The input limit is 922,000 tokens. Above 272,000 tokens, the whole request is billed at 2 times the input price and 1.5 times the output price.
- **Audio and video**: Through the Responses API, GPT-6.3 Astra can accept audio directly and inspect video clips with `video_read`.
- **Multi-agent (beta)**: Available with GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Sol, and the three GPT-5.6 models.
- **Added with GPT-5.6**: Programmatic Tool Calling, explicit prompt caching controls, persisted reasoning, and multi-agent orchestration in beta, all available in the Responses API.
- **Alias**: `gpt-5.6` points to `gpt-5.6-sol`. An alias doesn't show which version you are using, so record the model snapshot from the response in production.
- **Promotional price**: The $4/$20 promotional price for `gpt-5.6-sol` has ended.
- **Retirements**: `o3` and `o3-pro` were shut down on 2026-12-11 and replaced by `gpt-6.2-sol`. For `o3-pro`, set `reasoning.mode: pro` in the Responses API. GPT-4o, GPT-4o mini, GPT-4.1, and GPT-4.1 mini will be shut down on 2027-01-14, and OpenAI recommends moving to `gpt-6-luna`.

Official sources: [Models](https://developers.openai.com/api/docs/models) · [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [Model selection](https://developers.openai.com/api/docs/guides/model-selection) · [Pricing](https://developers.openai.com/api/docs/pricing) · [Deprecations](https://developers.openai.com/api/docs/deprecations) · [Changelog](https://developers.openai.com/api/docs/changelog) · [GPT-6 model guidance](https://developers.openai.com/api/docs/guides/latest-model) · [Multi-agent](https://developers.openai.com/api/docs/guides/responses-multi-agent)

## Anthropic

<!-- volatile-status: id=anthropic-sonnet-5 status=current -->
<!-- volatile-status: id=anthropic-fable-access status=resolved-conflict previous=conflict resolved_at=2026-07-10 -->
<!-- volatile-status: id=anthropic-sonnet-pricing status=current -->

| Model ID | Released | Price | Context/max output | Best for | Status |
| --- | --- | --- | --- | --- | --- |
| `claude-fable-5-2` | 2026-11-09 | $8/$40 | 1M/128K | Demanding reasoning and long-running agents | Current |
| `claude-opus-5-6` | 2026-12-21 | $4/$20 | 1M/128K | Agentic coding and knowledge work; the starting point for most tasks | Current |
| `claude-sonnet-5-6` | 2026-12-21 | $2/$10 | 1M/128K | Balance of speed and capability | Current |
| `claude-haiku-5-5` | 2026-10-07 | $0.10/$0.50 for prompts up to 100,000 tokens, $0.50/$2.50 above that | 1M/128K | Light tasks such as classification, extraction, and routing | Current |
| `claude-mythos-5-2` | 2026-11-09 | $8/$40 | 1M/128K | Verified organizations only | Current |
| `claude-fable-5-1`, `claude-mythos-5-1` | 2026-09-01 | $10/$50 | 1M/128K | Predecessors of Fable 5.2 and Mythos 5.2 | Older |
| `claude-fable-5`, `claude-mythos-5` | 2026-06-09 | $10/$50 | 1M/128K | Predecessors of Fable 5.1 and Mythos 5.1 | Older |
| `claude-opus-5-5` | 2026-09-22 | $4/$20 | 1M/128K | Predecessor of Opus 5.6 | Older |
| `claude-opus-5` | 2026-07-24 | $5/$25 | 1M/128K | Predecessor of Opus 5.5 | Older |
| `claude-sonnet-5-5` | 2026-09-28 | $2/$10 | 1M/128K | Predecessor of Sonnet 5.6 | Older |
| `claude-sonnet-5` | 2026-06-30 | $2/$10 | 1M/128K | Predecessor of Sonnet 5.5 | Older |
| `claude-opus-4-8` | 2026-05-28 | $5/$25 | 1M/128K | Earlier Opus | Older |
| `claude-opus-4-7` | 2026-04-16 | $5/$25 | 1M/128K | Earlier Opus | Older |
| `claude-opus-4-6` | 2026-02-05 | $5/$25 | 1M/128K | Earlier Opus | Older |
| `claude-sonnet-4-6` | 2026-02-17 | $3/$15 | 1M/128K | Earlier Sonnet | Older |
| `claude-haiku-4-5` | 2025-10-15 | $1/$5 | 200K/64K | Predecessor of Haiku 5.5 | Older |
| `claude-opus-4-5` | 2025-11-24 | $5/$25 | 200K/64K | Earlier Opus | Deprecated |

- **Choosing a model**: The official models page recommends starting with Opus 5.6 for most tasks. Move to Fable 5.2 for demanding reasoning and long-running agents, or when Opus 5.6 still falls short at a higher `effort`.
- **Turning thinking off**:
  - It is always on in every Fable and Mythos model, Opus 5.6, Opus 5.5, and Sonnet 5.6. Sending `disabled` returns a 400 error.
  - It can't be turned off in Sonnet 5.5 either, but at `high` effort or lower, `between_tools` skips the thinking before the answer. Every other model returns a 400 error for `between_tools`.
  - It is on by default in Haiku 5.5 and Opus 5 and can be turned off at `high` effort or lower. It is on by default in Sonnet 5 and can be turned off.
  - It is off by default in Opus 4.5 through 4.8, Sonnet 4.6, and Haiku 4.5.
- **Thinking budget**: Claude 4.7 and later models return a 400 error for `budget_tokens`. The 4.6 models still accept it, but it is deprecated. Opus 4.5 and Haiku 4.5 support only this method.
- **Default `effort`**: `medium` for Opus 5.6, Opus 5.5, Sonnet 5.6, and Haiku 5.5, and `high` for every other model that supports it.
- **Forced tool calls**: Not supported by Fable and Mythos 5.2 and 5.1 or by Opus and Sonnet 5.6 and 5.5.
- **Prefilling**: Not supported by Claude 4.6 and later models.
- **Sampling parameters**: Claude 4.7 and later models don't accept nondefault values of `temperature`, `top_p`, or `top_k`. With API version `2026-10-21`, sending any of the three returns a 400 error on every model.
- **Data retention**: To use any Fable or Mythos model or Opus 5.6, you must allow Anthropic to retain data for 30 days, unless your organization qualifies for zero data retention.
- **Cache hit price**: 2.5% of the base input price for Fable and Mythos 5.2 and 5.1, 5% for Opus and Sonnet 5.6 and 5.5, and 10% for the others.
- **Sonnet pricing**: The introductory price of $2/$10 for Sonnet 5 became the standard price on 2026-08-10, and the increase to $3/$15 planned for 2026-09-01 was canceled. Cache reads cost $0.20. Sonnet 5.5 has the same input, output, and cache write prices, and its cache read price dropped to $0.10 on 2026-10-07. Sonnet 5.6 matches Sonnet 5.5 on every price.
- **Access to Mythos**: Open only to organizations verified through an Anthropic program such as the Cyber Verification Program.
- **Fable 5 access history**: Claude Fable 5 and Mythos 5 were released on 2026-06-09. Access was suspended on 06-12 and restored on 07-01.
- **Retirements**: Opus 4.5 was deprecated on 2026-11-23 and will be retired on 2027-01-22. Sonnet 4.5 was deprecated on 2026-09-30 and retired on 2026-11-30. `claude-opus-4-1-20250805` was retired on 2026-08-05. Requests to retired models fail.

Official sources: [Models overview](https://platform.claude.com/docs/en/models/overview) · [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Release notes](https://platform.claude.com/docs/en/release-notes/overview) · [Thinking configuration](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/configuration) · [Data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) · [Fable 5](https://platform.claude.com/docs/en/models/fable-5/overview) · [Statement on Fable 5 and Mythos 5 access](https://www.anthropic.com/news/fable-mythos-access)

## Google

<!-- volatile-status: id=google-gemini-models status=current -->

| Model ID | Released | Price | Context/max output | Best for | Status |
| --- | --- | --- | --- | --- | --- |
| `gemini-4-carbon` | 2026-11-10 | $4/$20 | 1,048,576/65,536 | Google's most capable reasoning model | Current |
| `gemini-4-neon` | 2026-11-18 | $3/$15 | 1,048,576/65,536 | Complex software engineering, knowledge work, and science workflows, with fast task completion | Current |
| `gemini-helium` | 2026-12-18 | $1.50/$7.50 | 1,048,576/65,536 | High-volume workloads, parallel subagents, and complex everyday tasks | Current |
| `gemini-3.5-flash-lite` | 2026-07-21 | $0.30/$2.50 | 1,048,576/65,536 | General tasks at low latency and cost | Current |
| `gemini-live-1` | 2026-12-16 | Text $0.75/$4.50, audio $3/$12 | 131,072/65,536 | Real-time voice and multimodal conversation | Current |
| `gemini-4-live-translate` | 2026-12-02 | Audio $3.50/$21 | 16,384/32,768 | Real-time translation | Current |
| `gemini-4-live` | 2026-12-02 | Text $0.75/$4.50, audio $3/$12 | 131,072/65,536 | Real-time conversation; `gemini-live-1` is now recommended for production | Older |
| `gemini-4-hydrogen` | 2026-11-12 | $1.50/$7.50 | 1,048,576/65,536 | Predecessor of Helium | Older |
| `gemini-3.8-flash` | 2026-09-02 | $0.75/$3.75; $1.50/$7.50 from 2027-01-01 | 1,048,576/65,536 | Previous generation of Flash | Older |
| `gemini-3.6-flash` | 2026-07-21 | $0.75/$3.75; $1.50/$7.50 from 2027-01-01 | 1,048,576/65,536 | Earlier Flash | Older |
| `gemini-2.5-flash-lite` | 2025-07-22 | $0.10/$0.40 | 1,048,576/65,536 | Only projects that have used Gemini 2.5 | Older |
| `gemini-3.1-pro-preview` | 2026-02-19 | $2/$12 for prompts up to 200,000 tokens, $4/$18 above that | 1,048,576/65,536 | Only evaluations that can tolerate changes | Preview |

The following models are deprecated, and requests are routed automatically to the replacement:

| Model ID | Released | Deprecated or rerouted | Replacement |
| --- | --- | --- | --- |
| `gemini-4-argon` | 2026-10-13 | Deprecation announced 2026-12-01; rerouted since 12-15 | `gemini-4-carbon` |
| `gemini-3.7-flash` | 2026-08-13 | Deprecated 2026-10-08 | `gemini-3.8-flash` |
| `gemini-3.5-flash` | 2026-05-19 | Deprecated 2026-10-08 | `gemini-3.6-flash` |
| `gemini-2.5-pro` | 2025-06-17 | Rerouted since 2026-12-01 | `gemini-3.8-flash` |
| `gemini-2.5-flash` | 2025-06-17 | Rerouted since 2026-12-01 | `gemini-3.5-flash-lite` |

- **Using deprecated models**: They can no longer be selected in AI Studio. The API endpoints for `gemini-3.7-flash` and `gemini-3.5-flash` are not shutting down. Requests to `gemini-4-argon`, `gemini-2.5-pro`, and `gemini-2.5-flash` are billed at the replacement's rates. For `gemini-4-argon`, only requests from existing projects are rerouted, and new projects can't call it.
- **Free tier**: Not available for Carbon, Neon, or 3.1 Pro Preview. Available for Helium and Hydrogen.
- **Price changes**: The $2/$10 introductory price for Carbon ended on 2026-11-30. The half-price offer for 3.8 Flash and 3.6 Flash runs through 2026-12-31. From 2027-01-12, cache writes on Gemini 4 models cost 1.25 times the input price, and you can turn them off per request.
- **Context**: In Carbon, Neon, Helium, and Hydrogen, input, thinking, and output share the 1,048,576 tokens. The maximum output is 65,536 by default and can reach 1,048,576 with long decode.
- **Turning thinking off**: Thinking is off by default in 2.5 Flash-Lite and can't be turned off completely in the other text models. Helium, 3.6 Flash, and 3.5 Flash-Lite accept `minimal`, which is close to off. The lowest level for Carbon, Neon, Hydrogen, 3.8 Flash, and 3.1 Pro Preview is `low`.
- **Default thinking level**: `medium` for Carbon, 3.8 Flash, and 3.6 Flash; `high` for Neon, Helium, Hydrogen, and 3.1 Pro Preview; and `minimal` for 3.5 Flash-Lite.
- **Sampling parameters**: Gemini 3.5 Flash, 3.5 Flash-Lite, and models released since then ignore in-range values of `temperature` and `top_p` and return a 400 error for out-of-range values. Sending `top_k` through the Interactions API also returns a 400 error.
- **Migration**: Helium replaces Hydrogen at the same price, and its model ID has no `4`. Google provides a [guide](https://aistudio.google.com/docs/whats-new-gemini-helium) for migrating from Hydrogen and 3.8 Flash.
- **Pinning versions**: Use a specific stable model ID in production. Every model in the first table is stable except `gemini-3.1-pro-preview`. Google gives at least two weeks' notice before deprecating a preview model, and a `latest` alias moves to new versions as they are released.

Official sources: [Models](https://aistudio.google.com/docs/models) · [Pricing](https://aistudio.google.com/docs/pricing) · [Thinking](https://aistudio.google.com/docs/thinking) · [Caching](https://aistudio.google.com/docs/caching) · [Deprecations](https://aistudio.google.com/docs/deprecations) · [Release notes](https://aistudio.google.com/docs/changelog)

## Kimi

<!-- volatile-status: id=kimi-api-context status=current -->

| Model ID | Released | Price | Context | Best for | Status |
| --- | --- | --- | --- | --- | --- |
| `kimi-k3.1-pro` | 2026-10-24 | ¥13/¥68 | 1,048,576 | Flagship for coding, 3D creation, and financial research | Current |
| `kimi-k3.1-pro-highspeed` | 2026-10-24 | ¥26/¥136 | 1,048,576 | High-speed version of K3.1 Pro, about 2–3 times the output speed | Current |
| `kimi-k3` | 2026-07-16 | ¥20/¥100 | 1,048,576 | Previous flagship | Older |
| `kimi-k2.7-code` | 2026-06 | ¥6.50/¥27 | 262,144 | Coding | Deprecated |
| `kimi-k2.7-code-highspeed` | 2026-06 | ¥13/¥54 | 262,144 | High-speed version of K2.7 Code | Deprecated |
| `kimi-k2.6` | 2026-04-20 | ¥6.50/¥27 | 262,144 | General use | Deprecated |

- **Retirements**: The K2 series closed to new users on 2026-10-31, and Kimi plans to retire all of it at the end of December 2026.
- **Thinking**: Always on in K3 and K3.1 Pro. Adjust it with `reasoning_effort`, which defaults to `max`.
- **Maximum output**: In K3 and K3.1 Pro, `max_completion_tokens` defaults to 131,072 and can be set as high as 1,048,576.
- **Not yet available**: `kimi-k3.2-flash` was released on 2026-12-22, but API access isn't open yet.

Official sources: [Models](https://platform.kimi.com/docs/models) · [Pricing and specifications](https://platform.kimi.com/docs/pricing/chat) · [Changelog](https://platform.kimi.com/docs/changelog/index)

## Other Rapidly Changing Facts

- **MCP**: The current [MCP specification](https://modelcontextprotocol.io/specification) defines prompts, resources, tools, and servers.
- **Evaluation and cost**: Benchmark results, prices, context windows, and model recommendations are accurate only as of the verification date. Base production choices on your own evaluations and your cost and latency requirements.

## Maintenance Rules

This section is for people revising the book. Comments in the source file of each section record the status of its facts:

- `current`: In effect as of the verification date, with consistent information across official sources.
- `future`: Officially announced but not yet in effect. Record `effective_at` and do not describe the change as already in effect.
- `conflict`: Official primary sources currently disagree. Record `next_review_at` and do not favor either account in the main text.
- `resolved-conflict`: A new announcement has resolved a previous conflict. Retain `previous=conflict` and `resolved_at` to prevent outdated conclusions from resurfacing. `resolved_at` records the date the status change was verified for this appendix. The text records the actual date of the vendor event.

When verifying facts:

1. Use only official vendor documentation, official changelogs, or formal announcements.
2. `verified_at + ttl_days` must equal `expires_at`, and `ttl_days` is fixed at 30.
3. Do not change a `future` item to `current` before its effective date. When changing `conflict` to `resolved-conflict`, retain the evidence and date of resolution.

When citing these facts in the text:

- Use only official names, don't speculate about unreleased models, and don't describe beta features as generally available.
- When you write “most capable” or “flagship,” distinguish the Fable series (now Fable 5.2) from the Opus series (now Opus 5.6). Don't describe older models as the most capable or recommended.
- Cover thinking, refusals, and availability separately for Fable and Sonnet, and drop any conclusion drawn while access to Fable 5 was suspended.
- Don't treat a `latest` alias or a preview model as a fixed production snapshot. Record the exact model ID and rerun evaluations before upgrading.
- If a cost example keeps an old unit price, say in the same place that it only illustrates relative costs. Don't describe $2/$10 for Sonnet 5 as an introductory price with an end date, or $3/$15 as its current or future price.
- Cite a source for figures such as token savings or label them as illustrative. Don't present sample data or results from a single day as gains that apply everywhere.
- Update Section 2.4 whenever a Kimi model changes or is retired.
