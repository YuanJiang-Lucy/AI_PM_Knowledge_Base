---
title: "Chain-of-Thought (CoT) Prompting"
category: "methods"
tags: ["prompt_engineering", "reasoning", "ai_techniques", "llm_optimization"]
related: ["[[prompt_engineering]]", "[[zero_shot_cot]]", "[[tree_of_thoughts]]", "[[reasoning_frameworks]]", "[[react_pattern]]", "[[self_consistency]]"]
sources: ["lilianweng_llm_powered_agents.extracted.txt", "promptingguide_prompt_engineering.extracted.txt"]
last_updated: "2026-05-15"
---

# Chain-of-Thought (CoT) Prompting

## What It Is

Chain-of-Thought (CoT) prompting is a technique introduced by Wei et al. (2022) that dramatically improves LLM performance on complex reasoning tasks by showing intermediate reasoning steps instead of jumping directly to answers. Rather than asking a model to solve a math problem in one step, CoT prompting demonstrates (or encourages) step-by-step thinking.

The technique comes in two main flavors:

1. **Standard CoT**: Provide few-shot examples that include explicit reasoning chains before the final answer
2. **Zero-Shot CoT**: Simply append "Let's think step by step" to the prompt — no examples needed

The impact is significant: on certain mathematical reasoning benchmarks, CoT improved accuracy from 18% to 57%.

## Why It Matters for AI PMs

Chain-of-Thought prompting is a fundamental lever for AI product quality and a litmus test for technical PM competence:

**Product Quality**: CoT is often the difference between an LLM feature that "sort of works" and one that reliably handles complex user requests. When building features that require multi-step reasoning (financial analysis, technical troubleshooting, complex Q&A), CoT-style system prompts are non-negotiable.

**Cost-Quality Tradeoff**: CoT increases token consumption (longer prompts/outputs) but dramatically improves accuracy. AI PMs must understand this tradeoff to make informed decisions about where to apply it — not every feature needs step-by-step reasoning.

**Debugging and Evaluation**: When an LLM feature fails, CoT outputs reveal *where* the reasoning breaks down. This transparency makes CoT invaluable for building evals and understanding model behavior.

**Interview Credibility**: Questions like "How would you improve the reliability of an LLM-powered feature?" or "What techniques would you use for complex reasoning tasks?" expect CoT as a baseline answer. Not knowing it signals gaps in technical foundation.

## Key Details / How It Works

### Standard CoT Approach

Provide few-shot examples that show the model *how* to reason:

```
Q: Roger has 5 tennis balls. He buys 2 more cans of tennis balls. 
   Each can has 3 tennis balls. How many tennis balls does he have now?
A: Roger started with 5 balls. 2 cans of 3 tennis balls each is 6 
   tennis balls. 5 + 6 = 11. The answer is 11.

Q: [Your actual question]
A:
```

The model learns to mimic the reasoning pattern.

### Zero-Shot CoT

Even simpler — just add "Let's think step by step" to your prompt. The sources provide a concrete example:

**Without CoT**: "I have 10 apples. I find 3 more. I eat 2. How many do I have?" → **Wrong answer: 11**

**With CoT**: Same question + "Let's think step by step" → Model traces through: 10 + 3 = 13, 13 - 2 = 11 → **Correct answer: 11**

### Auto-CoT

Zhang et al. (2022) automated the process: cluster questions by similarity, sample representatives, generate reasoning chains via Zero-Shot-CoT, then use those as few-shot examples. This eliminates manual chain creation while maintaining quality.

### Self-Consistency Enhancement

Sample multiple CoT reasoning paths and take a "vote" on the final answer. This pushes accuracy even higher (to ~74% on certain benchmarks) by reducing the impact of individual reasoning errors.

## Product / Interview Angle

### Common Interview Questions

1. **"How would you improve the accuracy of an LLM feature that's performing poorly on complex requests?"**
   - Expected answer: Start with CoT prompting. Show examples of step-by-step reasoning or use Zero-Shot CoT. If accuracy is still insufficient, explore [[self_consistency]] or [[tree_of_thoughts]].

2. **"What's the tradeoff between CoT and standard prompting?"**
   - Expected answer: CoT increases token usage (cost + latency) but significantly improves reasoning quality. Use it for high-stakes or complex tasks; skip it for simple classification/retrieval where single-step answers suffice.

3. **"How would you design an evaluation framework for an LLM-powered feature?"**
   - Expected answer: Include CoT outputs in your eval logging. Compare accuracy with/without CoT. Track where reasoning chains break down to identify systematic failures.

### Real-World Product Decisions

- **When to use CoT**: Financial analysis, medical reasoning, technical support, legal research — any domain where multi-step logic is required
- **When to skip CoT**: Sentiment classification, simple Q&A retrieval, content categorization — tasks where direct answers are sufficient
- **System prompt design**: Many production systems embed CoT-style instructions ("Before answering, think through the following steps...") directly into system prompts to enforce reasoning transparency

### Red Flags in Interviews

If a PM candidate discusses LLM features without mentioning CoT (or related techniques like [[react_pattern]]), it suggests they haven't engaged with the literature or built reasoning-heavy features. Conversely, fluency with CoT variants signals hands-on experience with LLM products.

## Related

- [[prompt_engineering]] — CoT is one of the most impactful prompt engineering techniques
- [[zero_shot_cot]] — The simplified "Let's think step by step" variant that requires no examples
- [[tree_of_thoughts]] — Extends CoT by exploring multiple reasoning paths simultaneously as a search tree
- [[reasoning_frameworks]] — Broader category of techniques for improving LLM reasoning beyond single-chain CoT
- [[react_pattern]] — Interleaves reasoning (CoT-style) with action execution for agentic tasks
- [[self_consistency]] — Takes multiple CoT samples and votes on the most consistent answer to boost accuracy further