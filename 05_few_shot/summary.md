## 本章小结

**示例能把任务边界和输出格式讲清楚，但是否有用、用哪几个、怎样排列，都要在目标模型上实测。**

- **零样本与少样本（5.1）**：先试零样本，效果不足再逐步增加示例；推理模型往往不需要示例。上下文学习不更新参数，错误的标签会误导规模较大的模型。
- **示例设计（5.2）**：示例要有代表性、多样、清晰、格式一致，可从 3–5 个开始，并平衡类别、覆盖边界；动态选择时限制每类条数，评估时剔除测试样本。
- **应用场景（5.3）**：分类要列出全部类别并留出“其他”，提取和格式转换要写明缺失值怎样处理。
- **常见问题（5.4）**：JSON 优先用结构化输出保证格式；示例顺序会影响结果，应交错排列各类示例，更换模型后重新测试。
- **实战练习（5.5）**：比较两种提示方式时，使用同一组标注数据，并检查示例是否与测试集重复。

配套练习：在书稿仓库根目录运行 `python3 examples/02_few_shot_learning.py`。查看情感分类示例，标出示例中的标签和待分类的最后一条输入。[示例源码](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/02_few_shot_learning.py)使用本地模拟响应，无需 API 密钥。

### 延伸阅读

- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)：GPT-3 论文，比较零样本、单样本和少样本
- [Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?](https://arxiv.org/abs/2202.12837)：示例中的标签、输入分布和格式各起什么作用
- [Larger language models do in-context learning differently](https://arxiv.org/abs/2303.03846)：不同规模的模型怎样对待反转的标签
- [Few-Shot Prompting Guide](https://www.promptingguide.ai/techniques/fewshot)：少样本提示技术详解

---

[下一章：思维链与推理增强 →](../06_chain_of_thought/README.md)
