# Appendix G: Integrating MCP with Prompt Engineering

## G.1 How MCP Affects Prompt Engineering

Since 2024, the Model Context Protocol (MCP) has been changing how we design and use prompts. The official MCP documentation defines it as an open standard for connecting AI applications to external systems. It gives applications access to data sources, tools, and workflows, including specialized prompt templates.

### Traditional Prompt Engineering vs. Context Engineering in the MCP Era

```text
Traditional approach (2023 and earlier):
  Manually assemble text → Static prompt → Send to model
  Problems:
  - Information is hard-coded in strings
  - Difficult to update and manage dynamically
  - Reassembling the prompt for each request is inefficient and error-prone
  - No way to inject new data in real time

MCP approach (2024 onward):
  Protocol-based injection → Dynamic context sources → Standardized interface → Send to model
  Advantages:
  - The protocol standardizes how applications supply context
  - Applications can inject information dynamically in real time
  - The model can request access to information it needs. The host application decides whether to provide it based on permissions and user policies
  - Explicit access controls and isolation mechanisms
```

## G.2 MCP’s Three Core Primitives and Prompt Engineering

MCP servers offer several capabilities. This appendix focuses on the three most directly relevant to prompt engineering: Resources, Tools, and Prompts.

### 1. Resources - Declarative Data Descriptions

Resources are application-driven sources of context. The server exposes resources, and the client application decides how to retrieve, filter, and present them to the model.

**Implications for prompt engineering**:

Traditional approach:
```text
System: "You have access to the following databases...
The database schema is...
The tables contain the following fields...
[Long, repetitive descriptions]"

Problem: The prompt consumes many tokens and is difficult to maintain.
```

MCP approach:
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

The prompt can be brief:
```text
You have access to the following resources:
- Customer Database (file:///customer_db)
- Product Catalog (file:///product_catalog)

The application can read the resources at these URIs as permissions allow and provide relevant excerpts to the model.
```

Advantages:
- In this example, token usage could drop by about 50% or more. Actual savings depend on resource size, caching strategy, and retrieval hit rate.
- The server manages resource descriptions, making them easy to update.
- The application can select, retrieve, or filter relevant resources for each task.

### 2. Tools - Standardized Operations

Tools are interfaces for operations the model can request. JSON Schema defines the input constraints. The host application should still handle permissions, approvals, and auditing.

**Implications for prompt engineering**:

Traditional approach (ReAct):
```text
You can use the following tools:
1. send_email(recipient, subject, body)
2. query_database(sql)
3. update_record(table, id, data)

[Lengthy instructions and examples]
```

MCP approach:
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

The prompt can be shorter:
```text
Use the send_email tool when you need to send an email.
MCP defines the format and parameters.
```

Advantages:
- Tool definitions are separate from prompts.
- The model automatically interprets tool signatures and constraints.
- Prompts need less repetitive text explaining how to use tools.

### 3. Prompts - A Library of Reusable Prompt Templates

Prompts are reusable, parameterized prompt templates that the server exposes. Users typically select them explicitly or trigger them through the application interface.

**Implications for prompt engineering**:

Traditional approach:
```text
Each application maintains its own prompts:
- The code review application has one set
- The documentation generator has another
- The content classifier has yet another
→ Extensive duplication, difficult version control, and limited sharing of best practices
```

MCP approach:
```text
The MCP server provides standardized prompt templates:

{
  "prompts": [
    {
      "name": "code_review",
      "description": "Code review prompt template",
      "arguments": [
        {"name": "language", "description": "Programming language"},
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

Application call:
```text
// Retrieve the prompt instead of building it manually
const prompt = await mcp.getPrompt("code_review", {
  language: "python",
  focus: "security"
});
```

Advantages:
- Prompts become shareable assets.
- Teams can track versions and build a collection of best practices.
- Prompts stay consistent across organizations and projects.

## G.3 How MCP Changes Prompt Design Principles

### Principle 1: From Including Everything to Retrieving Information on Demand

**Traditional approach**:
```text
System prompt =
  Role definition +
  Complete background information +
  Every potentially applicable rule +
  Tool instructions +
  Examples

→ A large, unwieldy prompt
```

**MCP approach**:
```text
System prompt =
  Core role definition +
  References to available resources and tools (brief declarations)

When the application exposes resources → The application retrieves and selects relevant context. The host decides whether to provide it based on permissions
When the application exposes tools → The model can request a call. The host or user authorizes execution according to policy
When specific guidance is needed → The application can retrieve a specific prompt template

