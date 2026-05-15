---
title: "Zero-Shot vs Few-Shot Prompting"
category: "methods"
tags: ["prompt_engineering", "in_context_learning", "model_capabilities", "LLM"]
related: ["[[prompt_engineering]]", "[[in_context_learning]]", "[[chain_of_thought]]", "[[fine_tuning_vs_prompting]]"]
sources: ["promptingguide_prompt_engineering.extracted.txt", "lilianweng_llm_powered_agents.extracted.txt"]
last_updated: "2026-05-15"
---

# Zero-Shot vs Few-Shot Prompting

## What It Is

Zero-shot and few-shot prompting represent two fundamental strategies for instructing large language models without modifying the model's weights:

**Zero-Shot Prompting**: Direct requests with instructions but no examples. The model relies entirely on its pre-trained knowledge to perform the task.

**Few-Shot Prompting**: Providing 1-N demonstration examples before the actual request, enabling the model to learn the pattern through in-context learning.

Both techniques leverage the model's existing capabilities rather than requiring expensive fine-tuning or retraining processes.

## Why It Matters for AI PMs

These prompting strategies are essential product levers that directly impact:

**Cost-Performance Trade-offs**: Few-shot prompting increases token usage (examples in every request) but can dramatically improve accuracy. PMs must decide when the quality improvement justifies the cost.

**Time-to-Market**: Zero-shot approaches enable rapid prototyping and deployment without collecting training datasets or fine-tuning cycles.

**Product Behavior Control**: The choice between zero-shot and few-shot determines how much you're "teaching" the model per request versus relying on base capabilities — critical for consistency and quality control.

**System Design**: As noted in autonomous agent research, zero-shot techniques like "Let's think step by step" underpin planning and reasoning components without requiring example databases.

## Key Details / How It Works

### Zero-Shot Prompting

The simplest approach: clearly state what you want.

**Example**: "Classify the sentiment of this text as positive, negative, or neutral."

**When It Works Well**: Tasks where the model has strong pre-trained knowledge (sentiment analysis, translation, summarization) and the instruction is unambiguous.

**Limitations**: Struggles with complex reasoning tasks requiring multiple steps, domain-specific knowledge, or novel formats the model hasn't encountered during training.

### Few-Shot Prompting

Provide demonstrations that show the model the pattern you want.

**Critical Success Factors** (Brown et al., 2020):
- **Label space consistency**: Examples must represent all possible output classes
- **Input distribution**: Demonstrations should reflect the diversity of real queries
- **Format consistency**: Even with random labels, maintaining format structure outperforms no examples at all
- **Model scale**: Effectiveness increases significantly with larger models

**Example Structure**:
```
Q: What's the sentiment? "I love this product!"
A: Positive

Q: What's the sentiment? "This is terrible quality."
A: Negative

Q: What's the sentiment? "It arrived on time."
A: [Model completes]
```

### Advanced Zero-Shot: Zero-Shot CoT

Adding "Let's think step by step" to zero-shot prompts triggers step-by-step reasoning without providing examples.

**Concrete Result**: In one benchmark, a simple counting task produced incorrect answer (11 apples) → correct answer (10 apples) simply by adding this phrase, causing the model to trace its logic explicitly.

This technique bridges zero-shot and few-shot performance on reasoning tasks without the token overhead of examples.

## Product / Interview Angle

### Design Questions You'll Face

**"Our LLM feature has 60% accuracy. How would you improve it?"**
- Start with few-shot prompting before considering fine-tuning
- Test if zero-shot CoT improves reasoning tasks
- Measure if the accuracy gain justifies 3-5x token cost increase

**"When should we use few-shot vs fine-tuning?"**
- Few-shot: Rapid iteration, task diversity, small example sets (< 100)
- Fine-tuning: Consistent high-volume use case, domain adaptation, cost optimization at scale

**"How would you design a prompt strategy for a new feature?"**
1. Start zero-shot to establish baseline capability
2. Add few-shot examples if quality insufficient
3. Test zero-shot CoT for reasoning-heavy tasks
4. Measure cost/quality trade-off before scaling

### Common Interview Scenarios

- **Cost optimization**: "Each few-shot example adds 200 tokens. We have 1M requests/day. Should we fine-tune instead?" (Answer: Calculate break-even point)
- **Quality debugging**: "Few-shot prompts work in testing but fail in production" (Answer: Check input distribution mismatch between examples and real queries)
- **Agent design**: "How would you build a reasoning agent?" (Answer: Zero-shot CoT or ReAct pattern that chains reasoning without example databases)

### Red Flags in Interviews

- Not knowing that few-shot requires sufficient model scale
- Assuming few-shot always beats zero-shot (it doesn't for simple tasks)
- Ignoring the token cost implications of examples in every request
- Not mentioning zero-shot CoT as a middle-ground solution

## Related

- [[prompt_engineering]] — the broader discipline encompassing these techniques plus system prompts, chain-of-thought, and advanced patterns
- [[in_context_learning]] — the underlying mechanism enabling few-shot prompting without weight updates
- [[chain_of_thought]] — advanced prompting that shows reasoning steps, building on few-shot foundations
- [[fine_tuning_vs_prompting]] — when to move beyond prompting strategies to actual model weight updates