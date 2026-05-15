---
title: "ReAct Framework"
category: "methods"
tags: ["prompting", "agents", "reasoning", "tool_use", "planning"]
related: ["[[llm_agents]]", "[[tool_use]]", "[[chain_of_thought]]", "[[action_execution]]", "[[reflexion]]", "[[tree_of_thoughts]]"]
sources: ["lilianweng_llm_powered_agents.extracted.txt", "promptingguide_prompt_engineering.extracted.txt"]
last_updated: "2026-05-15"
---

# ReAct Framework

## What It Is

ReAct (Reasoning + Acting) is an agent prompting pattern that interleaves **reasoning traces** with **action execution** to solve complex tasks requiring both thought and environmental interaction. The framework operates through repeating cycles of:

1. **Thought** — The model reasons about the current state and what to do next
2. **Action** — The model executes a tool call or takes an action in the environment
3. **Observation** — The system provides feedback about the action's result

Unlike pure [[chain_of_thought]] prompting (which generates reasoning in isolation) or direct tool-calling approaches (which skip explicit reasoning), ReAct combines both capabilities into a unified loop. This allows agents to dynamically adjust their plans based on real-world feedback rather than committing to a fixed reasoning chain upfront.

## Why It Matters for AI PMs

ReAct is foundational to modern [[llm_agents]] and represents a practical framework for building products that go beyond simple Q&A. Understanding ReAct helps AI PMs:

- **Design agentic features**: Products like research assistants, coding copilots, and automated workflows rely on ReAct-style loops
- **Debug agent failures**: When agents make wrong tool calls or get stuck, understanding the Thought-Action-Observation cycle helps diagnose where breakdowns occur
- **Set realistic expectations**: ReAct exposes the inherent challenges of multi-step agent execution (error accumulation, context management, tool reliability)
- **Evaluate tradeoffs**: The framework highlights when explicit reasoning helps vs. when direct action is more efficient

As agentic AI products become mainstream, ReAct patterns will be as common in product specs as RESTful APIs are today.

## How It Works

### The Basic Loop

A ReAct agent follows this pattern:

```
Thought: I need to find information about X to answer the question
Action: search("X")
Observation: [Search results about X]

Thought: The search results mention Y, which is relevant. I should get more details
Action: lookup("Y")
Observation: [Details about Y]

Thought: Now I have enough information to provide an answer
Action: finish("The answer is Z because...")
```

Each cycle grounds the agent's reasoning in real feedback, allowing course correction when initial assumptions prove wrong.

### Key Advantages Over Alternatives

**vs. Pure Chain of Thought**: [[chain_of_thought]] generates a complete reasoning trace before acting, but can't adapt if early assumptions are incorrect. ReAct gets environmental feedback at each step.

**vs. Direct Tool Use**: Calling tools without explicit reasoning makes debugging harder and can lead to inefficient tool usage (e.g., multiple redundant searches). ReAct's thought steps provide transparency.

**vs. [[tree_of_thoughts]]**: ToT explores multiple reasoning branches in parallel but doesn't integrate real-world [[action_execution]]. ReAct grounds reasoning in actual tool results rather than hypothetical branches.

### Integration with Other Techniques

The sources note ReAct works alongside:
- **[[reflexion]]**: Adding memory of prior failures allows ReAct agents to improve through verbal reinforcement learning
- **Self-consistency**: Running multiple ReAct traces and voting on answers boosts reliability
- **Auto-CoT**: Automatically generating reasoning examples for ReAct demonstrations

## Practical Considerations

### When ReAct Excels

- Tasks requiring **information gathering** (research, data analysis)
- **Multi-step workflows** where early steps inform later ones
- Scenarios where **tool availability is dynamic** (checking if an API call succeeded before proceeding)
- **Debugging and transparency requirements** — explicit thought steps make agent behavior interpretable

### Known Limitations

The sources identify several challenges with ReAct-style agents:

1. **Finite context length**: Long ReAct traces consume token budgets quickly, limiting how much history the agent can reference
2. **Reliability of natural language interfaces**: Tool calls expressed as natural language can be ambiguous or malformed, causing execution failures
3. **Error accumulation**: Each Thought-Action-Observation cycle introduces potential errors that compound across steps
4. **Long-term planning difficulties**: Even with explicit reasoning, models struggle to maintain coherent multi-step plans over extended ReAct loops

These aren't ReAct-specific issues but are *exposed* by ReAct's multi-step nature.

## Product / Interview Angle

### Interview Questions You Should Expect

**Design question**: "You're building a customer support agent that needs to look up order status, check inventory, and process returns. How would you structure the agent's decision-making?"

**Strong answer framework**:
- Explain ReAct's Thought-Action-Observation loop
- Walk through a sample trace showing how the agent decides which tool to call
- Address error handling: "If the order lookup fails, the agent should Thought: 'The order ID might be invalid' → Action: ask_user_for_clarification()"
- Mention evaluation: "We'd test ReAct traces end-to-end and measure success rate, average steps to completion, and hallucination rate"

**Follow-up**: "How would you improve reliability?"
- Reference self-consistency (run multiple traces, vote on actions)
- Mention [[reflexion]] for learning from failures
- Discuss hybrid approaches: "Simple tasks might skip explicit Thought steps for efficiency"

**System design question**: "What are the engineering challenges of a ReAct-based agent?"

**Key points to cover**:
- Context window management (summarizing old Observations)
- Tool reliability (retry logic, fallback strategies)
- Latency: each cycle requires an LLM call + tool execution
- Observability: logging/debugging multi-step traces

### Real-World Products Using ReAct Patterns

The sources mention:
- **ChemCrow**: Chemistry research assistant
- **AutoGPT / GPT-Engineer**: Code generation systems that iteratively plan and execute
- **Generative agents**: Stanford + Google research on simulating human behavior through ReAct-style loops

Understanding ReAct helps you analyze how products like GitHub Copilot Workspace, Cursor's agent mode, or customer support AI actually work under the hood.

## Related

- [[llm_agents]] — ReAct is a core planning mechanism for autonomous agents
- [[tool_use]] — The "Action" step in ReAct cycles involves calling external tools/APIs
- [[chain_of_thought]] — ReAct extends CoT by grounding reasoning in real environmental feedback
- [[action_execution]] — ReAct formalizes how agents translate reasoning into concrete actions
- [[reflexion]] — Adds memory and self-correction to ReAct loops for improved performance
- [[tree_of_thoughts]] — Alternative reasoning framework exploring multiple paths; ReAct focuses on single-path grounded execution