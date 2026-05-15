---
title: "0-to-1 Product Development"
category: "concepts"
tags: ["product_development", "startup", "innovation", "ambiguity", "mvp"]
related: ["[[product_roadmap]]", "[[mvp]]", "[[product_market_fit]]", "[[execution_strategy]]"]
sources: ["AI PM JD.extracted.txt", "cursor_growth_story.extracted.txt"]
last_updated: "2026-05-15"
---

# 0-to-1 Product Development

## What It Is

0-to-1 product development refers to building entirely new products from initial conception through to market launch. The term distinguishes this work from "1-to-N" iteration—improving, scaling, or extending existing products. 0-to-1 requires navigating fundamental uncertainty about what to build, for whom, and how to validate product-market fit before significant resources are committed.

This phase involves moving from ideation to execution with minimal existing infrastructure, proven playbooks, or customer feedback loops. As Google's PM I job description explicitly states, they seek candidates with "experience taking technical products from conception to launch (e.g., ideation to execution, end-to-end, 0 to 1, etc.)."

## Why It Matters for AI PMs

0-to-1 development is particularly critical in AI product management because the field is still nascent and rapidly evolving. Many AI applications are first-of-their-kind implementations that require building both the product *and* the mental models users need to understand it.

The Cursor case study demonstrates this perfectly: the founding team didn't optimize an existing code editor—they made a fundamental architectural decision to fork VS Code and rebuild it with AI embedded *inside* rather than layered on top. This required comfort with deep technical ambiguity, architectural choices without precedent, and the discipline to validate assumptions quickly.

For AI PMs specifically, 0-to-1 work means:
- **Defining entirely new user workflows** around AI capabilities that didn't exist before
- **Building custom models** when foundation models won't suffice (like Cursor's workflow-specific models)
- **Establishing new product categories** where market education is part of the launch
- **Navigating technical uncertainty** about which AI approaches will actually work at scale

## Key Details / How It Works

**Strategic Architecture Decisions**

Cursor's first 0-to-1 decision demonstrates the strategic nature of this work: they chose to *fork* VS Code rather than build from scratch or create a plugin. This single choice gave them:
- Instant muscle memory for millions of developers
- A mature, production-grade foundation
- "Depth permission" to fundamentally reimagine how AI integrates with code editing

This wasn't about moving fast—it was about identifying which layer of the stack contained their actual differentiation and skipping everything else.

**Custom vs. Commodity**

Another 0-to-1 principle evident in Cursor: they built custom AI models for workflow-specific tasks (80% of interactions) while using foundation models for general reasoning (20%). This architectural split avoided the "API wrapper" trap where your product becomes redundant when the model provider ships a better UI.

**Timeline and Validation**

The Cursor team went from founding in 2022 to $1M revenue in 2023 to $100M in 2024—classic 0-to-1 trajectory. Critically, they spent zero dollars on marketing to reach $100M ARR. The product's depth and architectural choices created organic growth through word-of-mouth and genuine product superiority.

**Organizational Requirements**

Both TikTok's and Google's job descriptions for AI PMs emphasize the cross-functional orchestration required in 0-to-1 work:
- Leading "design and development of innovative AIGC commercialization products" (TikTok)
- Managing "requirement tracking and launch readiness" while coordinating across teams
- Working "cross-functionally with engineering, UX/UI, sales finance, and other stakeholders" (Google)

## Product / Interview Angle

**Interview Questions to Expect:**
- "Walk me through a product you took from 0 to 1. What was the biggest risk and how did you validate it?"
- "How do you decide what to build vs. what to buy/fork when starting a new product?"
- "Describe a time you had to make a product decision with incomplete information."
- "How would you approach building a completely new AI product category where no user mental models exist?"

**Strong Answer Framework:**
1. **Context Setup**: Briefly describe the problem space and why existing solutions were insufficient
2. **Key Decision**: Identify the 1-2 most critical architectural or strategic choices you made early
3. **Validation Approach**: Explain how you de-risked assumptions (user research, prototypes, [[mvp]])
4. **Cross-functional Coordination**: Demonstrate how you aligned engineering, design, and business stakeholders
5. **Outcome & Learning**: Share metrics *and* what you learned about the problem space

**Red Flags in Answers:**
- Focusing only on execution mechanics without strategic rationale
- No discussion of how you validated assumptions before building
- Inability to articulate what made your approach different from existing solutions
- Treating 0-to-1 as "just moving fast" rather than deliberate architectural choices

**PM-Specific Framing:**

When discussing 0-to-1 AI products, emphasize the **layered decision-making**: model selection (custom vs. foundation), interface paradigm (chat vs. embedded vs. agentic), and go-to-market approach (developer-first vs. enterprise vs. prosumer). The Cursor example shows mastery of all three layers—they chose custom models for workflow, embedded interface paradigm, and developer-first GTM with zero marketing spend.

## Related

- [[mvp]] — The first shippable version in 0-to-1 development; Cursor's fork decision exemplifies choosing the right foundation for your MVP
- [[product_market_fit]] — The validation milestone that 0-to-1 products must achieve; Cursor reached this through product depth, not marketing spend
- [[product_roadmap]] — How to sequence features when building from scratch; requires different prioritization than iterative roadmaps
- [[execution_strategy]] — Translating 0-to-1 vision into coordinated cross-functional action; includes build/buy/fork decisions like Cursor's VS Code choice