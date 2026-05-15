---
title: "Hallucination and Failure Modes"
category: "concepts"
tags: ["model_behavior", "trust", "product_quality", "risk_management", "ai_limitations"]
related: ["[[ai_product_sense]]", "[[guardrails]]", "[[model_behavior]]", "[[trust_in_ai]]", "[[semantic_fragility]]", "[[minimum_viable_quality]]"]
sources: ["ai_product_sense.extracted.txt", "chatgpt_2022_2025.extracted.txt", "humane_ai_pin_review.extracted.txt"]
last_updated: "2026-05-15"
---

# Hallucination and Failure Modes

## What It Is

Hallucination occurs when AI models generate plausible-sounding but factually incorrect information with complete confidence. Failure modes are the predictable patterns of breakdowns that occur when AI systems encounter messy, ambiguous, or edge-case inputs from real users.

Unlike traditional software bugs that either work or crash, AI systems fail gracefully—they keep running but produce wrong results. A customer support chatbot might confidently answer "Is this good?" without asking for clarification. A conversational AI might invent sources, statistics, or entire concepts that sound authoritative but don't exist. The model doesn't know it's wrong; it's pattern-matching and filling gaps in ways that seem coherent but aren't grounded in truth.

As Marily Nika describes: "the AI works beautifully in a controlled flow . . . and then it breaks in production because of a handful of predictable failure modes." The uncomfortable pattern repeats across teams: demos shine, but real users arrive "with messy inputs, unclear intent, and zero patience."

## Why It Matters for AI PMs

Understanding hallucinations and failure modes is now a **core competency** for AI product management—so critical that Meta added a new interview specifically focused on it in 2025. Called "Product Sense with AI," candidates are evaluated on "how they work with uncertainty: how they notice when the model is guessing, ask the right follow-up questions, and make clear product decisions despite imperfect information."

For AI PMs, this represents a fundamental shift from traditional PM work:

1. **Pre-launch risk assessment**: You must map failure modes *before* users discover them, not debug after complaints roll in
2. **Trust management**: Hallucinations don't just create bad outputs—they erode user trust in ways that can be impossible to recover from
3. **Product scoping**: You need to know which use cases are model-appropriate and which will reliably fail
4. **Quality definition**: Unlike binary pass/fail testing, you must define [[minimum_viable_quality]] for probabilistic outputs

From ChatGPT's launch, users discovered it "can be supremely confident and supremely wrong at the same time." By early 2023, educators were catching students submitting AI-generated essays full of made-up citations. The Humane AI Pin review documented how the device "doesn't do well enough" at basic tasks—not because of a fixable bug, but because the underlying models hit their limits unpredictably.

The cost of ignoring these failure modes? Products that look impressive in demos but "quietly lose user trust" in production, as Nika warns.

## Key Details / How Hallucinations Work

**Common failure patterns that AI PMs must map:**

1. **Confident fabrication**: Models generate detailed but false information (fake statistics, invented sources, non-existent facts)
2. **Ambiguity handling**: Instead of asking clarifying questions, models guess at user intent and answer the wrong question
3. **Context collapse**: Long conversations or complex instructions cause models to "forget" earlier context or contradict themselves
4. **Edge case brittleness**: Inputs that are slightly outside training distributions produce wildly incorrect outputs
5. **Semantic fragility**: Small changes in phrasing dramatically alter responses (see [[semantic_fragility]])

**Why they happen:**

- Language models are fundamentally **prediction engines**, not knowledge databases—they generate the statistically most likely next token, not verified truth
- Models are trained on patterns, not facts, so they'll confidently complete patterns even when the completion is nonsense
- There's no internal "confidence score" users can see—the model presents hallucinations with the same fluency as accurate information

**Real-world examples from sources:**

- **Customer support**: A bot confidently answers underspecified questions like "Is this good?" instead of requesting clarification
- **Education**: Students submitted ChatGPT essays with completely fabricated academic sources that looked real
- **Humane AI Pin**: Basic requests failed inconsistently—the device was "so totally broken in so many unacceptable ways" despite working in controlled demos

## Product / Interview Angle

**Nika's three-step framework for building AI product sense (interview-ready approach):**

1. **Map the failure modes** (and intended behavior)
   - Run weekly rituals deliberately pushing the model into edge cases
   - Document the "failure signature: the pattern of breakdowns it reliably falls into when the world gets messy"
   - Test with ambiguous inputs, unclear intent, messy real-world data

2. **Define [[minimum_viable_quality]] (MVQ)**
   - Set thresholds for acceptable failure rates
   - Determine which errors are recoverable vs. trust-breaking
   - Establish when to show confidence vs. uncertainty to users

3. **Design [[guardrails]] where behavior breaks**
   - Implement checks before outputs reach users
   - Build fallback experiences for known failure cases
   - Create transparent user communication about AI limitations

**Sample interview questions you should be ready to answer:**

- *"How would you prevent a customer service chatbot from hallucinating return policies?"*
  - Framework: Map failure mode (fabricating policy details) → Define MVQ (must never contradict actual policy) → Design guardrail (retrieve-then-generate architecture with policy database lookup)

- *"ChatGPT confidently made up academic sources. How would you have caught this pre-launch?"*
  - Framework: Red-team with prompts requesting citations → Set MVQ for citation accuracy → Implement guardrails (fact-checking pipeline, explicit "I cannot verify this source" disclosures)

- *"Your AI assistant gave wrong medical advice. Walk me through your post-incident plan."*
  - Framework: Immediate harm mitigation → Root cause analysis of failure mode → Systemic guardrail updates → User communication strategy → Long-term trust rebuilding

**Meta interview insight**: You'll be asked to work through a product problem with AI in real-time. They're not evaluating "clever prompts" or "model trivia"—they're assessing whether you can:
- Spot when the model is guessing vs. knowing
- Ask diagnostic follow-up questions to test boundaries
- Make clear product decisions despite model uncertainty
- Articulate tradeoffs between capability and reliability

## Related

- [[ai_product_sense]] — The broader skill of understanding what models can/can't do; hallucination mapping is the core practice that builds this sense
- [[guardrails]] — The systematic controls you design once you've mapped where hallucinations occur
- [[minimum_viable_quality]] — The quality threshold you define to determine which hallucinations are acceptable vs. product-breaking
- [[model_behavior]] — The larger category of how AI systems respond to inputs; hallucinations are one critical behavior pattern to master
- [[trust_in_ai]] — What gets destroyed when users encounter confident hallucinations; the ultimate product risk
- [[semantic_fragility]] — How small input changes produce wildly different outputs; closely related to why failure modes are hard to predict