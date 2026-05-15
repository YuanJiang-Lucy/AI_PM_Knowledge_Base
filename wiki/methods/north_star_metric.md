---
title: "North Star Metric Selection"
category: "methods"
tags: ["metrics", "product-strategy", "growth", "business-models", "prioritization"]
related: ["[[product_metrics]]", "[[business_flywheel]]", "[[dau_mau]]", "[[growth_strategy]]", "[[kpis]]"]
sources: ["north_star_metric.extracted.txt"]
last_updated: "2026-05-15"
---

# North Star Metric Selection

## What It Is

North Star Metric (NSM) selection is the strategic framework for identifying the single top-line metric that aligns all company priorities and drives the [[business_flywheel]]. It's the measurement equivalent of "where your eyes go, your bike goes" — whatever metric a company optimizes for becomes the direction all energy and resources flow.

There are six primary categories of North Star Metrics:

1. **Revenue** (ARR, GMV) — ~50% of companies
2. **Customer growth** (paid users, market share) — ~35% of companies
3. **Consumption growth** (messages sent, nights booked) — ~30% of companies
4. **Engagement growth** (MAU, DAU) — ~30% of companies
5. **Growth efficiency** (LTV/CAC, margins) — ~10% of companies
6. **User experience** (NPS) — ~10% of companies

Note: Companies often track multiple categories simultaneously, which is why percentages exceed 100%.

## Why It Matters for AI PMs

AI product teams face unique North Star challenges because AI products often have multi-sided value creation. A language model API company must balance API calls (consumption), model accuracy (UX), developer adoption (customer growth), AND infrastructure costs (efficiency). Poor NSM selection can lead AI teams to:

- Over-optimize model performance while ignoring adoption
- Drive usage volume that destroys unit economics
- Sacrifice user trust (a critical AI UX metric) for short-term engagement
- Miss category-defining opportunities by maintaining tunnel vision on the wrong metric

The North Star you choose determines whether your AI PM roadmap prioritizes fine-tuning accuracy, expanding use cases, reducing latency, or improving developer experience.

## Key Details / How It Works

**The Core Question:** Which metric, if it increased today, would most accelerate our business flywheel?

The answer depends on three factors:

### Business Model Determines NSM Category

**Marketplaces and platforms** (Airbnb, Uber, Twilio, Plaid) → **Consumption growth**
- Focus on transaction volume or activity intensity, not raw revenue
- Examples: nights booked, rides taken, messages sent, bank accounts linked
- Why not revenue? Revenue is a lagging indicator that doesn't capture supply-demand balance or platform health

**Paid-growth driven businesses** (Blue Apron, Casper, Calm, Hims) → **Growth efficiency**
- Physical product companies focus on **margins** (unit profitability)
- Digital product companies focus on **LTV/CAC** or **payback period**
- Why? These businesses live or die by acquisition economics

**Freemium team-based B2B** (Slack, Coda, Airtable, Asana) → **Engagement or customer growth**
- Early stage: optimize for engagement (DAU14, WAU) to prove product stickiness
- Growth stage: optimize for paid seats/teams as virality mechanics mature
- Why? Bottom-up adoption requires proving value before monetization

### Maturity Stage Influences Focus

Early-stage companies often start with engagement or consumption metrics to validate product-market fit, then layer in efficiency or revenue metrics as they scale. The NSM should evolve with the company.

### The Revenue Trap

While 50% of companies eventually focus on revenue metrics, choosing revenue *too early* can be dangerous. Revenue is often a lagging indicator that obscures problems with user experience, retention, or platform health. Marketplaces like Airbnb avoid pure GMV focus because it doesn't capture supply-side health or booking quality.

## Product / Interview Angle

### For AI PM Interviews

**Common question:** "How would you define the North Star Metric for [AI product]?"

**Framework for answering:**
1. **Clarify the business model** — Is this API-based, embedded AI, consumer AI, or enterprise AI?
2. **Identify the flywheel** — What drives growth? Developer virality? Model improvements? Network effects?
3. **Match to NSM category** — Map the flywheel to one of the six categories
4. **Justify why not revenue** — Explain what leading indicator you'd track instead
5. **Acknowledge trade-offs** — Show awareness that any NSM creates blind spots

**Example answer structure for AI coding assistant:**
- "For an AI coding assistant like GitHub Copilot, I'd focus on **consumption growth** — specifically 'accepted suggestions per developer per week.' Here's why:
  - Business model: Developer tool with usage-based pricing → consumption is the flywheel
  - Leading indicator: Accepted suggestions predicts retention better than raw API calls
  - Why not revenue: Revenue doesn't tell us if developers trust the AI or find it genuinely helpful
  - Trade-off awareness: This metric might miss developers who browse suggestions but don't accept them, so we'd monitor 'suggestion views' as a supporting metric
  - Efficiency check: We'd track cost-per-accepted-suggestion to ensure unit economics don't blow up with scale"

### Red Flags in NSM Selection

Interviewers look for candidates who understand:
- **Single metric danger**: Over-optimizing one NSM can sacrifice user experience or miss opportunities
- **Gaming risk**: Any metric can be gamed (e.g., driving [[dau_mau]] through spam notifications)
- **Temporal awareness**: The right NSM changes as the company matures

### Practice Scenarios

- "What should be the NSM for a B2B AI meeting note-taker?"
- "Our NSM is daily active users, but retention is dropping. What's happening?"
- "Should an LLM API company optimize for API calls or for unique developers using the API?"

## Related

- [[product_metrics]] — Broader taxonomy of metrics beyond just the North Star
- [[business_flywheel]] — Understanding what drives compound growth helps identify the right NSM
- [[dau_mau]] — Common engagement NSM that can be gamed if not paired with quality metrics
- [[growth_strategy]] — NSM selection must align with growth strategy (viral, paid, sales-led)
- [[kpis]] — North Star is the top KPI; understanding the supporting metric tree is essential