---
title: "Fine-Tuning vs Prompting"
category: "concepts"
tags: ["machine-learning", "model-optimization", "technical-decisions", "ai-pm-fundamentals"]
related: ["[[rlhf]]", "[[prompt_engineering]]", "[[model_training]]", "[[transfer_learning]]"]
sources: ["arxiv_instructgpt_rlhf.extracted.txt", "huggingface_rag_ray.extracted.txt", "aipm_interview_us.extracted.txt"]
last_updated: "2026-05-15"
---

# Fine-Tuning vs Prompting

## What It Is

Fine-tuning and prompting represent two fundamentally different approaches to adapting pre-trained language models for specific tasks:

**Fine-tuning** involves updating the model's internal weights through additional training on task-specific data. The model learns new patterns and behaviors by adjusting its parameters based on examples of desired outputs.

**Prompting** keeps the model's weights frozen and instead engineers the input text to guide the model toward desired behaviors. This includes few-shot examples, instruction templates, and context formatting.

This isn't an either/or choice—modern AI products often use both. The InstructGPT research demonstrates this hybrid approach: OpenAI started with GPT-3, applied supervised fine-tuning (SFT) on human-written demonstrations, then used RLHF to further refine behavior, and ChatGPT still relies heavily on prompt engineering in production.

## Why It Matters for AI PMs

This tradeoff is one of the most consequential technical decisions an AI PM makes. It directly impacts:

- **Development velocity**: Prompting can be iterated in hours; fine-tuning requires days or weeks
- **Cost structure**: Fine-tuning has upfront training costs; prompting has per-request inference costs
- **Performance ceiling**: Fine-tuning can achieve task-specific excellence; prompting is limited by base model capabilities
- **Maintenance burden**: Fine-tuned models need retraining when data drifts; prompts can be updated instantly

According to the AI PM interview guide, candidates are expected to justify when to use each approach. Questions like "Given our company's goal to increase customer engagement by 30%, where would you deploy an AI solution, and how would you prove it was a better approach than a non-AI solution?" test your ability to make this exact tradeoff.

## Key Details / How Each Works

### Fine-Tuning Process

The InstructGPT paper illustrates the full fine-tuning pipeline:

**Step 1: Supervised Fine-Tuning (SFT)**
- Collect demonstration data (human labelers write ideal responses to prompts)
- Train the base model on these examples
- Result: Model learns the desired output format and style

**Step 2: Reward Model Training**
- Collect comparison data (labelers rank multiple outputs for the same prompt)
- Train a separate model to predict human preference scores
- This reward model learns what "good responses" look like

**Step 3: Reinforcement Learning (PPO)**
- Use the reward model as a scoring function
- Optimize the SFT model via Proximal Policy Optimization
- Add KL divergence penalty to prevent the model from drifting too far from the original
- Result: InstructGPT—the foundation of ChatGPT

Critical finding: A **1.3 billion parameter InstructGPT model outperformed the 175 billion parameter GPT-3** on human preference evaluations. This demonstrates that well-executed fine-tuning can beat raw scale.

### Prompting Approach

Prompting strategies include:
- **Zero-shot**: Task description only
- **Few-shot**: Task description + 2-10 examples
- **Chain-of-thought**: Prompts that guide step-by-step reasoning
- **System prompts**: Instructions that set behavior parameters

The Hugging Face RAG article shows an alternative architecture: instead of fine-tuning on all knowledge, **Retrieval Augmented Generation (RAG) uses prompting with dynamically retrieved context**. This hybrid approach "allows RAG to make use of multiple sources of knowledge—those that are baked into the model parameters and the information contained in the contextual passages."

## When to Choose Which

**Choose Fine-Tuning When:**
- You have high-quality labeled data (InstructGPT used ~13k training examples)
- Task performance is critical and justifies training costs
- Behavior needs to be consistent across all queries
- You need to reduce inference latency (smaller fine-tuned models can outperform larger prompted ones)
- The task requires specialized knowledge not in the base model

**Choose Prompting When:**
- You need rapid iteration and experimentation
- Labeled data is scarce or expensive to collect
- Requirements change frequently
- You can tolerate slightly lower task-specific performance
- The base model already has the needed capabilities

**Hybrid Approach (Often Best):**
- Fine-tune for general behavior alignment (like InstructGPT's RLHF)
- Use prompting for task-specific customization
- Employ RAG-style retrieval to inject dynamic context without retraining

## Product / Interview Angle

### Common Interview Questions

**"Imagine the model you launched is underperforming—how do you triage and prioritize next steps?"**

Strong answer framework:
1. Diagnose whether it's a data problem (need fine-tuning) or a guidance problem (need better prompts)
2. Check if quick prompt iterations can close the gap
3. If not, estimate ROI of fine-tuning: cost of data collection + training vs. expected performance improvement
4. Consider intermediate solutions like RAG or few-shot prompting before committing to fine-tuning

**"How do you utilize AI capabilities to help product discovery and user retention?"**

Demonstrate understanding that:
- Prompting enables fast A/B testing of different AI behaviors
- Fine-tuning allows you to embed brand voice and company-specific knowledge
- The choice affects how quickly you can respond to user feedback

**"Tell me about a time when you had to work with models that were producing inconsistent predictions."**

Frame your answer around the fine-tuning vs. prompting decision:
- Inconsistency across similar queries → prompting issue (need better examples/instructions)
- Inconsistency over time → model drift issue (need retraining/fine-tuning)
- Inconsistency in edge cases → may need fine-tuning on those specific scenarios

### Red Flags to Avoid

- Assuming fine-tuning is always better because it's "more advanced"
- Ignoring the cost/benefit analysis (training compute, labeling costs, maintenance burden)
- Not considering hybrid approaches
- Failing to mention evaluation metrics that would inform the decision

## Related

- [[rlhf]] — The reinforcement learning technique used in InstructGPT's fine-tuning process; exemplifies how fine-tuning can dramatically improve model alignment
- [[prompt_engineering]] — The art of designing inputs to guide model behavior without fine-tuning; the alternative approach when training isn't feasible
- [[model_training]] — The broader category of techniques for teaching models; fine-tuning is a specific form of training on pre-trained models
- [[transfer_learning]] — The foundation for why fine-tuning works; pre-trained models already have general knowledge that can be adapted to specific tasks