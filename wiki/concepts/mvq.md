```markdown
---
title: "Minimum Viable Quality (MVQ)"
category: "concepts"
tags: ["quality", "ai_product_management", "product_development", "user_experience", "risk_management"]
related: ["[[ai_product_sense]]", "[[failure_modes]]", "[[guardrails]]", "[[user_trust]]"]
sources: ["ai_product_sense.extracted.txt"]
last_updated: "2026-05-15"
---

# Minimum Viable Quality (MVQ)

## What It Is

Minimum Viable Quality (MVQ) is the threshold quality level below which an AI product becomes unusable or untrustworthy to users. Unlike traditional software where quality can degrade gracefully, AI products often have a sharp "cliff edge" where dropping below MVQ causes catastrophic loss of user trust.

MVQ represents the minimum acceptable standard for model behavior across different scenarios. Below this threshold, users either abandon the product or—worse—lose trust in its outputs entirely. This concept is critical because AI systems don't fail predictably; they can appear confident while being completely wrong, making the quality threshold even more important to define and maintain.

## Why It Matters for AI PMs

For AI PMs, MVQ is the foundation of responsible product development. Unlike traditional products where you can "ship and iterate," launching an AI product below MVQ can permanently damage user trust—a resource that's exponentially harder to rebuild than it is to protect.

Understanding MVQ helps AI PMs:
- **Set realistic launch criteria**: Know when a product is truly ready versus when it's just working in demos
- **Prioritize guardrails**: Invest resources in preventing drops below MVQ rather than optimizing above it
- **Manage stakeholder expectations**: Explain why "90% accuracy" might not be good enough if it fails on critical use cases
- **Plan for scale**: Recognize that MVQ requirements may differ across user segments and use cases

The shift from "Is this a good product idea?" to "How will this product behave in the real world?" requires PMs to define and defend quality thresholds before building begins.

## Key Details / How It Works

**Defining MVQ in Practice**

MVQ must be defined along multiple dimensions:
- **Accuracy threshold**: The minimum acceptable correctness rate for the model
- **Failure transparency**: How clearly the system communicates uncertainty or limitations
- **Recovery capability**: How well the product handles edge cases when they occur
- **Context-specific standards**: Different MVQ levels for different use cases (critical vs. nice-to-have)

**MVQ vs. Traditional Quality Metrics**

Traditional software quality can be measured linearly—more bugs fixed equals better product. AI quality is non-linear. A customer support AI that works 95% of the time but confidently gives wrong answers the other 5% may be worse than one that works 80% but clearly flags uncertainty.

**The Real-World Test**

According to Dr. Marily Nika's work at Meta and Google, products often "work beautifully in a controlled flow . . . and then break in production because of a handful of predictable [[failure_modes]]." The MVQ threshold becomes visible when real users arrive with:
- Messy inputs that don't match training data
- Unclear intent that requires clarification
- Zero patience for confident but wrong answers
- Edge cases the team never anticipated

**Example: Customer Support Agent**

A customer support AI might demo perfectly but fail MVQ in production when users ask ambiguous questions like "Is this good?" The system faces a choice:
- Confidently answer anyway (drops below MVQ, loses trust)
- Ask clarifying questions (maintains MVQ, builds trust)
- Explicitly state limitations (stays above MVQ threshold)

## Product / Interview Angle

**In Product Development**

When defining MVQ for a new AI feature:
1. Map all [[failure_modes]] the product might encounter
2. Identify which failures would cause permanent trust loss
3. Set MVQ as the threshold above those trust-breaking failures
4. Design [[guardrails]] to prevent drops below MVQ
5. Test with "messy" real-world inputs before launch

**Interview Questions You Might Encounter**

*"How would you determine when an AI feature is ready to launch?"*
- Strong answer: Define MVQ thresholds for accuracy, failure handling, and user trust. Explain how you'd test against real-world failure modes, not just demo scenarios. Discuss the trade-off between waiting for perfection and learning from users, with MVQ as the hard floor below which you won't ship.

*"The model is 90% accurate in testing. Is that good enough?"*
- Strong answer: It depends on MVQ for the specific use case. Ask: What happens in the 10% failure cases? Are failures transparent? Do they destroy trust? For a recipe recommendation, 90% might exceed MVQ. For medical advice, 90% could be catastrophically below MVQ.

*"How do you balance speed to market with quality in AI products?"*
- Strong answer: By defining MVQ early. You can ship quickly above MVQ with clear [[guardrails]] and monitoring. You should never ship below MVQ, even under pressure, because rebuilding user trust is exponentially more expensive than delaying launch.

**Meta's "Product Sense with AI" Interview**

Meta's new PM interview explicitly tests this concept. Candidates are evaluated on "how they work with uncertainty: how they notice when the model is guessing, ask the right follow-up questions, and make clear product decisions despite imperfect information." This is MVQ thinking in action—recognizing when outputs drop below trustworthy thresholds and responding appropriately.

## Related

- [[ai_product_sense]] — MVQ is a core dimension of AI product sense, helping PMs predict how products behave in reality
- [[failure_modes]] — Understanding failure modes is essential to defining where MVQ thresholds should be set
- [[guardrails]] — Guardrails are the technical implementations that prevent products from dropping below MVQ
- [[user_trust]] — MVQ is fundamentally about protecting user trust, which is fragile and hard to rebuild once lost
```