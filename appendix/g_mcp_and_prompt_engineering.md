# 附录 G：MCP 与提示词工程的融合

## G.1 MCP 对提示词工程的影响

MCP（Model Context Protocol，模型上下文协议）于 2024 年底发布，改变了我们设计和使用提示词的方式。MCP 官方定义它是连接 AI 应用与外部系统的开放标准，让应用可以接入数据源、工具和工作流（包括专门的提示模板）。

### 传统提示词工程 vs MCP 时代的上下文工程

早期应用通常把数据库说明、工具用法和业务资料写死在提示词里，每次请求前再拼接成一段文本。资料一变，就要修改代码或提示词；每接入一个新系统，都要重新写一套接口。

MCP 把这些内容交给服务器维护，应用通过统一的接口发现并取用。应用可以在运行时读取最新数据，模型可以请求调用工具，是否提供资料、是否执行操作，由宿主应用按权限和用户策略决定。提示词因此不必包办一切，设计重点转为给模型提供哪些上下文、何时提供。

## G.2 MCP 的三大核心原语与提示词工程

MCP 服务器提供多类能力。本附录聚焦与提示词工程关系最直接的三个能力：Resources、Tools 和 Prompts。三者由谁控制并不相同：

| 能力 | 提供什么 | 由谁决定使用 | 对提示词的影响 |
|------|----------|--------------|----------------|
| Resources | 只读的上下文数据 | 应用 | 不必在提示词中抄录资料 |
| Tools | 可执行的操作 | 模型请求，宿主授权 | 工具说明与提示词分离 |
| Prompts | 可复用的提示模板 | 用户 | 模板集中维护、跨应用共享 |

### 1. Resources（资源）- 数据的声明式描述

Resources 是应用驱动的上下文来源，服务器暴露资源，客户端应用决定如何检索、筛选并提供给模型。

**对提示词工程的影响**：以往要在系统提示词里写明有哪些数据库、结构如何、各表有哪些字段，占用大量 Token，数据结构一变就得修改。使用 MCP 后，服务器返回资源清单：

```json
{
  "resources": [
    {
      "uri": "file:///customer_db",
      "name": "Customer Database",
      "description": "企业客户关系管理数据库"
    },
    {
      "uri": "file:///product_catalog",
      "name": "Product Catalog",
      "description": "实时产品目录和库存信息"
    }
  ]
}
```

应用按权限读取与当前任务有关的资源，只把相关片段放进上下文。提示词只需说明这些片段的来源和用法：

```text
以下是应用从 Product Catalog (file:///product_catalog) 读取的片段。
请依据这些内容回答；片段中没有的信息，请说明"资料未提及"。

[资源片段]
```

资源描述在服务器端更新，不必改动每个应用的提示词。能节省多少 Token，取决于资源规模和筛选是否准确。

### 2. Tools（工具）- 可执行操作的标准化

Tools 是模型可请求调用的、带 JSON Schema 输入约束的操作接口；宿主应用仍应负责权限、审批和审计。

**对提示词工程的影响**：手写 ReAct 提示词时，工具要用文字逐条说明，还需附上调用格式和示例：

```text
你可以使用以下工具：
1. send_email(recipient, subject, body)
2. query_database(sql)
3. update_record(table, id, data)

[冗长的使用说明和示例]
```

使用 MCP 后，工具的名称、用途和参数由服务器以结构化形式给出：

```json
{
  "tools": [
    {
      "name": "send_email",
      "description": "发送电子邮件",
      "inputSchema": {
        "type": "object",
        "properties": {
          "recipient": {"type": "string", "description": "收件人邮箱"},
          "subject": {"type": "string"},
          "body": {"type": "string"}
        },
        "required": ["recipient", "subject", "body"]
      }
    }
  ]
}
```

参数格式已由 `inputSchema` 定义，提示词只需补充定义里没有的业务规则：

```text
用户明确要求发送邮件时，才使用 send_email 工具。
发送前先展示收件人、主题和正文，等用户确认。
```

