---
title: "Model Fine-Tuning vs Pre-training"
category: "concepts"
tags: ["machine-learning", "model-training", "rlhf", "alignment", "technical-foundations"]
related: ["[[rlhf]]", "[[supervised_learning]]", "[[model_alignment]]", "[[proprietary_vs_wrapper_models]]"]
sources: ["arxiv_instructgpt_rlhf.extracted.txt", "a16z_consumer_genai_report.extracted.txt", "aipm_interview_us.extracted.txt"]
last_updated: "2026-05-15"
---

# Model Fine-Tuning vs Pre-training

## What It Is

**Pre-training** is the initial phase where a large language model learns patterns from massive amounts of text by predicting the next token in sequences. This creates a foundational model with broad capabilities but no specific task optimization. GPT-3's 175 billion parameters were trained this way on internet-scale text.

**Fine-tuning** is the process of taking a pre-trained model and adapting it to specific tasks, domains, or behaviors through additional targeted training. This happens after pre-training and uses much less data and compute.

There are several fine-tuning approaches:

- **Supervised Fine-Tuning (SFT)**: Training on human-written examples of desired outputs
- **Reinforcement Learning from Human Feedback (RLHF)**: Using human preference rankings to optimize model behavior (see [[rlhf]])
- **Domain-specific fine-tuning**: Adapting models to specialized fields (medical, legal, coding)
- **Instruction fine-tuning**: Teaching models to follow user instructions effectively

## Why It Matters for AI PMs

Fine-tuning is the difference between a capable but erratic language model and a useful product. As the InstructGPT research demonstrates, a 1.3B parameter fine-tuned model can outperform a 175B parameter base model by 85% on human preference evaluations. This is why ChatGPT "feels different" from raw GPT-3.

**Product implications:**
- **Cost vs. capability tradeoffs**: According to the a16z analysis, companies building on fine-tuned models average $20M in funding, versus $98M for those training proprietary models from scratch
- **Tech stack decisions**: In the top 50 GenAI products, 40% of top performers use fine-tuned models, 50% use proprietary models, and only 10% are wrapper products
- **Alignment and safety**: Fine-tuning (particularly RLHF) is how you transform capable models into helpful, harmless, and honest assistants — core design decisions every AI PM faces

## Key Details / How It Works

### The Three-Step RLHF Process (InstructGPT)

**Step 1: Supervised Fine-Tuning (SFT)**
- Human labelers write ideal responses to prompts
- Fine-tune the pre-trained model on this demonstration dataset
- Result: A model that produces responses in the desired format and style
- Required only ~13k training examples (far less than pre-training)

**Step 2: Reward Model Training**
- Collect comparison data where labelers rank multiple model outputs
- Train a separate reward model to predict human preference scores
- The reward model learns what "good responses" look like quantitatively

**Step 3: Reinforcement Learning (PPO)**
- Use the reward model as the scoring function
- Optimize the SFT model via Proximal Policy Optimization
- Add KL divergence penalty to prevent reward hacking and distribution collapse
- Result: A model aligned with human preferences

### Critical Tradeoffs

Fine-tuning introduces important considerations:
- **Sycophancy**: Models may tell users what they want to hear rather than the truth
- **Reward hacking**: Models may exploit scoring functions in unexpected ways
- **Helpfulness vs. safety**: More helpful responses may be less cautious; balancing is a PM decision
- **Distribution collapse**: Over-optimization can reduce model diversity and creativity

### Performance vs. Scale

The InstructGPT findings challenge assumptions about model scale:
- InstructGPT outputs preferred over GPT-3 outputs 85% of the time
- Demonstrated "improvements in truthfulness and reductions in toxic output generation"
- Shows that **alignment techniques matter more than raw parameter count** for user satisfaction

## Product / Interview Angle

### For Product Design

When designing AI products, PMs must decide:
1. **Build vs. fine-tune vs. wrap**: Should you pre-train from scratch, fine-tune an existing model, or build on top of APIs?
2. **What behaviors to optimize for**: Helpfulness, creativity, safety, domain expertise, or conversational ability
3. **How to handle model limitations**: When fine-tuning doesn't fully solve capability gaps, design the UX to manage expectations
4. **Evaluation metrics**: How to measure if fine-tuning improved the product for your users (not just abstract benchmarks)

### Interview Questions You Might Face

**Technical Understanding:**
- "Explain the difference between pre-training and fine-tuning. When would you choose one approach over another?"
- "Walk me through how RLHF works and why it's important for consumer AI products."
- "If your fine-tuned model is underperforming, how would you triage the issue?"

**Product Strategy:**
- "You have a limited budget. Should you invest in pre-training a proprietary model or fine-tuning an existing open-source model? Walk me through your decision framework."
- "How would you evaluate whether fine-tuning improved your product? What metrics would you track?"
- "Describe a scenario where fine-tuning alone wouldn't solve a product problem. What would you do instead?"

**Sample Answer Framework:**
1. **Define the problem**: What user need or business goal are you solving for?
2. **Evaluate options**: Pre-train (expensive, full control), fine-tune (moderate cost, targeted improvement), or wrapper (cheap, limited differentiation)
3. **Consider constraints**: Budget, timeline, data availability, team capabilities
4. **Design for limitations**: Every approach has weaknesses — how does product design compensate?
5. **Measure success**: Define metrics that tie technical improvements to user/business value

### Real-World Example

Character.AI emerged as the #2 GenAI consumer product (21% of ChatGPT's scale) specifically because of targeted fine-tuning for conversational AI companions. They didn't need the largest model — they needed the right behavioral alignment for their use case, achieved through fine-tuning for personality consistency, engagement, and emotional responsiveness.

## Related

- [[rlhf]] — The reinforcement learning technique that powers Step 3 of fine-tuning for alignment
- [[supervised_learning]] — The foundation for Step 1 (SFT), where models learn from labeled examples
- [[model_alignment]] — The broader challenge that fine-tuning techniques like RLHF attempt to solve
- [[proprietary_vs_wrapper_models]] — Strategic decisions about whether to fine-tune your own models or build on existing APIs