→ A concise, efficient core prompt
```

### Principle 2: From Static Management to Dynamic Negotiation

**Traditional approach**:
```text
Prompts are static:
- They remain unchanged once written
- Or they must be rebuilt manually
- Version control is difficult
- Extending them is difficult
```

**MCP approach**:
```text
The protocol supplies prompt components dynamically:
- Resource lists can update in real time
- The server maintains tool definitions
- Applications and models can discover new capabilities at runtime
- Applications can inject information conditionally
```

### Principle 3: From Model-Centered to Context-Centered Design

**The evolution of prompt engineering**:
```text
Stage 1: Model-centered design (2020–2022)
  "I need to write a good prompt to guide the model."
  Focus: Optimizing the text itself

Stage 2: Chain of thought (2022–2023)
  "Use structured reasoning to improve model output."
  Focus: Prompt structure

Stage 3: Context-centered design (2024 onward)
  "How can I design the best context for the model to find answers on its own?"
  Focus: Context sources and dynamic assembly
```

## G.4 Best Practices in the MCP Era

### Practice 1: Keep System Prompts Short

**Example**:

```text

# Old approach (all details included, over 5,000 tokens)

You are a professional data analyst...
You have access to the following databases...
The database schemas include...
Supported query types include...
Follow these formatting rules...
[More lengthy instructions]

# MCP approach (core prompt, only 500 tokens)

You are a data analysis assistant.

