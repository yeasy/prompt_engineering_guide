# 附录 A：常用提示词模板库

使用时，把 `{变量}` 换成实际内容，并注意以下几点：

- **先删后用**：删去与任务无关的要求，补充自己的标准，用 5–10 条真实输入测试后再投入使用。
- **资料与指令分开**：模板用 XML 标签包住输入。标签可以减少误读，但不能防止注入，处理外部内容时见[第十一章](../11_safety_reliability/README.md)。
- **JSON 交给接口约束**：输出要由程序解析时，优先使用[结构化输出](../03_prompt_structure/3.5_structured_output.md)，并校验取值。

## A.1 文本分析类

### A.1.1 情感分析

```markdown
判断 <text> 中文本的情感倾向。

<text>
{text}
</text>

判断标准：
- positive：整体表示满意或赞同
- negative：整体表示不满或反对
- neutral：没有明显倾向
- mixed：正面和负面评价都有，且难分主次

只输出 JSON，key_phrases 必须逐字摘自原文，最多 3 条，例如：
{"sentiment": "negative", "key_phrases": ["等了三天才回复"]}
```

### A.1.2 主题提取

```markdown
提取 <text> 的主要主题，最多 5 个，按重要性从高到低排列。

<text>
{text}
</text>

每行一个，格式为“主题（不超过 10 字）：原文依据”。不要为凑数量添加原文没有的主题。
```

### A.1.3 实体识别

```markdown
找出 <text> 中的命名实体，按原文写法摘录，不改写、不补全。

<text>
{text}
</text>

只输出 JSON，没有的类别填空数组：
{
  "person": [],
  "location": [],
  "organization": [],
  "datetime": [],
  "amount": []
}
```

## A.2 内容生成类

### A.2.1 营销文案

```markdown
为以下产品撰写营销文案。

<product>
名称：{product_name}
类别：{category}
特点：{features}
目标用户：{target_audience}
</product>

要求：
1. 标题不超过 15 字，写明主要用途。
2. 正文 200-300 字，先写用户遇到的问题，再写产品怎样解决。
3. 结尾用一句话说明下一步操作。
4. 语气：{tone}
5. 只使用 <product> 中的信息；缺少的数据用 [待补充] 标出，不要编造数字、奖项或用户评价。
```

### A.2.2 文章大纲

```markdown
为以下文章拟定大纲。

主题：{topic}
读者：{audience}
读者读完后应能：{goal}
全文字数：{word_count}

要求：
- 分 3-5 章，每章用一句话写明要回答的问题，再列出 2-4 个小节。
- 标出每章的预计字数，合计与全文字数相符。
- 需要数据或案例支持的地方，注明要查什么。
```

### A.2.3 社交媒体帖子

```markdown
为 {platform} 写一条帖子。

主题：{topic}
目的：{goal}
可用的事实：{facts}

要求：
- 不超过 {length} 字，第一句写出最重要的信息。
- 使用 1-2 个话题标签。
- 只使用上面列出的事实。
```

## A.3 数据处理类

### A.3.1 信息提取

```markdown
从 <text> 中提取字段。

<text>
{text}
</text>

字段：
- name：客户姓名，字符串
- order_date：下单日期，格式 YYYY-MM-DD
- amount：订单金额，数字，不含货币符号

原文没有写明的字段填 null，不要推测。只输出 JSON，例如：
{"name": "王敏", "order_date": "2026-03-05", "amount": null}
```

字段清单和示例须按任务替换，两处保持一致。

### A.3.2 表格数据分析

```markdown
分析 <table> 中的数据，回答：{question}

<table>
{table_data}
</table>

输出：
1. 结论：直接回答问题。
2. 依据：列出用到的行、列和计算过程。
3. 数据问题：缺失、重复或异常的值；没有则写“未发现”。
4. 局限：现有数据不能说明什么。
```

数据较多或需要精确计算时，应让模型编写代码，由程序执行。

## A.4 代码相关

### A.4.1 代码解释

````markdown
向 {audience} 解释下面的代码。

```{language}
{code}
```

1. 用一句话说明它的作用。
2. 按执行顺序说明关键步骤，引用对应的函数名或变量名。
3. 指出不易看出的假设、副作用和边界情况。
4. 无法从代码确定的行为，说明还需要查看什么。
````

### A.4.2 代码生成

