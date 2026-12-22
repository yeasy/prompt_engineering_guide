# Appendix G: Integrating MCP with Prompt Engineering

## G.1 How MCP Affects Prompt Engineering

The Model Context Protocol (MCP), released in late 2024, has changed how we design and use prompts. The official MCP documentation defines it as an open standard for connecting AI applications to external systems. It gives applications access to data sources, tools, and workflows, including specialized prompt templates.

### Traditional Prompt Engineering vs. Context Engineering in the MCP Era

Early applications usually hard-coded database descriptions, tool instructions, and business information in the prompt and assembled them into one block of text for each request. Whenever that information changed, someone had to edit the code or the prompt. Every new system required another custom integration.

With MCP, servers maintain this content, and applications discover and use it through a common interface. An application can read current data at runtime, and the model can request tool calls. The host application decides whether to provide data or perform an operation, based on permissions and user policies. The prompt no longer has to do everything, so design work shifts to which context to give the model and when.

## G.2 MCP’s Three Core Primitives and Prompt Engineering

MCP servers offer several capabilities. This appendix focuses on the three most directly relevant to prompt engineering: Resources, Tools, and Prompts. A different party controls each one:

| Capability | What it provides | Who decides to use it | Effect on prompts |
|------|----------|--------------|----------------|
| Resources | Read-only context data | The application | No need to copy reference material into the prompt |
| Tools | Operations that can be executed | The model requests, the host authorizes | Tool descriptions are separate from the prompt |
| Prompts | Reusable prompt templates | The user | Templates are maintained centrally and shared across applications |

### 1. Resources - Declarative Data Descriptions

Resources are application-driven sources of context. The server exposes resources, and the client application decides how to retrieve, filter, and present them to the model.

**Implications for prompt engineering**: A traditional system prompt had to describe which databases exist, how they are structured, and which fields each table contains. That used many tokens and needed editing whenever the schema changed. With MCP, the server returns a list of resources:

```json
{
  "resources": [
    {
      "uri": "file:///customer_db",
      "name": "Customer Database",
      "description": "Enterprise customer relationship management database"
    },
    {
      "uri": "file:///product_catalog",
      "name": "Product Catalog",
      "description": "Real-time product catalog and inventory information"
    }
  ]
}
```

The application reads the resources relevant to the current task, as permissions allow, and places only the pertinent excerpts in the context. The prompt only has to state where the excerpts came from and how to use them:

```text
The application read the following excerpts from Product Catalog (file:///product_catalog).
Base your answer on them. If the excerpts don't contain the information, say "The material does not mention this."

[Resource excerpts]
```

Resource descriptions are updated on the server, with no need to edit each application's prompt. How many tokens you save depends on the size of the resources and how accurately you filter them.

### 2. Tools - Standardized Operations

Tools are interfaces for operations the model can request. JSON Schema defines the input constraints. The host application should still handle permissions, approvals, and auditing.

**Implications for prompt engineering**: A hand-written ReAct prompt describes each tool in prose, along with the call format and examples:

```text
You can use the following tools:
1. send_email(recipient, subject, body)
2. query_database(sql)
3. update_record(table, id, data)

[Lengthy instructions and examples]
```

With MCP, the server supplies each tool's name, purpose, and parameters in a structured form:

```json
{
  "tools": [
    {
      "name": "send_email",
      "description": "Send an email",
      "inputSchema": {
        "type": "object",
        "properties": {
          "recipient": {"type": "string", "description": "Recipient's email address"},
          "subject": {"type": "string"},
          "body": {"type": "string"}
        },
        "required": ["recipient", "subject", "body"]
      }
    }
  ]
}
```

`inputSchema` already defines the parameter format, so the prompt only needs to add business rules that the definition doesn't cover:

```text
Use the send_email tool only when the user explicitly asks to send an email.
Show the recipient, subject, and body first, and wait for the user to confirm.
```

Tool names and descriptions still enter the model's context. They directly affect which tool the model chooses and how it fills in the parameters, so write and test them as carefully as you would a prompt.

### 3. Prompts - A Library of Reusable Prompt Templates

Prompts are reusable, parameterized prompt templates that the server exposes. Users typically select them explicitly or trigger them through the application interface.

**Implications for prompt engineering**: If code review, documentation, and content classification applications each maintain their own prompts, the content overlaps, versions are hard to manage, and good practices are hard to share. An MCP server can provide the templates centrally:

```json
{
  "prompts": [
    {
      "name": "code_review",
      "description": "Code review prompt template",
      "arguments": [
        {"name": "language", "description": "Programming language", "required": true},
        {"name": "focus", "description": "Review focus"}
      ]
    },
    {
      "name": "document_summarization",
      "description": "Document summarization prompt template",
      "arguments": [{"name": "style", "description": "Summary style"}]
    }
  ]
}
```