Available resources:
- Customer database (db://customers)
- Sales database (db://sales)
- Product catalog (resource://products)

Available tools:
- query_database - Run SQL queries
- generate_report - Generate analysis reports

Use these resources and tools whenever you need data or need to perform a specific operation.
```

### Practice 2: Use the Prompts Template Library

**Managing prompts across an organization**:

```text
Prompt library on an enterprise MCP server:

prompts/
  ├─ business_analysis/
  │  ├─ competitor_analysis.json
  │  ├─ market_sizing.json
  │  └─ trend_analysis.json
  ├─ technical/
  │  ├─ code_review.json
  │  ├─ architecture_review.json
  │  └─ testing_strategy.json
  └─ content/
     ├─ blog_post_outline.json
     ├─ social_media.json
     └─ product_documentation.json
```

Application usage:
```python

# Avoid duplicating prompts in every application

class AnalysisAgent:
    async def analyze_competitor(self, company_name):
        # Retrieve the latest prompt template from the MCP server
        prompt_template = await mcp.getPrompt(
            "competitor_analysis",
            {"company": company_name}
        )
        result = await claude.process(prompt_template)
        return result
```

### Practice 3: Inject Context Conditionally

**Select resources dynamically based on the user’s query**:

```python
class SmartContextBuilder:
    async def build_context(self, user_query):
        context_parts = []

        # Core system prompt (always included)
        context_parts.append(self.base_system_prompt)

        # Dynamically discover relevant resources through MCP
        if "customer" in user_query or "order" in user_query:
            customer_resource = await mcp.getResource("db://customers")
            context_parts.append(f"Relevant resource: {customer_resource}")

        if "product" in user_query:
            product_resource = await mcp.getResource("resource://products")
            context_parts.append(f"Relevant resource: {product_resource}")

        # Select the appropriate tool set based on query complexity
        if self.is_complex_query(user_query):
            tools = await mcp.discoverTools(category="advanced")
        else:
            tools = await mcp.discoverTools(category="basic")

        context_parts.append(f"Available tools: {tools}")

        return "\n\n".join(context_parts)
```

### Practice 4: Design Agents Around MCP

**A new agent architecture**:

```text
User input
  ↓
[Perception]
  ├─ Retrieve the "Task Understanding" template through MCP Prompts
  ├─ Discover relevant data sources through MCP Resources
  └─ Identify available operations from the MCP Tools list
  ↓
[Planning]
  ├─ Develop a plan based on the resources discovered
  └─ Determine the sequence of tool calls needed
  ↓
[Execution]
  ├─ Call MCP tools to perform each step
  ├─ Query MCP resources in real time for the required data
  └─ Adjust the plan based on feedback
  ↓
[Response]
  └─ Format the output using an MCP prompt template
```

## G.5 MCP and Cost Optimization

### Reducing Token Usage

```text
Traditional prompt engineering:
  System prompt: 2,000 tokens
  Tool definitions: 1,500 tokens
  Examples: 1,000 tokens
  Current conversation: 500 tokens
  ─────────────────
  Total: 5,000 tokens/request

MCP approach:
  System prompt: 300 tokens
  Resource/tool references: 100 tokens (names and URIs only)
  Current conversation: 500 tokens
  ─────────────────
  Total: 900 tokens/request

Savings in this example: 82% (illustrates the scale of potential savings, with no general guarantee)
```

### Combining Prompt Caching with MCP

```text
Best practices for MCP and prompt caching:

1. Cache the base system prompt
   - This part rarely changes
   - The prompt must meet the target model's minimum cacheable length. Otherwise, even marking it with `cache_control` will have no effect
     (Anthropic's current minimums are 512 tokens for Fable 5.2 / Mythos 5.2 / Fable 5.1 / Mythos 5.1 / Opus 5.5 / Sonnet 5.5 / Fable 5 / Mythos 5 / Opus 5 / Haiku 5.5, 1,024 tokens for Sonnet 5 / Opus 4.8 / Sonnet 4.6,
     and 4,096 tokens for Haiku 4.5. Shorter prompts silently bypass the cache without raising an error)
   - Cache hit rates can be high, depending on system prompt stability and the provider's caching policy. Check the provider's cache statistics to verify the actual rate

2. Dynamically inject MCP resources and tool results
   - Keep tool definitions fixed in model requests and place dynamic content after the cache breakpoint
   - Changing the top-level tools definitions in a Claude request requires rebuilding the prefix cache

3. Results:
   - Caching reduces baseline costs
   - MCP adapts dynamically to each query
   - Combining the two can yield substantial savings
```

## G.6 Enterprise MCP Deployment Example

```python

# Example enterprise MCP server configuration

class EnterpriseMCPServer:
    def __init__(self):
        self.resources = []
        self.tools = []
        self.prompts = []

    def setup_resources(self):
        """Register enterprise data sources."""
        self.resources.extend([
            {
                "uri": "db://salesforce",
                "name": "Sales Database",
                "auth": "oauth2",
                "read_only": False
            },
            {
                "uri": "db://jira",
                "name": "Project Management",
                "auth": "api_key",
                "read_only": True
            },
            {
                "uri": "file://company_docs",
                "name": "Company Knowledge Base",
                "auth": "none",
                "read_only": True
            }
        ])

    def setup_tools(self):
        """Register enterprise tools."""
        self.tools.extend([
            {
                "name": "create_ticket",
                "description": "Create a ticket in Jira",
                "requires_auth": True,
                "rate_limit": "100/hour"
            },
            {
                "name": "update_sales_record",
                "description": "Update a Salesforce sales record",
                "requires_auth": True,
                "rate_limit": "1000/hour"
            }
        ])

    def setup_prompts(self):
        """Register the library of standardized prompt templates."""
        self.prompts.extend([
            {
                "name": "sales_analysis",
                "version": "2.1",
                "maintained_by": "sales_team",
                "last_updated": "2024-03-01"
            },
            {
                "name": "technical_design_review",
                "version": "1.5",
                "maintained_by": "engineering_team",
                "last_updated": "2024-02-28"
            }
        ])
```

## G.7 Security Considerations in the MCP Era

### Prompts Alone Cannot Enforce Permissions

```text
Traditional approach:
  Describe permissions in the prompt → Prompt injection attacks can easily bypass them

MCP approach:
  The server, host application, and user approval process jointly enforce permissions
  ├─ A role can query only resources it has permission to read
  ├─ A tool may require additional authorization
  ├─ Sensitive operations require audit logs
  └─ The prompt need not repeat the permissions

→ The architecture enforces security independently of prompt wording
```

## G.8 Summary: Traditional and MCP Approaches Compared

```text
Dimension          Traditional approach                    MCP approach
────────────────────────────────────────────────────────────────────────────────────────────
Context sources    Manually assembled text                 Protocol-based declarations
Information updates Rewrite the prompt                     Update on the server
Tool calls         Detailed usage instructions             Standardized JSON
Access control     Permissions described in the prompt     Server/host enforcement and user approval
Extensibility      Edit the prompt for each new capability Automatic discovery
Token usage        Grows as more context is added           Usually lower (illustrative, depends on resource granularity)
Version control    Difficult                               Standardized
────────────────────────────────────────────────────────────────────────────────────────────

Key shift:
From "carefully crafting a single prompt"
to "designing the best possible context"
```

## G.9 Learning Resources

- [Official MCP Documentation](https://modelcontextprotocol.io/docs)
- [MCP Server Concepts: Tools / Resources / Prompts](https://modelcontextprotocol.io/docs/learn/server-concepts)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- Community-maintained collections of MCP servers

## Review Questions

1. How many tokens could you save in your current project’s prompts by adopting MCP?
2. How would you design an enterprise MCP server to manage prompt templates centrally?
3. When combining MCP with prompt caching, where would you set cache boundaries to maximize cost savings?
