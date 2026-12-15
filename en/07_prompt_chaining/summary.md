## Chapter Summary

Prompt chaining breaks a complex task into steps that can be automated and checked individually.

### Key Concepts

- **Prompt chaining**: A series of prompt calls in which the output of one step becomes the input to the next
- **Task decomposition**: Breaking a complex task into manageable subtasks
- **Design patterns**: Standard solutions to common problems
- **State management**: Passing and maintaining information effectively across steps

### Key Takeaways

1. **Principles of task decomposition**
   - Single responsibility: Each step does one thing
   - Clear boundaries: Define inputs and outputs precisely
   - Appropriate granularity: Keep steps neither too fine-grained nor too coarse-grained
   - Independent verification: Make each step testable on its own

2. **Common design patterns**

   | Pattern | Characteristics | Use cases |
   |------|------|----------|
   | Sequential chain | Linear execution | Pipeline processing |
   | Branching chain | Conditional routing | Processing by category |
   | Parallel chain | Concurrent execution | Independent tasks |
   | Looping chain | Iterative refinement | Successive quality improvements |
   | Validation chain | Result verification | Quality assurance |
   | Hierarchical chain | Multilevel decomposition | Complex tasks |

3. **Strategies for passing context**
   - Full context: Preserves all information but consumes many tokens
   - Summarized context: Saves tokens but may lose details
   - Structured context: Has a clear structure and is easy to parse

4. **State management patterns**
   - Stateless: Simple scenarios
   - State accumulation: Tasks that require historical information
   - External storage: Long-running workflows that can resume after an interruption

5. **Multi-turn dialogue management**
   - Trimming conversation history: Fixed windows, dynamic summaries, and entity extraction
   - Countering instruction drift: Restate instructions at the end of the prompt and enforce structured responses
   - Guiding complex conversations: Use a state machine to assemble prompts dynamically

### Lessons from the Case Study

The competitive analysis report generator demonstrated how to:
- Break complex report generation into 6 focused steps
- Identify independent analyses that can run in parallel (feature comparison and pricing analysis), although the sample code runs them sequentially for simplicity
- Use a validation chain to ensure output quality
- Pass context in a structured format

### Practical Checklist

When building a prompt chain, ask:
- [ ] Is the task broken down appropriately?
- [ ] Does each step have a single, clearly defined responsibility?
- [ ] Are the interfaces between steps clearly defined?
- [ ] Is the strategy for passing context appropriate?
- [ ] Does the workflow include the necessary error handling?
- [ ] Are quality checks in place?

For practice, run `python3 examples/04_prompt_chaining.py` from the repository root. Trace how the writing workflow turns an outline into a draft, then passes that draft to the editing step. The [sample code](https://github.com/yeasy/prompt_engineering_guide/blob/main/examples/04_prompt_chaining.py) simulates responses locally and requires no API key.

### Further Reading

#### 7.1 Task Decomposition

- [Least-to-Most Prompting](https://arxiv.org/abs/2205.10625) - A paper on task decomposition strategies

#### 7.2 Design Patterns

- [LangChain Chains](https://docs.langchain.com/oss/python/langgraph/workflows-agents) - Core concepts of chaining calls in LangChain
- [Prompt Chaining Guide](https://www.promptingguide.ai/techniques/prompt_chaining) - A guide to prompt chaining patterns

#### 7.3 Passing Context and Managing State

- [Mem0 (Memory for AI)](https://github.com/mem0ai/mem0) - A framework for managing language model memory and state

#### 7.5 Multi-Turn Dialogue Management

- [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state) - OpenAI’s guide to managing conversation state

### Coming Up Next

[Chapter 8](../08_react_tools/README.md) opens the section on advanced applications. It introduces ReAct, a framework for combining reasoning with tool use to interact with external systems.

---

[Next Chapter: ReAct and Tool Use →](../08_react_tools/README.md)
---

> 📝 **Found an error or have a suggestion?** Open an [Issue](https://github.com/yeasy/prompt_engineering_guide/issues) or submit a [PR](https://github.com/yeasy/prompt_engineering_guide/pulls).
