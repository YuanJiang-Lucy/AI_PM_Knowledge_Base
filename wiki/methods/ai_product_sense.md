---
title: "AI Product Sense"
category: "concepts"
tags: ["core_skill", "model_behavior", "failure_modes", "meta_interview", "product_design", "reliability"]
related: ["[[failure_modes]]", "[[hallucination]]", "[[guardrail_design]]", "[[minimum_viable_quality]]", "[[model_behavior_prediction]]"]
sources: ["ai_product_sense.extracted.txt", "aipm_interview_us.extracted.txt", "becoming_aipm.extracted.txt"]
last_updated: "2026-05-15"
---

# AI Product Sense

## What It Is

AI Product Sense is the ability to understand how AI models behave in production, predict where they'll fail, and design reliable products that work within probabilistic system constraints. Unlike traditional product sense—which focuses on user needs and market fit—AI Product Sense requires understanding that AI systems are fundamentally uncertain, and product decisions must account for this inherent unpredictability.

This skill involves three core capabilities:
1. **Predicting model behavior** under different conditions (especially edge cases)
2. **Recognizing failure patterns** before users encounter them
3. **Designing within constraints** of what AI can and cannot reliably do

Meta recently introduced "Product Sense with AI" as a new interview format, signaling that this capability is becoming central to the PM role. Candidates are evaluated not on prompt engineering or model trivia, but on "how they work with uncertainty: how they notice when the model is guessing, ask the right follow-up questions, and make clear product decisions despite imperfect information."

## Why It Matters for AI PMs

The shift from deterministic software to probabilistic AI systems fundamentally changes product work. Traditional PM skills—understanding users, prioritizing features, driving execution—remain necessary but are no longer sufficient.

As Marily Nika observes from 10 years shipping AI products at Google and Meta: "The hardest part of AI product development comes when real users arrive with messy inputs, unclear intent, and zero patience." A feature that works beautifully in demos can "quietly lose user trust" in production because of predictable [[failure_modes]] the team didn't anticipate.

Without AI Product Sense, PMs face three critical risks:

1. **Post-launch surprises**: Discovering failure patterns only after users report them
2. **Trust erosion**: Shipping products that confidently provide wrong answers instead of asking for clarification
3. **Resource waste**: Building features that look impressive but can't maintain [[minimum_viable_quality]] at scale

Companies increasingly distinguish between PMs who understand these dynamics and those who treat AI as "just another feature." According to interview data from companies like Meta, Amazon, and Microsoft, candidates who demonstrate AI Product Sense—not just enthusiasm about AI—are the ones who advance.

## Key Details / How It Works

### The Three-Step Ritual

Marily Nika's framework for building AI Product Sense consists of a weekly practice focused on three areas:

**1. Map the failure modes (and intended behavior)**

Every AI feature has a "failure signature"—patterns it reliably falls into when conditions get messy. The fastest way to build AI Product Sense is deliberately pushing the model into these [[failure_modes]] before users do. This involves:
- Testing with ambiguous inputs ("Is this good?")
- Exploring edge cases systematically
- Documenting when the model guesses vs. when it knows

**2. Define the [[minimum_viable_quality]] (MVQ)**

Rather than aiming for perfection, identify the quality threshold below which the product loses user trust. This requires:
- Understanding which errors users tolerate vs. which break trust
- Mapping quality requirements to different use cases
- Making explicit tradeoffs between coverage and reliability

**3. Design [[guardrail_design|guardrails]] where behavior breaks**

Build safety mechanisms that activate when the model enters unreliable territory:
- Confidence thresholds that trigger fallback behaviors
- Clarifying questions when user intent is ambiguous
- Graceful degradation patterns instead of confident failures

### What "Good" Looks Like

According to Anik S. (Amazon GenAI Product Lead), top AI PMs evaluate products across concrete dimensions:
- **How the model behaves under ambiguity**
- **How users experience failures**
- **Where trust is earned or lost**
- **How costs change at scale**

They focus on "solving customer problems rather than just implementing trendy AI features" and think critically about "the right interface for AI in their products (not always a chatbot)."

### The Shift in Product Thinking

The work expands from "Is this a good product idea?" to "How will this product behave in the real world?" This requires:

- **Comfort with uncertainty**: Traditional PM metrics (conversion, retention) still matter, but AI PMs must also track model-specific metrics even when they don't directly correlate to revenue
- **Proactive failure discovery**: Running systematic tests to surface issues before launch, not reacting to user complaints
- **Managing expectations**: Designing UX that acknowledges model limitations rather than pretending they don't exist

## Product / Interview Angle

### Meta's "Product Sense with AI" Interview

Meta's new interview format tests whether candidates can:
- Work through product problems with AI assistance in real time
- Notice when models are guessing vs. providing reliable answers
- Ask effective follow-up questions despite imperfect information
- Make clear product decisions within probabilistic constraints

Candidates are **not** evaluated on:
- Clever prompts or prompt engineering tricks
- Model architecture or training trivia
- Flashy demos or surface-level enthusiasm

### Interview Preparation Strategy

To demonstrate AI Product Sense in interviews:

**Before the interview:**
- Pick 2-3 AI products you use regularly
- Run Marily's three-step ritual on them weekly
- Document specific failure modes you discover
- Prepare stories about how you'd improve reliability

**During behavioral questions:**
- Share examples of working with "models that were producing inconsistent predictions"
- Explain how you "designed the CX to manage user expectations and maintain trust"
- Describe conducting A/B tests that accounted for model uncertainty

**During product sense questions:**
- Start with the user problem (not the AI capability)
- Explicitly discuss where the model might fail
- Design guardrails as part of your initial solution
- Explain your [[minimum_viable_quality]] thinking

**Sample framing**: "A customer support agent powered by an LLM could handle 80% of queries well, but the risk is in how it handles the ambiguous 20%. I'd design the system to recognize low-confidence situations and ask clarifying questions instead of guessing. Here's how I'd measure whether users still trust the system after those interactions..."

### Common Pitfalls

According to interview data and expert coaches:

❌ **Don't**: Pitch AI features because they're trendy
✅ **Do**: Show how AI solves a specific user problem better than alternatives

❌ **Don't**: Assume the model will just work in production
✅ **Do**: Proactively map failure modes and design for them

❌ **Don't**: Treat AI products like deterministic software
✅ **Do**: Design for probabilistic behavior from day one

❌ **Don't**: Focus only on the happy path
✅ **Do**: Spend equal time on how the system behaves when uncertain

## Related

- [[failure_modes]] — The predictable patterns where AI systems break; AI Product Sense is fundamentally about anticipating and mitigating these
- [[hallucination]] — A specific failure mode where models generate plausible-sounding but incorrect information; requires guardrails to detect and manage
- [[guardrail_design]] — The practical implementation of safety mechanisms once you've identified where your model's behavior becomes unreliable
- [[minimum_viable_quality]] — The quality threshold your AI product must maintain to preserve user trust; essential for making build/ship decisions
- [[model_behavior_prediction]] — The ability to forecast how models will respond under different conditions; the foundation of strong AI Product Sense