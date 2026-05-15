---
title: "Proprietary Models vs Wrappers"
category: "concepts"
tags: ["technical_strategy", "competitive_moats", "funding", "product_architecture", "AI_models"]
related: ["[[fine_tuning_vs_prompting]]", "[[product_differentiation]]", "[[competitive_moats]]", "[[infrastructure_strategy]]"]
sources: ["a16z_consumer_genai_report.extracted.txt", "cursor_growth_story.extracted.txt"]
last_updated: "2026-05-15"
---

# Proprietary Models vs Wrappers

## What It Is

Proprietary models vs wrappers represents a fundamental architectural choice in AI product development: whether to invest in training custom AI models from scratch, fine-tune existing models significantly, or build a product layer on top of existing AI APIs (wrapper products).

This isn't just a technical decision—it's a strategic positioning choice that determines funding requirements, defensibility, competitive moats, and long-term product differentiation. According to a16z's analysis of the top 50 consumer GenAI products, this choice directly correlates with funding levels and market positioning:

- **Proprietary models**: Average $98M in funding, building custom models trained specifically for their use case
- **Fine-tuned models**: Average $20M in funding, significantly customizing existing foundation models
- **Wrapper products**: Average $9M in funding, building interfaces and workflows on top of existing APIs

## Why It Matters for AI PMs

This strategic choice fundamentally shapes your product roadmap, competitive positioning, and investor pitch. As an AI PM, you need to understand:

**Defensibility implications**: Wrapper products face existential risk when foundation model providers improve their default interfaces. When OpenAI or Anthropic ships a better UI, thousands of thin API wrappers become redundant overnight. Proprietary models create defensible moats through specialized capabilities competitors can't easily replicate.

**Capital efficiency trade-offs**: Training proprietary models costs millions in compute and talent. But wrappers, while capital-efficient initially, compete primarily on execution speed since technical barriers to entry are low. The a16z data shows this clearly: 48% of top 50 GenAI products are completely bootstrapped, but these cluster heavily in the wrapper category.

**Product differentiation depth**: Among the top 10 GenAI products by traffic, 50% built proprietary models, 40% fine-tuned existing models, and only 10% were pure wrappers. The higher you rank in market position, the more likely you've invested in custom model capabilities.

## Key Details / How It Works

**The Hybrid Architecture Pattern**

The most sophisticated products don't choose exclusively—they architect hybrid systems. [[Cursor]], the fastest-growing SaaS in history, demonstrates this perfectly:

- **Custom models** for workflow-specific tasks: advanced autocomplete, predictive edits, multi-file context understanding
- **Foundation models** (GPT, Claude) for general reasoning and open-ended tasks
- **Split**: Proprietary models handle ~80% of interactions (workflow-specific), foundation models handle ~20% (general reasoning)

This "fork, don't build" strategy gave Cursor immediate advantages: developer muscle memory, production-grade infrastructure maturity, and permission to build deeper integrations than plugins allow.

**The Wrapper Trap**

Wrapper products face three critical vulnerabilities:

1. **Commoditization risk**: When foundation model providers improve, your differentiation shrinks
2. **Margin compression**: You're paying per-API-call costs that foundation model owners don't face
3. **Feature parity ceiling**: You can only be as good as the underlying API allows

However, wrappers excel at rapid market testing, category creation, and capital-efficient validation before committing to proprietary model investment.

## Product / Interview Angle

**For Product Strategy Interviews**:

*"How would you decide whether to build proprietary models or use existing APIs for a new AI product?"*

**Strong answer framework**:

1. **Define the use case specificity**: How domain-specific is the task? General reasoning favors APIs; specialized workflows favor custom models.

2. **Assess competitive moat requirements**: What prevents replication? Pure wrappers compete on execution speed and distribution. Proprietary models compete on capabilities.

3. **Calculate capital efficiency**: $9M wrapper funding vs $98M proprietary model funding—what does success look like at each level? Wrapper products can reach profitability faster but may hit growth ceilings.

4. **Evaluate the hybrid path**: Can you start as a wrapper to validate product-market fit, then build proprietary models once you've proven demand? Many successful products follow this staged approach.

5. **Consider the foundation model roadmap**: If OpenAI or Anthropic is likely to solve your use case in their next release, wrappers face existential risk.

**Interview trap to avoid**: Don't assume proprietary models are always "better." Among top 50 GenAI products, 68% of traffic goes to general LLM chatbots—suggesting wrappers can win through superior UX, distribution, and execution when the underlying task doesn't demand specialized models.

**For Technical Product Interviews**:

Be prepared to discuss:
- Cost structure differences (API calls vs model hosting)
- How [[fine_tuning_vs_prompting]] decisions cascade into architecture choices
- When to use retrieval-augmented generation (RAG) vs custom training
- The relationship between model choice and [[infrastructure_strategy]]

**Real-world examples to reference**:
- **CharacterAI** (#2 in consumer GenAI traffic): Built proprietary models specifically for conversational AI companions
- **Midjourney** (dominates image generation): Proprietary models trained on artistic outputs
- **Cursor** ($1.2B ARR in 2025): Hybrid architecture with custom workflow models + foundation model reasoning

## Related

- [[fine_tuning_vs_prompting]]—the tactical implementation choice that follows your strategic proprietary vs wrapper decision; fine-tuning implies model ownership or deep API customization
- [[product_differentiation]]—proprietary models create technical differentiation moats that wrappers must compensate for through superior UX, distribution, or workflow integration
- [[competitive_moats]]—the $89M funding difference between proprietary and wrapper products directly reflects investor assessment of defensibility and moat strength
- [[infrastructure_strategy]]—hosting and scaling proprietary models requires fundamentally different infrastructure decisions than API wrapper products, affecting cost structure and operational complexity