工具名称和描述仍会进入模型上下文，直接影响模型选哪个工具、怎样填写参数，应像提示词一样认真编写和测试。

### 3. Prompts（提示模板）- 可复用的提示词模板库

Prompts 是服务器暴露的可复用、可参数化提示模板，通常由用户显式选择或通过应用界面触发。

**对提示词工程的影响**：如果代码审查、文档生成、内容分类等应用各自维护提示词，内容难免重复，版本难以管理，好的写法也不易共享。MCP 服务器可以集中提供这些模板：

```json
{
  "prompts": [
    {
      "name": "code_review",
      "description": "代码审查提示模板",
      "arguments": [
        {"name": "language", "description": "编程语言", "required": true},
        {"name": "focus", "description": "审查重点"}
      ]
    },
    {
      "name": "document_summarization",
      "description": "文档总结提示模板",
      "arguments": [{"name": "style", "description": "摘要风格"}]
    }
  ]
}
```

应用用 `prompts/get` 方法传入模板名和参数，取回填好的消息。请求的主要内容如下：

```json
{
  "method": "prompts/get",
  "params": {
    "name": "code_review",
    "arguments": {"language": "python", "focus": "security"}
  }
}
```

模板更新后，各应用取到的都是新版本。协议本身没有规定模板的版本管理，需要在服务器的代码仓库中实现。

## G.3 MCP 改变的提示词设计原则

### 原则 1：从“包含所有信息”到“按需获取”

传统系统提示词往往同时装着角色定义、背景信息、全部规则、工具说明和示例，篇幅很长，每次请求却只用到其中一小部分。

接入 MCP 后，系统提示词保留角色定义和始终适用的规则，其余内容按需取用：应用检索并筛选资源；模型请求调用工具，由宿主或用户授权执行；需要特定任务的指导时，再载入对应的提示模板。

### 原则 2：从“静态管理”到“动态协商”

传统提示词写好后基本不变，新增一项能力就要改写并重新发布。在 MCP 中，资源列表和工具定义由服务器维护，应用在运行时查询，便能发现新的能力，并根据任务决定注入哪些内容。

动态也带来新的风险：服务器更改工具描述，模型的行为就可能随之变化。应记录每次使用的工具定义，描述有变化时重新评估。

### 原则 3：从“模型中心”到“上下文中心”

提示词工程的关注点大致经历了三个阶段，后一阶段并没有取代前一阶段：

| 阶段 | 要解决的问题 | 工作重点 |
|------|--------------|----------|
| 模型中心（2020-2022） | 怎样写好一段指令 | 优化文本本身 |
| 思维链（2022-2023） | 怎样通过结构化推理改进输出 | 提示词结构 |
| 上下文中心（2024 年起） | 怎样提供合适的上下文，让模型自行找到答案 | 上下文的来源和动态组装 |

## G.4 MCP 时代的最佳实践

### 实践 1：最小化系统提示词

以数据分析助手为例，改造前的系统提示词把数据库结构、查询类型和格式规范都写在一起：

```text
你是一个专业的数据分析师...
你可以访问以下数据库...
数据库模式包括...
支持的查询类型有...
请遵循这些格式规范...
[等等冗长内容]
```

改造后只留下角色和使用规则，数据库结构由资源提供，查询参数由工具定义说明：

```text
你是一个数据分析助手。

- 查询数据前，先阅读应用提供的数据库结构。
- 使用 query_database 执行查询，使用 generate_report 生成报告。
- 结论须注明所用的数据表和时间范围；数据不足时直接说明。
```

### 实践 2：利用 Prompts 模板库

企业可以用一个 MCP 服务器管理共用模板，并按业务领域分类：

| 领域 | 模板 |
|------|------|
| 业务分析 | `competitor_analysis`、`market_sizing`、`trend_analysis` |
| 技术 | `code_review`、`architecture_review`、`testing_strategy` |
| 内容 | `blog_post_outline`、`social_media`、`product_documentation` |

