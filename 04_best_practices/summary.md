## 本章小结

**把要求写成可以检查的条件，把规则、资料和输入分开放置，再用固定的测试集判断每次修改是否有效。角色设定和分隔符各有用处，但前者不保证准确，后者不保证安全。**

- **清晰与具体（4.1）**：消除歧义，写明数量、标准和用途；要求引用数据时，同时提供资料。
- **分隔符（4.2）**：用 XML 标签或 Markdown 标题区分各部分，并保持一致；防范注入要靠程序中的权限检查。
- **角色设定（4.3）**：用角色调整语气和视角，用资料和标准保证质量；想用角色提高准确率，须先做对比测试。
- **迭代测试（4.4）**：先定标准和用例，再多次运行、一次只改一处，最后做回归测试。
- **系统提示词（4.5）**：固定规则在前，变化的内容在后；用户输入和外部资料不写入系统提示词，强制限制由程序执行。

### 延伸阅读

- [OpenAI 提示词指南](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [Anthropic 提示词最佳实践](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Google 提示词策略](https://aistudio.google.com/docs/prompting-strategies)

---

[下一章：少样本学习与示例驱动 →](../05_few_shot/README.md)
