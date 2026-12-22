# 附录 B：术语表

本附录按英文首字母排列提示词工程和大语言模型的常用术语。

## A

**A2A Protocol（Agent2Agent 协议）**
智能体之间通信的开放协议，由 Google 于 2025 年发布，现由 Agentic AI Foundation 管理。它规定智能体怎样公布能力、收发消息和交付任务结果。详见 [14.2 节](../14_future/14.2_multi_agent.md)。

**Adaptive Thinking（自适应思考）**
Claude 的一种推理模式（`type: "adaptive"`），由模型根据任务决定是否思考、思考多深，可用 `effort` 调节。各型号的默认设置和能否关闭不同，见[附录 H](h_volatile_facts.md)。

**Agent（智能体）**
由模型根据目标和当前结果自行决定下一步行动、反复调用工具，直到完成任务或达到停止条件的系统。

**Agentic RAG（智能体驱动的检索增强生成）**
由智能体决定是否检索、检索什么以及是否继续检索的 RAG，可进行多轮。

**APE（自动提示词工程师）**
Automatic Prompt Engineer，用模型生成候选提示词，再按评测结果筛选和改进的方法。详见 [12.1 节](../12_automated_pe/12.1_auto_generation.md)。

**API（应用程序接口）**
Application Programming Interface，程序之间相互调用的接口。大语言模型通常通过 API 提供服务。

**Attention Mechanism（注意力机制）**
Transformer 的核心机制，计算输入序列中各个 Token 之间的关联程度。

## B

**Beam Search（束搜索）**
一种解码策略，每一步保留概率最高的若干个候选序列，最后选出总体概率最高的一个。常用于机器翻译；对话模型更常用采样。

**Bias（偏见）**
模型输出中的系统性倾向，可能来自训练数据、标注或产品设计。

## C

**Chain-of-Thought（思维链）**
简称 CoT，引导模型先写出中间步骤、再给出答案的提示技术，主要用于数学、逻辑等多步任务。详见[第六章](../06_chain_of_thought/README.md)。

**ChatML**
一种标记对话角色和消息边界的格式，部分开源模型采用。

**Chunk（文档块）**
RAG 系统把长文档切分成的较小片段，是检索的基本单位。

**Context Engineering（上下文工程）**
管理每次请求中放入哪些信息、怎样排列、何时清理的工程方法，涵盖系统指令、检索内容、工具结果和记忆等。详见 [14.1 节](../14_future/14.1_context_engineering.md)。

**Context Rot（上下文腐烂）**
输入尚未超出窗口，但随着长度增加，模型准确利用信息的能力下降的现象。详见 [2.4 节](../02_llm_basics/2.4_context_window.md)。

**Context Window（上下文窗口）**
模型一次请求中能够处理的 Token 总数，输入、思考和输出都计算在内。

## D

**Delimiter（分隔符）**
区分提示词各部分的标记，如三引号、XML 标签。

## E

**Embedding（嵌入）**
把文本等内容转换成向量，使语义相近的内容在向量空间中距离较近，常用于检索。

**Extended Thinking（扩展思考）**
Claude 让模型在回答前先行推理的功能。早期型号由开发者用 `budget_tokens` 设定思考的 Token 预算，较新的型号已改用自适应思考。各型号的支持情况见[附录 H](h_volatile_facts.md)。

## F

**Few-Shot Learning（少样本学习）**
在提示词中提供少量示例，让模型据此判断任务要求和输出格式。详见[第五章](../05_few_shot/README.md)。

**Fine-tuning（微调）**
在预训练模型的基础上，用特定数据继续训练，使其适应某类任务。

**Function Calling（函数调用）**
又称工具调用（tool calling）。模型根据给定的工具定义生成结构化的调用请求，由应用程序执行并返回结果。详见 [8.2 节](../08_react_tools/8.2_function_calling.md)。

## G

**Generative AI（生成式 AI）**
能够生成文本、图像、音频等新内容的人工智能技术。

**Grounding（依据资料作答）**
让模型根据可核对的外部资料作答，以减少幻觉。

## H

**Hallucination（幻觉）**
模型生成的看似合理、实际错误或没有依据的内容。详见 [11.2 节](../11_safety_reliability/11.2_hallucination.md)。

**Harness Engineering（Harness 工程）**
为智能体构建运行环境的工程，包括工具与权限、上下文管理、错误恢复、安全检查、状态持久化和可观测性。详见 [14.1.7 节](../14_future/14.1_context_engineering.md)。

**HITL（人工审核）**
Human-in-the-Loop，高风险操作或低把握的结果先由人核对，再执行或发布。

## I

**In-Context Learning（上下文学习）**
模型根据提示词中的说明和示例完成新任务，不更新参数。