应用按名称取用模板，不再保存副本。以下代码使用 [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) 的客户端，`run_model` 代表应用自己的模型调用函数：

```python
async def analyze_competitor(client, run_model, company_name: str):
    prompt = await client.get_prompt(
        "competitor_analysis", {"company": company_name}
    )
    return await run_model(prompt.messages)
```

### 实践 3：条件化的上下文注入

应用可以根据用户的问题读取相关资源，并只开放任务所需的工具。以下示例用关键词判断相关性，实际系统可以改用检索或分类模型：

```python
RESOURCE_KEYWORDS = {
    "db://customers": ("客户", "订单"),
    "resource://products": ("产品",),
}
BASIC_TOOLS = {"query_database"}
REPORT_TOOLS = BASIC_TOOLS | {"generate_report"}


async def build_context(client, base_system_prompt: str, user_query: str) -> dict:
    parts = []
    for uri, keywords in RESOURCE_KEYWORDS.items():
        if any(word in user_query for word in keywords):
            result = await client.read_resource(uri)
            text = "\n".join(
                item.text for item in result.contents if hasattr(item, "text")
            )
            parts.append(f'<resource uri="{uri}">\n{text}\n</resource>')

    allowed = REPORT_TOOLS if "报告" in user_query else BASIC_TOOLS
    listed = await client.list_tools()
    return {
        "system": base_system_prompt,
        "tools": [tool for tool in listed.tools if tool.name in allowed],
        "user": "\n\n".join([*parts, user_query]),
    }
```

协议只负责列出工具，没有“按类别查找”的接口，筛选由应用完成。选出的工具应放进模型请求的工具字段，不要拼成提示词文本。`list_tools()` 每次返回一页，工具较多时需按 `next_cursor` 继续读取。

### 实践 4：MCP 驱动的 Agent 设计

一次任务通常分为四步：

1. **准备**：载入用户选择的提示模板，列出可用的资源和工具，读取与任务有关的资料。
2. **规划**：模型根据已有资料制定计划，确定要调用的工具及顺序。
3. **执行**：宿主检查权限后调用工具，把结果返回模型；模型根据结果调整计划，需要时再读取资源。
4. **回应**：按要求的格式输出结果，并注明依据。

## G.5 MCP 与成本优化

### Token 消耗的改善

MCP 不会自动减少 Token。工具定义交给模型后照样占用上下文，与手写在提示词里没有区别；同时接入多个服务器，用量反而会上升。Anthropic 的文档提到，接入 GitHub、Slack、Sentry、Grafana 和 Splunk 这样的组合，[仅工具定义就可能占用约 55,000 Token](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)。

节省来自只加载需要的内容：

| 组成部分 | 如何减少用量 |
|----------|--------------|
| 系统提示词 | 移除可以按需读取的背景资料 |
| 工具定义 | 只开放当前任务需要的工具；工具很多时，使用工具搜索按需加载 |
| 资源内容 | 检索相关片段，不要传入整份资源 |
| 工具结果 | 在服务器端过滤和分页，返回前去掉无关字段 |

改造前后应使用同一批任务，比较模型接口返回的实际用量。

### Prompt Caching 与 MCP 的协同

提示词缓存按前缀匹配，稳定的内容应放在前面，变化的内容放在后面。与 MCP 配合时注意以下几点：