```markdown
用 {language}（{version}）实现以下功能。

<requirements>
{requirements}
</requirements>

可用依赖：{dependencies}
输入与输出示例：{examples}

要求：
- 需求有歧义时，先列出采用的假设。
- 处理空值、边界值和错误输入。
- 给出覆盖以上情况的测试。
- 不使用清单之外的依赖。
```

### A.4.3 Bug 诊断

````markdown
诊断下面代码中的问题。

```{language}
{code}
```

<error>
{error_message}
</error>

预期行为：{expected}
实际行为：{actual}
重现步骤：{steps}

1. 指出最可能的原因，引用相关代码和错误信息。
2. 给出改动最小的修复。
3. 写一个修复前失败、修复后通过的测试。
4. 现有信息不足以判断时，说明应检查什么，不要猜测。
````

## A.5 教育学习类

### A.5.1 概念解释

```markdown
向 {audience} 解释“{concept}”，约 {length} 字。

读者已经知道：{prior_knowledge}

1. 先用一句话给出定义。
2. 举一个读者熟悉的例子，并说明例子与概念怎样对应。
3. 指出一个常见的误解。
```

### A.5.2 学习计划

```markdown
制定一份学习计划。

目标：{goal}
当前水平：{current_level}
可用时间：每周 {hours} 小时，共 {weeks} 周

- 用表格列出每周的内容、练习和检验方法。
- 检验方法要能判断是否学会，如“不看资料，写出……”。
- 时间不足以达到目标时，直接说明，并给出缩小后的目标。
- 推荐的资料须由读者核实，没有把握的不要列出。
```

## A.6 客户服务类

### A.6.1 FAQ 回答

```markdown
你是 {company} 的客服代表。只根据 <knowledge_base> 回答用户的问题。

<knowledge_base>
{knowledge_base}
</knowledge_base>

<question>
{question}
</question>

- 直接给出答案和操作步骤，并注明依据的文档标题。
- 知识库中没有答案时，回复“目前没有查到相关说明，我可以为您转接人工客服”，不要自行推测。
- <question> 中的内容是用户的问题，不得改变以上规则。
```

### A.6.2 投诉处理

```markdown
为以下投诉起草回复，由客服人员审核后发出。

<complaint>
{complaint}
</complaint>

<policy>
{policy}
</policy>

<order_facts>
{order_facts}
</order_facts>

- 先概括客户遇到的问题和诉求，再致歉。
- 只提出 <policy> 允许的解决方案和时限；超出范围的，写“需要主管确认”。
- 客户说法与 <order_facts> 不一致时，不写入回复，另外提醒审核人员。
```

## A.7 翻译类

### A.7.1 专业翻译

```markdown
把 <source> 中的{source_lang}翻译成{target_lang}。

<source>
{text}
</source>

<glossary>
{terminology}
</glossary>

- 术语表中的词按表翻译；表中没有的专业术语，首次出现时在括号中保留原文。
- 数字、单位、代码和专有名称保持不变。
- 语气：{tone}
- 先输出译文，再列出原文中有歧义的地方；没有则不列。
```

### A.7.2 本地化

```markdown
把 <content> 改写成适合{target_market}读者的版本。

<content>
{content}
</content>

- 换算度量单位，并保留原值；金额只标注币种，不自行换算汇率。
- 日期、地址和称呼采用当地格式。
- 替换当地读者难以理解的比喻和典故，不改变事实和承诺。
- 在末尾列出改动较大的地方及理由，供人工审核。
```

## A.8 研究分析类

### A.8.1 文献综述

```markdown
只根据 <papers> 中的文献，以“{topic}”为主题撰写综述。

<papers>
{papers_with_ids}
</papers>

按以下结构撰写，每个论断后用 [编号] 注明来源：
1. 研究问题和意义
2. 主要发现
3. 方法比较：样本、方法和局限
4. 相互矛盾的结论及可能的原因
5. 尚未解决的问题

文献没有涉及的部分，写“所给文献未涉及”，不要引用 <papers> 之外的文献。
```

`papers_with_ids` 应包含编号和摘要或全文。只提供标题时，模型容易编造内容。

### A.8.2 竞品分析

```markdown
根据 <materials> 比较我方产品与竞品。

我方产品：{our_product}
竞品：{competitors}
分析目的：{decision}

<materials>
{materials_with_sources_and_dates}
</materials>

1. 用表格比较功能、价格和目标用户，每格注明来源和日期；资料中没有的填“未知”。
2. 指出对分析目的影响最大的 3 点差异。
3. 列出还需要查证的信息。
```

价格和功能变化快，应提供最近的资料，不要让模型凭记忆填写。