**Instruction Tuning（指令调优）**
用大量“指令—回复”样本训练模型，提高其遵循指令的能力。

## J

**JSON（JavaScript 对象表示法）**
JavaScript Object Notation，一种轻量级数据交换格式，常用于结构化输出。

## L

**LangChain**
用于构建 LLM 应用和智能体的开源框架。

**LLM（大语言模型）**
Large Language Model，用大规模文本数据训练的语言模型。

## M

**MCP（模型上下文协议）**
Model Context Protocol，规定 AI 应用怎样连接外部工具、数据和提示模板的开放协议，由 Anthropic 于 2024 年发布，现由 Agentic AI Foundation 管理。详见[附录 G](g_mcp_and_prompt_engineering.md)。

**Meta-Prompting（元提示）**
用提示词生成或改进其他提示词的技术。

**MoE（混合专家模型）**
Mixture of Experts，一种模型架构，处理每个 Token 时只启用部分专家网络，以降低计算量。

**Multimodal（多模态）**
能够处理或生成文本、图像、音频等多种类型数据的能力。

## O

**One-Shot Learning（单样本学习）**
在提示词中只提供一个示例的做法。

## P

**Parameter（参数）**
模型在训练中学到的权重。参数量常用来表示模型规模。

**Prefill（预填充）**
预先写好模型回复的开头，引导它按特定格式继续。Claude 的现行型号已不支持，应改用结构化输出，见 [13.2 节](../13_platform_specific/13.2_anthropic_claude.md)。

**Prompt（提示词）**
发送给模型的输入，说明任务、背景和要求，可以包含文本、图像等内容。

**Prompt Caching（提示词缓存）**
服务商保存已处理过的提示词前缀，后续请求的前缀相同时直接复用，以降低费用和延迟。详见 [12.5 节](../12_automated_pe/12.5_promptops_cost_management.md)。

**Prompt Engineering（提示词工程）**
设计、测试和改进提示词，使模型稳定完成任务的方法。

**Prompt Injection（提示词注入）**
攻击者在输入或外部资料中夹带指令，使模型偏离原定任务的攻击方式。详见[第十一章](../11_safety_reliability/README.md)。

**PromptOps**
用软件运维的方法管理提示词，包括版本控制、评测、发布、监控和回滚。

## R

**RAG（检索增强生成）**
Retrieval-Augmented Generation，先检索相关资料，再让模型根据资料生成回答。详见[第九章](../09_rag/README.md)。

**ReAct**
Reasoning and Acting，让模型交替进行推理和行动的方法，每次行动的结果都用于下一步推理。详见[第八章](../08_react_tools/README.md)。

**RLHF（人类反馈强化学习）**
Reinforcement Learning from Human Feedback，用人类对输出的偏好训练模型的方法。

**Role（角色）**
在提示词中为模型设定的身份或专业领域，影响回复的风格和视角。API 中的 role 则指消息的发送方，如 system、user。

## S

**Self-Consistency（自洽性）**
对同一问题多次采样，再对最终答案投票，以提高推理准确率。详见 [6.3 节](../06_chain_of_thought/6.3_self_consistency.md)。

**Structured Outputs（结构化输出）**
由平台保证输出符合指定 JSON Schema 的功能。拒答、截断和内容错误仍需由程序处理。详见 [3.5 节](../03_prompt_structure/3.5_structured_output.md)。

**System Prompt（系统提示词）**
由应用开发者设定的整体规则和行为要求，通常放在对话开头。

## T

**Temperature（温度）**
控制采样随机性的参数，值越低，输出越稳定。部分推理模型不支持调整，见 [2.3 节](../02_llm_basics/2.3_parameters.md)。

**Token（词元）**
模型处理文本的基本单位，可以是一个词、词的一部分或一个标点。

**Top-k Sampling**
每步只从概率最高的 k 个 Token 中采样。

**Top-p Sampling（核采样）**
每步只从累积概率达到 p 的最小 Token 集合中采样。

**ToT（思维树）**
Tree of Thoughts，把推理过程组织成树，对中间状态进行评估、扩展和回溯。详见 [6.4 节](../06_chain_of_thought/6.4_tree_of_thought.md)。

**Transformer**
以注意力机制为核心的神经网络架构，多数大语言模型以它为基础。

## V

**Vector Database（向量数据库）**
存储向量并按相似度检索的数据库，常用于 RAG。

**VLM（视觉语言模型）**
Vision-Language Model，能够同时理解图像和文本的模型。

## Z

**Zero-Shot Learning（零样本学习）**
只用文字说明任务、不提供示例的做法。详见[第五章](../05_few_shot/README.md)。
