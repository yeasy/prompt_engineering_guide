## 本章小结

**提示词的每一次修改，无论出自人工还是自动优化，都应先通过同一套评测，再小范围发布，并保留随时退回旧版的办法。**

- **自动生成（12.1）**：模型负责提出候选，评分函数负责筛选；初始提示词也要参加比较，最终效果要用没有参与搜索的测试集报告。
- **优化工具（12.2）**：工具能记录版本、运行评测、选择示例，但平台可能停用，提示词和测试集应以自己的代码仓库为准。
- **评估方法（12.3）**：能用规则判断的不交给模型；用模型评判时先写依据再打分，两两比较要交换位置；比较版本时要看置信区间或检验结果。
- **评估工具（12.3.8）**：回归检查要逐条比较新旧结果，调用失败或缺少安全用例都应阻止发布。
- **提示词运维（12.4）**：把提示词、模型和参数作为一个版本管理；灰度按用户分组，与同期旧版比较；回滚要有记录并经过演练。
- **成本管理（12.5）**：按接口返回的用量计费，比较每个成功任务的成本；缓存要高于平衡命中率才省钱，任务量太小时不值得专门优化。
- **实战练习（12.6）**：从生成候选到发布回滚，把以上方法完整做一遍。

### 延伸阅读

- [Large Language Models Are Human-Level Prompt Engineers](https://arxiv.org/abs/2211.01910)：APE 论文
- [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409)：OPRO 论文
- [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457)：利用文字反思改写提示词
- [DSPy 文档](https://dspy.ai/current/)：签名、优化器和评测的用法
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)：评判模型的偏差与应对办法
- [Promptfoo 文档](https://www.promptfoo.dev/docs/intro/)：配置、断言和 CI 集成

---

[下一章：平台特定策略 →](../13_platform_specific/README.md)
