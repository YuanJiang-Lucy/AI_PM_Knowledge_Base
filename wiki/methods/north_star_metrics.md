---
title: "North Star Metrics"
category: "concepts"
tags: ["metrics", "strategy", "business_models", "growth", "alignment"]
related: ["[[product_metrics]]", "[[kpis]]", "[[business_flywheel]]", "[[dau_mau_metrics]]"]
sources: ["north_star_metric.extracted.txt", "becoming_aipm.extracted.txt", "ds_to_pm.extracted.txt"]
last_updated: "2026-05-15"
---

# North Star Metrics

## What It Is

A North Star Metric (NSM) is the single top-line metric that all company priorities align around—the one number that, if it increased today, would most accelerate the business flywheel. Think of it as the company's compass: where you focus your attention determines where your product (and entire organization) will go.

There are six primary categories of North Star Metrics, with adoption varying by company focus:

1. **Revenue** (e.g., ARR, GMV) — ~50% of companies
2. **Customer growth** (e.g., paid users, market share) — ~35% of companies
3. **Consumption growth** (e.g., messages sent, nights booked) — ~30% of companies
4. **Engagement growth** (e.g., MAU, DAU) — ~30% of companies
5. **Growth efficiency** (e.g., LTV/CAC, margins) — ~10% of companies
6. **User experience** (e.g., NPS) — ~10% of companies

Companies like Airbnb, Netflix, and Uber have used North Star Metrics to drive extraordinary focus and alignment, especially in their early stages.

## Why It Matters for AI PMs

For AI Product Managers, choosing the right North Star Metric is particularly critical because:

- **AI features are expensive to build** — compute costs, data infrastructure, and ML engineering resources mean you can't afford to optimize for the wrong thing
- **AI metrics often lag traditional product metrics** — you may need intermediate metrics (prototypes created, hackathon ideas generated, model performance improvements) before revenue impact shows
- **Cross-functional alignment is harder with AI** — ML engineers, data scientists, and traditional engineers all have different mental models; a clear NSM helps everyone row in the same direction
- **AI products risk "solution-looking-for-problem" syndrome** — a well-chosen NSM keeps you focused on customer problems rather than trendy AI features

As Aman Khan from Arize AI notes, top AI PMs develop specific metrics for their AI initiatives even when direct revenue correlation isn't immediate. This creates accountability and direction while exploration is still underway.

## Key Details / How It Works

### Choosing Your North Star Metric

The framework depends heavily on business model:

**Marketplaces and platforms** → **Consumption growth**
- Airbnb: nights booked
- Uber: rides taken
- Twilio: messages sent
- Plaid: bank accounts linked

These companies make money from usage, so volume of transactions matters more than just active users or GMV.

**Paid-growth driven businesses** → **Growth efficiency**
- Blue Apron, Casper: margins (physical products with layered costs)
- Calm: LTV/CAC or payback period (digital products with heavy ad spend)

**Freemium team-based B2B** → **Engagement and/or customer growth**
- Coda: DAU14
- HubSpot: WAU
- Airtable: Weekly Paid Seats
- Slack: paid teams

These products grow bottom-up—hook free users who invite colleagues, then convert to paid plans at scale.

### The Dangers of Over-Focusing

While North Star Metrics provide powerful alignment, maintaining laser focus on a single metric for too long creates risks:

- **Short-term thinking** at the expense of long-term sustainability
- **Missing new opportunities** outside the metric's scope
- **Sacrificing user experience** for number-goes-up optimization

The motorcycle lesson applies here too: stare at one thing too long, and you'll drift into it—even if it's a wall.

### Cross-Functional Buy-In

From Lex Roman's advice on keeping designers and engineers excited about metrics:

1. **Define metrics together** — involve the whole team in quarterly goal-setting
2. **Review metrics together** — regularly share dashboards and explain how work creates change
3. **Connect individual work to impact** — show how a designer's experiment or an engineer's feature moved the needle
4. **Surface what energizes each discipline** — one engineer passionate about performance found motivation by connecting performance improvements to conversion metrics

## Product / Interview Angle

### Common Interview Questions

**For generalist PM roles:**
- "If you joined our company tomorrow, what would you choose as our North Star Metric and why?"
- "Our North Star Metric is [X]. How would you break this down into actionable team-level metrics?"
- "Tell me about a time when optimizing for one metric created unintended consequences. How did you handle it?"

**For AI PM roles:**
- "How would you establish metrics for an AI feature when the revenue impact won't be clear for 6-12 months?"
- "Should an AI platform team have a different North Star Metric than the products they enable? Why or why not?"
- "How would you balance model performance metrics (accuracy, latency) with product metrics (engagement, retention)?"

### Answer Framework

When discussing North Star Metrics in interviews:

1. **Start with the business model** — demonstrate you understand how the company makes money
2. **Connect to the flywheel** — explain which metric accelerates the core growth loop
3. **Acknowledge tradeoffs** — show strategic thinking by discussing what you're *not* optimizing for
4. **Bridge to execution** — break the NSM into leading indicators and team-level metrics
5. **For AI specifically** — articulate how you'd measure progress during the exploration phase before clear business impact

**Example response structure:**
> "Given that [company] is a [business model], I'd choose [metric category] as the North Star, specifically [exact metric]. This accelerates the flywheel by [mechanism]. I'd break this into [2-3 leading indicators] that teams could action weekly. The risk I'd monitor is [specific tradeoff], which is why I'd also track [guardrail metric] to ensure we're not sacrificing [important factor]."

## Related

- [[product_metrics]] — North Star Metrics are the top of the metrics hierarchy; this article covers the full spectrum of measurement
- [[kpis]] — KPIs are often derivatives of your North Star Metric, broken down by team or function
- [[business_flywheel]] — Your North Star Metric should directly accelerate your company's growth flywheel
- [[dau_mau_metrics]] — Engagement metrics like DAU/MAU are common North Star choices for consumer products, but not always the right answer