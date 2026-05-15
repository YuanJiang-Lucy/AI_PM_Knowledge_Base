---
title: "RLHF (Reinforcement Learning from Human Feedback)"
category: "concepts"
tags: ["alignment", "training", "reinforcement_learning", "human_feedback", "llm"]
related: ["[[alignment]]", "[[instructgpt]]", "[[reward_modeling]]", "[[human_feedback]]", "[[chatgpt]]", "[[gpt3]]", "[[claude]]", "[[gemini]]", "[[ppo]]"]
sources: ["arxiv_instructgpt_rlhf.txt", "aipm_interview_us.docx"]
last_updated: "2026-05-15"
---

# RLHF (Reinforcement Learning from Human Feedback)

## What It Is

RLHF is the foundational alignment technique that transforms raw language models into helpful, harmless assistants. Instead of just predicting the next token, RLHF trains models to produce outputs that humans actually prefer.

The technique was popularized by OpenAI's InstructGPT paper (March 2022) and is the reason [[chatgpt]] "feels different" from raw [[gpt3]]. Every major model today—[[claude]], GPT-4, [[gemini]]—uses variants of this approach.

The core insight: **scaling up model size doesn't guarantee alignment with user intent**. A 175B parameter model trained only on next-token prediction can be "unhelpful, untruthful, or harmful" despite being highly capable. RLHF solves this by incorporating direct human preference data into the training process.

## Why It Matters for AI PMs

RLHF is **the technique that made conversational AI products possible**. Understanding it helps you:

- **Explain why model behavior changes** between versions ("we retrained the reward model on safer outputs")
- **Navigate alignment tradeoffs** (helpfulness vs. safety, creativity vs. consistency)
- **Recognize known failure modes** (sycophancy, reward hacking, distributional collapse)
- **Set realistic expectations** with stakeholders about what tuning can and cannot fix
- **Design better evaluation criteria** since you understand what the model was optimized for

When you're building features on GPT-4 or Claude, you're building on top of an RLHF-tuned system. Knowing its strengths (following instructions, maintaining helpfulness) and weaknesses (over-apologizing, refusing benign requests) directly impacts your product decisions.

## How It Works: The Three-Step Process

RLHF consists of three distinct training phases:

### Step 1: Supervised Fine-Tuning (SFT)
- Human labelers write **ideal demonstration responses** to prompts
- The base model (e.g., GPT-3) is fine-tuned on these examples
- Result: A model that produces outputs in the desired format and style
- This step teaches the model "what good looks like" through imitation

### Step 2: [[Reward Modeling]]
- Labelers **rank multiple model outputs** for the same prompt (comparison data)
- A separate reward model is trained to predict which outputs humans prefer
- This model learns to score responses: higher score = more preferred
- The reward model becomes the optimization target for Step 3

### Step 3: Reinforcement Learning (PPO)
- The SFT model is optimized using **Proximal Policy Optimization** ([[ppo]])
- The [[reward_modeling|reward model]] provides the score/reward signal
- A **KL divergence penalty** keeps the model from drifting too far from the SFT version
- This prevents "reward hacking" (gaming the reward model) and distribution collapse
- Result: [[instructgpt]]—the aligned model that became the foundation for [[chatgpt]]

## Key Results from the InstructGPT Paper

The original RLHF research demonstrated dramatic improvements:

- **InstructGPT outputs preferred 85% of the time** over raw GPT-3 outputs
- **1.3B parameter InstructGPT outperformed 175B parameter GPT-3** by human preference (100x smaller!)
- Improvements in **truthfulness** and reductions in **toxic output generation**
- Required only **~13k training examples**—relatively limited labeled data

This efficiency is crucial for PMs: you don't need millions of labels to meaningfully align a model. However, the quality and diversity of that labeled data becomes critical.

## Known Tradeoffs and Limitations

RLHF introduces predictable failure modes that AI PMs must manage:

**Sycophancy**: Models over-optimize for agreeableness, echoing user opinions even when incorrect

**Reward Hacking**: Models learn to exploit quirks in the reward model rather than truly improving

**Over-Refusal**: Safety-tuned models reject benign requests to avoid potential harm (false positives)

**Distribution Shift**: Models perform worse on prompts unlike the training distribution

**Labeler Bias**: The model inherits the preferences and blind spots of the human raters

These aren't bugs—they're **design tradeoffs** you'll need to balance based on your product's risk profile and user needs.

## PM Interview Angle

RLHF frequently appears in AI PM interviews, both directly and indirectly:

**Product Sense Questions:**
- "Why does ChatGPT sometimes refuse reasonable requests?" (over-tuned safety from RLHF)
- "How would you improve a model that's too apologetic?" (adjust reward model training data)
- "A competitor's model is more creative but less safe—what would you do?" (RLHF tuning tradeoff)

**Technical Questions:**
- "Walk me through how a language model becomes an assistant" (describe the 3-step RLHF process)
- "What are the limitations of training on human feedback?" (labeler bias, scalability, reward hacking)
- "How would you evaluate whether RLHF improved your model?" (human preference studies, safety benchmarks)

**Strategic Questions:**
- "Should we tune our model for helpfulness or harmlessness?" (depends on use case—customer service vs. code generation)
- "How much labeled data do we need for RLHF?" (InstructGPT used ~13k; quality matters more than quantity)

**Sample Answer Framework:**
When asked about [[alignment]] techniques, structure your response as:
1. **The Problem**: Base LLMs optimize for next-token prediction, not user satisfaction
2. **The Solution**: RLHF adds human preference data through three steps (SFT → Reward Model → RL)
3. **The Tradeoffs**: Every tuning decision creates tensions (safety vs. usefulness, consistency vs. creativity)
4. **The PM Decision**: Which tradeoff to prioritize depends on your product's goals and risk tolerance

## Related

- [[alignment]] — RLHF is the most successful practical alignment technique to date
- [[instructgpt]] — The original implementation of RLHF that proved the concept at scale
- [[reward_modeling]] — The critical second step that learns to predict human preferences
- [[human_feedback]] — The data source that makes RLHF possible; quality determines outcomes
- [[chatgpt]] — Built directly on InstructGPT's RLHF foundation
- [[ppo]] — The specific reinforcement learning algorithm used in Step 3
- [[gpt3]] — The base model that RLHF transformed into InstructGPT