The application passes a template name and arguments to the `prompts/get` method and receives the completed messages. The main part of the request looks like this:

```json
{
  "method": "prompts/get",
  "params": {
    "name": "code_review",
    "arguments": {"language": "python", "focus": "security"}
  }
}
```

After a template is updated, every application gets the new version. The protocol doesn't define version control for templates, so handle that in the server's code repository.

## G.3 How MCP Changes Prompt Design Principles

### Principle 1: From Including Everything to Retrieving Information on Demand

A traditional system prompt often holds the role definition, background information, every rule, tool instructions, and examples. It is long, yet each request uses only a small part of it.

With MCP, the system prompt keeps the role definition and the rules that always apply. Everything else is retrieved as needed: the application retrieves and filters resources, the model requests tool calls that the host or user authorizes, and a prompt template is loaded when a particular task needs guidance.

### Principle 2: From Static Management to Dynamic Negotiation

A traditional prompt rarely changes once written, and adding a capability means rewriting and releasing it again. With MCP, the server maintains the resource list and tool definitions. The application queries them at runtime, discovers new capabilities, and decides what to inject for each task.

This flexibility adds a risk: when a server changes a tool description, the model's behavior may change with it. Record the tool definitions used each time, and re-evaluate when a description changes.

### Principle 3: From Model-Centered to Context-Centered Design

The focus of prompt engineering has moved through roughly three stages. Later stages build on earlier ones without replacing them:

| Stage | Question to answer | Focus |
|------|--------------|----------|
| Model-centered (2020–2022) | How do I write a good instruction? | Optimizing the text itself |
| Chain of thought (2022–2023) | How can structured reasoning improve the output? | Prompt structure |
| Context-centered (2024 onward) | What context lets the model find the answer on its own? | Context sources and dynamic assembly |

## G.4 Best Practices in the MCP Era

### Practice 1: Keep System Prompts Short

Take a data analysis assistant as an example. The original system prompt combines the database schemas, query types, and formatting rules:

```text
You are a professional data analyst...
You have access to the following databases...
The database schemas include...
Supported query types include...
Follow these formatting rules...
[More lengthy instructions]
```

The revised prompt keeps only the role and the rules of use. Resources supply the schemas, and tool definitions describe the query parameters:

```text
You are a data analysis assistant.

- Before querying data, read the database schema supplied by the application.
- Use query_database to run queries and generate_report to create reports.
- State the tables and time range behind each conclusion. If the data is insufficient, say so.
```

### Practice 2: Use the Prompts Template Library

A company can manage shared templates on one MCP server and organize them by business area:

| Area | Templates |
|------|------|
| Business analysis | `competitor_analysis`, `market_sizing`, `trend_analysis` |
| Technical | `code_review`, `architecture_review`, `testing_strategy` |
| Content | `blog_post_outline`, `social_media`, `product_documentation` |

Applications fetch templates by name and no longer keep copies. The following code uses the client from the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk). `run_model` stands for the application's own function for calling a model:

```python
async def analyze_competitor(client, run_model, company_name: str):
    prompt = await client.get_prompt(
        "competitor_analysis", {"company": company_name}
    )
    return await run_model(prompt.messages)
```

### Practice 3: Inject Context Conditionally

An application can read the resources relevant to the user's question and expose only the tools the task needs. This example uses keywords to judge relevance. A production system could use retrieval or a classification model:

```python
RESOURCE_KEYWORDS = {
    "db://customers": ("customer", "order"),
    "resource://products": ("product",),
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

    allowed = REPORT_TOOLS if "report" in user_query else BASIC_TOOLS
    listed = await client.list_tools()
    return {
        "system": base_system_prompt,
        "tools": [tool for tool in listed.tools if tool.name in allowed],
        "user": "\n\n".join([*parts, user_query]),
    }
```

The protocol only lists tools. It has no way to look them up by category, so the application does the filtering. Put the selected tools in the tools field of the model request instead of pasting them into the prompt text. `list_tools()` returns one page at a time. If there are many tools, use `next_cursor` to read the rest.

### Practice 4: Design Agents Around MCP

A task usually has four steps:

1. **Prepare**: Load the prompt template the user selected, list the available resources and tools, and read material relevant to the task.
2. **Plan**: The model develops a plan from that material and determines which tools to call and in what order.
3. **Execute**: The host checks permissions, calls the tools, and returns the results. The model adjusts the plan accordingly and reads more resources if needed.
4. **Respond**: Output the result in the required format and state the evidence behind it.

## G.5 MCP and Cost Optimization

### Reducing Token Usage

MCP doesn't reduce token usage by itself. Once tool definitions reach the model, they occupy context just as they would if written into the prompt by hand, and connecting several servers increases usage. According to Anthropic's documentation, a combination such as GitHub, Slack, Sentry, Grafana, and Splunk [can use about 55,000 tokens for tool definitions alone](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool).

Savings come from loading only what is needed:

| Component | How to reduce usage |
|----------|--------------|
| System prompt | Remove background material that can be read on demand |
| Tool definitions | Expose only the tools the current task needs. With many tools, use tool search to load them on demand |
| Resource content | Retrieve relevant excerpts instead of passing in whole resources |
| Tool results | Filter and paginate on the server, and drop irrelevant fields before returning results |

Compare the actual usage reported by the model API before and after the change, using the same set of tasks.

### Combining Prompt Caching with MCP

Prompt caching matches prefixes, so stable content belongs at the front and changing content at the back. When you use it with MCP:

- **Keep tool definitions fixed**: The cache prefix of a Claude request consists of tools, then the system prompt, then messages. Changing the top-level `tools` definitions means rebuilding the cache for the entire prefix. The MCP specification also recommends that servers [return tools in a fixed order](https://modelcontextprotocol.io/specification/latest/server/tools) to improve cache hit rates. Before switching tool sets between tasks, weigh the tokens saved against the cache you lose.
- **Cache the system prompt**: Together with the tool definitions before it, the prefix must reach the target model's minimum cacheable length. Otherwise, marking it with `cache_control` has no effect and raises no error. Anthropic's minimums range from 512 to 4,096 tokens depending on the model, such as 512 for Opus 5.5 and 4,096 for Haiku 4.5. See the [official prompt caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
- **Place dynamic content after the cache breakpoint**: Resource content and tool results differ from request to request, so put them in the messages.

The hit rate depends on how stable the prefix is and on the provider's caching policy. Rely on the cache statistics the API returns.

## G.6 Enterprise MCP Deployment Example

When deploying MCP in an enterprise, record the authentication method, access scope, and usage limits for every data source and tool. This management information isn't part of an MCP resource or tool definition. It usually belongs in the gateway or server configuration, where code enforces it:

| Type | Name | Purpose | Authentication | Restrictions |
|------|------|------|------|------|
| Resource | `db://salesforce` | Read sales data | OAuth 2.0 | Records filtered by user permissions |
| Resource | `db://jira` | Read project information | OAuth 2.0 | Read-only |
| Resource | `file:///company_docs` | Read the company knowledge base | Enterprise single sign-on | Access granted by department |
| Tool | `create_ticket` | Create a ticket in Jira | OAuth 2.0 | 100 calls per hour |
| Tool | `update_sales_record` | Update a Salesforce sales record | OAuth 2.0 | 1,000 calls per hour, with user confirmation before each update |

Resources are for reading only. Writes to Salesforce or Jira must go through tools so they can be authorized and audited separately. An internal knowledge base also needs authentication. Being on the internal network is no reason to open it to everyone.

Record an owner and version for shared prompt templates too. For example, the sales team maintains `sales_analysis`, and the engineering team maintains `technical_design_review`. Run evaluations before changing a template, and keep the previous version after release so you can roll back.

## G.7 Security Considerations in the MCP Era

### Prompts Alone Cannot Enforce Permissions

Writing “You may query only your own department's data” in a prompt doesn't constrain the program, and an injection attack can lead the model around the rule. The server, host application, and user approval process must enforce permissions together:

- The server filters resources by the caller's identity and rejects unauthorized requests.
- Operations such as writing, sending, and deleting require additional authorization and run only after the user confirms.
- Sensitive operations leave an audit log that records the caller, arguments, and result.

Adopting MCP doesn't provide these protections automatically. You must implement each one during deployment. Tool results and resource content can also carry malicious instructions, so treat them as untrusted data. See [Chapter 11](../11_safety_reliability/README.md) for defenses.

## G.8 Summary: Traditional and MCP Approaches Compared

| Dimension | Traditional approach | MCP approach |
|------|----------|----------|
| Context sources | Manually assembled text | Discovered and read through the protocol |
| Information updates | Rewrite the prompt | Update on the server |
| Tool calls | Usage explained in prose | Parameters defined by JSON Schema |
| Access control | Written in the prompt and unenforceable | Enforced by the server, host, and user approval |
| Extensibility | Edit the prompt for each new capability | Discover new resources and tools at runtime |
| Token usage | Grows with the assembled content | Depends on which tools and resources are loaded |
| Version control | Scattered across applications | Can be managed centrally on the server |

With MCP, the work shifts from refining a single prompt to designing the whole context in which the model operates.

## G.9 Learning Resources

- [Official MCP Documentation](https://modelcontextprotocol.io/docs)
- [MCP Server Concepts: Tools / Resources / Prompts](https://modelcontextprotocol.io/docs/learn/server-concepts)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- Community-maintained collections of MCP servers

## Review Questions

1. How many tokens could you save in your current project’s prompts by adopting MCP?
2. How would you design an enterprise MCP server to manage prompt templates centrally?
3. When combining MCP with prompt caching, where would you set cache boundaries to maximize cost savings?
