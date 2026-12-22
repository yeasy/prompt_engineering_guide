## Chapter Summary

**Prompts are still the starting point, but whether a system works reliably also depends on context management, the division of work, and constraints enforced by programs. Use evaluations to show that each technique you add actually helps.**

- **Context engineering (14.1)**: Longer contexts are more prone to poisoning, distraction, confusion, and clashes. Load information when it is needed, move long content into files, and use reversible compaction before summarization. Harness engineering goes further and manages permissions, error recovery, and state.
- **Multi-agent collaboration (14.2)**: Split a task only when subtasks can run in parallel, need separate contexts, or require conflicting tools. Tasks with sequential dependencies may get worse. MCP connects tools and data, and A2A connects agents.
- **Career development (14.3)**: Prompting skills are now spread across development, product, security, and business roles. The strongest proof is test data that others can verify.
- **Industry applications (14.4)**: Prompts define the role, the source material, and when to refuse. Programs and people handle permissions, compliance, and fact-checking. Track quality and efficiency together when measuring results.

### Further Reading

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents): When to use fixed workflows and when to use agents
- [Effective Context Engineering for AI Agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): Anthropic's approach to context engineering
- [How We Built Our Multi-Agent Research System](https://www.anthropic.com/research/multi-agent-research-system): Design and lessons learned from a multi-agent research system
- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296): How task structure affects multi-agent performance
- [Model Context Protocol](https://modelcontextprotocol.io/) and [A2A Protocol](https://a2a-protocol.org/latest/): Official documentation for the two protocols

---

*This is the end of the main text. Thank you for reading. For common templates, terms, and decision trees, see the [appendices](../appendix/a_templates.md).*
