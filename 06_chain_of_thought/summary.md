## 本章小结

**让模型多推理，对数学、逻辑等多步任务通常有效，对其他任务收益有限；用提示词引导还是用推理模型，应由同一组样本上的准确率、延迟和费用决定。**

- **思维链的原理与局限（6.1）**：步骤要写在答案之前，后面的步骤才能利用中间结果；写出的推理未必是模型得出答案的真实原因，不能作为审计证据。
- **零样本与少样本（6.2）**：先试触发语，需要固定步骤或格式时再加示例；验算要写明方法，不要只说“再检查一遍”。
- **自洽性（6.3）**：独立采样多次再投票，解析失败的回复留在分母中，平票或共识不足时不返回答案。
- **思维树（6.4）**：适合需要试探且中间状态可以评估的问题，搜索和终点判断由程序负责；没有外部反馈的自我修订可能降低准确率。
- **推理模型（6.5）**：写清目标、约束和交付内容，用接口参数控制推理深度，并检查回复是否被截断。
- **选型与升级（6.6）**：先确认错误确实来自推理，再选择达标配置中最便宜的一个；结果能用程序检查时，可以先用快速模型，未通过再升级。

配套练习：在书稿仓库根目录运行 `python3 examples/03_chain_of_thought.py`。阅读鸡兔同笼示例，自己列出两个方程，并用头数和腿数检查答案。[示例源码](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/03_chain_of_thought.py)使用本地模拟响应，无需 API 密钥。

### 延伸阅读

- [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)：思维链的原始论文
- [To CoT or not to CoT? Chain-of-thought helps mainly on math and symbolic reasoning](https://arxiv.org/abs/2409.12183)：思维链在哪些任务上有效
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171)：自洽性的原始论文
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601)：思维树论文
- [Reasoning Models Don't Always Say What They Think](https://arxiv.org/abs/2505.05410)：推理模型的思维链是否忠实

---

[下一章：提示词链与任务分解 →](../07_prompt_chaining/README.md)
