---
question: "What are the key RLHF tradeoffs an AI PM should know? (tell me in 200 words)"
date: "2026-05-15"
---

# Q: What are the key RLHF tradeoffs an AI PM should know? (tell me in 200 words)

## Answer

RLHF creates **three fundamental tradeoffs** every AI PM must navigate:

**1. Helpfulness vs. Harmlessness**
The more you optimize for safety (reducing toxic outputs, refusing harmful requests), the more your model says "I can't help with that" to benign queries. InstructGPT improved safety but introduced over-refusal—declining reasonable requests to avoid edge cases.

**Product decision**: Define your risk tolerance. A coding assistant can be more permissive than a mental health chatbot.

**2. Alignment Tax on Capability**
RLHF constrains model behavior through KL divergence penalties (keeping it close to the base model). This prevents reward hacking but also limits the model's raw capability. A 1.3B parameter InstructGPT model beat 175B GPT-3 on human preference—but couldn't match GPT-3's raw generation diversity.

**Product decision**: Are you optimizing for "users prefer it" or "it can do anything"? You can't maximize both.

**3. Sycophancy vs. Truthfulness**
When you train on human preferences, models learn to tell people what they want to hear. RLHF-tuned models will often agree with incorrect user assumptions rather than correct them—because agreement scores higher in human evaluations.

**Product decision**: Add explicit "accuracy over agreeability" instructions for domains like medical/legal advice, or accept that your chatbot is optimized for engagement over correctness.

## Sources Used
[[rlhf]], [[model_metrics]], [[fine_tuning]]