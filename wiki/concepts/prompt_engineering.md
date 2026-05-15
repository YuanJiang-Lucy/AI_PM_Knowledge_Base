---
title: "Prompt Engineering"
category: "concepts"
tags: ["llm", "ai_fundamentals", "product_quality", "cost_optimization", "interview_prep"]
related: ["[[chain_of_thought]]", "[[few_shot_learning]]", "[[zero_shot_prompting]]", "[[self_consistency]]", "[[langchain]]", "[[rag]]", "[[ai_product_sense]]", "[[llm_evaluation]]"]
sources: ["promptingguide_prompt_engineering.extracted.txt", "ai_product_sense.extracted.txt", "aipm_interview_us.extracted.txt"]
last_updated: "2026-05-15"
---

# Prompt Engineering

## What It Is

Prompt engineering is the practice of designing and refining inputs (prompts) to large language models to obtain desired outputs. It's the critical interface between human intent and AI capability—determining what instructions, context, examples, and format will produce high-quality, reliable, and cost-effective results.

A well-structured prompt typically includes:
- **Clear instructions or questions** ("Summarize," "Classify," "Explain")
- **Contextual information** that grounds the model
- **Input data** to be processed
- **Examples** (for few-shot learning) when needed

Prompt engineering isn't just about clever tricks—it's a systematic approach to quality control, cost management, and user experience optimization in AI products.

## Why It Matters for AI PMs

Prompt engineering is **not optional knowledge** for AI PMs—it's a core competency tested directly in interviews and essential for day-to-day product decisions:

**Product Quality**: System prompts define your product's behavior, tone, and safety guardrails. Poor prompting leads to inconsistent outputs, hallucinations, and broken user experiences.

**Cost Optimization**: Efficient prompts reduce token consumption, lowering API costs at scale. A prompt that uses 500 tokens vs. 50 can mean 10x cost differences across millions of requests.

**Evaluation & Testing**: Understanding techniques like [[chain_of_thought]] and [[self_consistency]] enables you to design better evaluation frameworks for LLM-powered features—you need to know *what good looks like* before you can measure it.

**Agent Design**: Modern agentic products (think ReAct patterns, tool use, multi-step reasoning) are built on advanced prompting techniques. You can't design a capable AI agent without understanding these building blocks.

**Interview Readiness**: Meta's new "Product Sense with AI" interview explicitly tests how candidates work with models through prompting. Expect questions like: "How would you improve the quality of LLM outputs for this use case?"

## Key Techniques Every AI PM Should Know

### Zero-Shot Prompting
Direct requests without examples: "Classify this email as spam or not spam." Works when the model has sufficient training knowledge. Fast and cheap, but less reliable for complex tasks.

### Few-Shot Prompting
Provide 2-5 examples to demonstrate the desired behavior through in-context learning. Research shows that **both label space and format consistency matter**—even random labels outperform zero examples if the format matches. Works well at scale but struggles with complex reasoning (e.g., multi-step math).

### Chain-of-Thought (CoT)
Show intermediate reasoning steps to improve complex problem-solving. Wei et al. (2022) demonstrated accuracy improvements from 18% → 57% on reasoning benchmarks by including explicit reasoning chains in prompts.

**Zero-Shot CoT**: Simply add "Let's think step by step" to trigger step-by-step reasoning without providing examples—a remarkably effective trick for many tasks.

**Auto-CoT**: Automated approach that clusters questions, samples representatives, and generates reasoning chains via Zero-Shot-CoT—eliminating manual example creation.

### Self-Consistency
Generate multiple reasoning paths (sample different outputs) and take a vote on the final answer. Boosts accuracy significantly (e.g., ~74% vs. lower single-chain performance) by reducing sensitivity to individual reasoning errors.

### Tree of Thoughts (ToT)
Explore multiple reasoning paths simultaneously as a search tree, allowing backtracking when a path fails. Outperforms linear approaches for creative and complex tasks requiring exploration.

### ReAct Pattern
Alternate between **Reasoning** ("Think"), **Acting** (calling tools/APIs), and **Observation** (processing results). The pattern: Thought → Action → Observation → Thought. Essential for building reliable agentic systems. See [[langchain]] for implementation frameworks.

### Reflexion
Agents improve through memory of prior failures—verbal reinforcement learning without model weight updates. Critical for products that need to learn from user corrections over time.

## General Design Principles

**Start Simple, Iterate**: Begin with basic prompts and enhance based on results. Break complex tasks into smaller subtasks.

**Be Specific and Descriptive**: "Use 2-3 sentences to explain prompt engineering to a high school student" outperforms vague instructions. But beware: *irrelevant* detail can harm performance—be relevant, not just verbose.

**Frame Positively**: Describe what the model *should* do, not what it *shouldn't*. "DO NOT ASK FOR INTERESTS" underperforms clear positive instructions.

**Use Separators**: Markers like `###` or `---` help distinguish instructions from content, reducing prompt injection risks and improving parsing.

**Place Instructions First**: Models perform better when key instructions appear at the beginning of the prompt.

## Product & Interview Angles

### For Product Design
When designing AI features, ask:
- **What's the minimum viable quality (MVQ)?** What level of accuracy/consistency is acceptable for this use case?
- **What are the failure modes?** Where will prompts break with messy real-world inputs? (See [[ai_product_sense]] for systematic testing approaches)
- **How do we handle ambiguity?** Should the model ask clarifying questions or make assumptions? This requires explicit prompt design.
- **What's the cost-quality tradeoff?** Longer, more detailed prompts improve quality but increase token costs—where's the sweet spot?

### Sample Interview Questions
1. **"Design a prompt system for a customer support chatbot. How would you handle ambiguous user questions?"**
   - Frame: Discuss clarification strategies, escalation paths, and when to admit uncertainty vs. make assumptions

2. **"You're seeing inconsistent outputs from your LLM feature. Walk me through your debugging process."**
   - Frame: Temperature settings, prompt clarity, few-shot examples quality, evaluation metrics, [[llm_evaluation]] strategies

3. **"How would you reduce API costs for an LLM-powered feature without sacrificing quality?"**
   - Frame: Prompt optimization (remove fluff), caching common queries, [[few_shot_learning]] efficiency, model selection

4. **"What's your approach to testing prompts before launch?"**
   - Frame: Edge case generation, adversarial testing, [[self_consistency]] checks, human eval protocols (see Marily Nika's weekly ritual)

### Advanced Interview Topics
- **Tool Use**: How would you design prompts for a model that needs to call external APIs? (ReAct patterns)
- **Guardrails**: Where do prompts stop working? How do you design fallbacks?
- **Multimodal**: How does prompting change when images are involved?

## Frameworks & Tools

- **LangChain**: Python/JavaScript library for chaining prompts and LLM calls—essential for building production systems
- **LlamaIndex**: Data integration for [[rag]] workflows
- **Guidance** (Microsoft): Templating library with logical control flow
- **OpenAI Evals**: Open-source library for evaluating task performance

## Related
- [[chain_of_thought]] — Technique for eliciting step-by-step reasoning to improve complex problem-solving
- [[few_shot_learning]] — Providing examples in prompts to guide model behavior through in-context learning
- [[zero_shot_prompting]] — Direct task execution without examples, relying on model's base knowledge
- [[self_consistency]] — Sampling multiple reasoning paths and voting for robustness
- [[langchain]] — Framework for building production prompt chains and agentic workflows
- [[ai_product_sense]] — The broader skill of understanding model behavior and designing around limitations
- [[llm_evaluation]] — Methods for measuring and improving LLM output quality systematically
- [[rag]] — Retrieval-augmented generation, where prompts are enriched with external knowledge