- **固定工具定义**：Claude 请求的缓存前缀依次为工具、系统提示词和消息，修改顶层的 `tools` 定义后，需要重新建立整个前缀的缓存。MCP 规范也建议服务器[以固定顺序返回工具列表](https://modelcontextprotocol.io/specification/latest/server/tools)，以提高缓存命中率。按任务切换工具集之前，应比较省下的 Token 与失去的缓存。
- **缓存系统提示词**：连同前面的工具定义，前缀必须达到目标模型的最小可缓存长度，否则标了 `cache_control` 也不会缓存，而且不会报错。Anthropic 各型号的要求从 512 到 4,096 tokens 不等，例如 Opus 5.5 为 512，Haiku 4.5 为 4,096，见 [官方提示词缓存文档](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)。
- **动态内容放在缓存断点之后**：读取的资源和工具结果每次不同，应放在消息部分。

命中率取决于前缀是否稳定和服务商的缓存策略，应以接口返回的缓存统计为准。

## G.6 企业级 MCP 部署示例

企业部署 MCP 时，应为每个数据源和工具登记认证方式、访问范围和调用限制。这些管理信息不属于 MCP 的资源或工具定义，通常写在网关或服务器的配置中，由程序强制执行：

| 类型 | 名称 | 用途 | 认证 | 限制 |
|------|------|------|------|------|
| 资源 | `db://salesforce` | 读取销售数据 | OAuth 2.0 | 按用户权限过滤记录 |
| 资源 | `db://jira` | 读取项目信息 | OAuth 2.0 | 只读 |
| 资源 | `file:///company_docs` | 读取公司知识库 | 企业单点登录 | 按部门开放 |
| 工具 | `create_ticket` | 在 Jira 中创建工作单 | OAuth 2.0 | 每小时 100 次 |
| 工具 | `update_sales_record` | 更新 Salesforce 销售记录 | OAuth 2.0 | 每小时 1,000 次，执行前需用户确认 |

资源只用于读取，写入 Salesforce 或 Jira 必须通过工具，以便单独授权和审计。内部知识库同样需要认证，不能因为部署在内网就对所有人开放。

共用的提示模板也应登记负责人和版本，例如销售团队维护 `sales_analysis`，工程团队维护 `technical_design_review`。修改模板前先运行评测，发布后保留旧版本，以便回退。

## G.7 MCP 时代的安全性考量

### 权限管理不能只靠提示词

在提示词里写“你只能查询本部门数据”约束不了程序，注入攻击可以诱导模型越过这条规则。权限应由服务器、宿主应用和用户审批共同落实：

- 服务器按调用者的身份过滤资源，拒绝越权请求。
- 写入、发送和删除等操作需要额外授权，由用户确认后执行。
- 敏感操作留下审计日志，记录调用者、参数和结果。

采用 MCP 不等于自动获得这些保护，它们需要在部署时逐项实现。工具结果和资源内容也可能夹带恶意指令，应作为不可信数据处理，防御方法见 [第十一章](../11_safety_reliability/README.md)。

## G.8 小结：传统方式与 MCP 方式的对比

| 维度 | 传统方式 | MCP 方式 |
|------|----------|----------|
| 上下文来源 | 手动拼接文本 | 通过协议发现和读取 |
| 信息更新 | 改写提示词 | 在服务器端更新 |
| 工具调用 | 用文字说明用法 | 由 JSON Schema 定义参数 |
| 权限管理 | 写在提示词中，无法强制执行 | 由服务器、宿主和用户审批执行 |
| 可扩展性 | 每新增一项能力都要修改提示词 | 运行时发现新的资源和工具 |
| Token 消耗 | 随拼接的内容增长 | 取决于实际加载的工具和资源 |
| 版本管理 | 分散在各个应用中 | 可以在服务器端集中管理 |

采用 MCP 之后，工作重点从打磨单一提示词，转为设计模型所处的整个上下文环境。

## G.9 学习资源

- [官方 MCP 文档](https://modelcontextprotocol.io/docs)
- [MCP 服务器概念：Tools / Resources / Prompts](https://modelcontextprotocol.io/docs/learn/server-concepts)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- 社区驱动的 MCP 服务器集合

## 思考题

1. 在你的当前项目中，如果采用 MCP 方式，提示词能减少多少 token？
2. 你如何设计一个企业级 MCP 服务器来统一管理提示词模板？
3. MCP 与 Prompt Caching 结合时，如何设计缓存边界以最大化成本节省？
