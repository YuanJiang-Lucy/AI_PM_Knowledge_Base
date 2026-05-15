---
title: "DAU/MAU and Engagement Metrics"
category: "concepts"
tags: ["product_metrics", "engagement", "retention", "ai_products", "measurement", "product-health"]
related: ["[[engagement_metrics]]", "[[user_retention]]", "[[north_star_metric]]", "[[product_metrics]]", "[[product_health]]"]
sources: ["ai_2025.extracted.txt", "north_star_metric.extracted.txt", "chatgpt_2022_2025.extracted.txt"]
last_updated: "2026-05-15"
---

# DAU/MAU and Engagement Metrics

## What It Is

DAU/MAU (Daily Active Users / Monthly Active Users) is a ratio metric that measures product stickiness by comparing how many of your monthly users return daily. Expressed as a percentage — a 36% DAU/MAU means that on any given day, 36% of your monthly user base is active.

This metric sits within the broader category of **engagement growth metrics**, which measure not just whether users visit your product, but how intensely they use it. Related engagement metrics include:

- **WAU** (Weekly Active Users) — measures weekly engagement patterns
- **Consumption metrics** (messages sent, images generated, nights booked) — measures intensity of usage
- **Session frequency and duration** — reveals depth of engagement per visit
- **Feature adoption rates** — shows which capabilities drive repeat usage
- **Retention cohorts** — tracks how many users return after Day 1, Day 7, Day 30, etc.

In the consumer AI space, DAU/MAU has emerged as a critical differentiator between products that capture mindshare versus those that drive actual habit formation.

## Why It Matters for AI PMs

AI product managers live and die by engagement metrics because **AI products require sustained usage to justify compute costs and build moat**. Unlike traditional software with low marginal costs, every ChatGPT conversation or image generation burns real dollars in GPU time. This distinction is especially important in AI, where initial viral adoption doesn't always translate to sustained usage.

The competitive landscape in 2025 demonstrates this clearly:
- **ChatGPT**: 36% DAU/MAU, 800-900M weekly active users
- **Gemini**: 21% DAU/MAU, despite 155% YoY user growth

ChatGPT's nearly 2x higher DAU/MAU translates to:
1. **Better unit economics** — more usage to amortize acquisition costs
2. **Stronger network effects** — daily users create more content and feedback loops
3. **Higher willingness to pay** — 68% month-12 retention for paid users vs. Gemini's 57%
4. **Word-of-mouth compounding** — engagement advantage drives organic growth

For AI PMs, this means engagement metrics aren't vanity KPIs — they're survival metrics. Per Yipit data, only 9% of consumers pay for multiple AI subscriptions. In a "winner take most" market, stickiness determines who captures the value. A product growing users but not DAU/MAU is burning cash to acquire tourists, not residents.

## Key Details / How It Works

### Calculating DAU/MAU

The formula: (Daily Active Users) / (Monthly Active Users) × 100. A user typically qualifies as "active" if they've performed a meaningful action — for AI products, this might be submitting a query, generating an image, or opening the app.

### What "Good" Looks Like by Category

- **Social apps**: 40-60% DAU/MAU (daily habit formation)
- **Consumer AI assistants**: 20-40% DAU/MAU (emerging category, still establishing habits)
- **Productivity tools**: 15-30% DAU/MAU (weekly workflows)
- **Marketplaces**: Focus on consumption (transactions) over raw engagement

ChatGPT's 36% DAU/MAU places it in the upper tier of consumer AI, approaching social app-level stickiness. Gemini's 21% is above the "good" threshold but indicates significant room for improvement in habit formation.

### The Retention Curve Connection

DAU/MAU correlates strongly with **retention curves** — the percentage of users who return after N days/months:

- **ChatGPT**: 50% month-12 desktop retention (free users)
- **Gemini**: 25% month-12 desktop retention

However, the gap narrows for paid users (68% vs. 57%), suggesting that willingness-to-pay partially compensates for lower engagement. This matters for monetization strategy: can you extract value from lower-frequency power users, or do you need daily habit formation?

### Growth vs. Engagement Trade-offs

Gemini's 155% YoY user growth vs. ChatGPT's 23% appears impressive — but with half the DAU/MAU, Gemini is acquiring users who engage less. Notable dynamics:

- **New features drive temporary spikes**: ChatGPT added 1M users per hour at peak during the 4o-image launch, but few new experiences "broke through" in sustained usage
- **Viral image features**: Gemini's Nano Banana drove 155% YoY growth in desktop users — growth from features doesn't always translate to lasting retention
- **Standalone apps**: Sora achieved 12M global downloads but sub-8% Day 30 retention, far below the 30%+ benchmark for top consumer apps

### Consumption vs. Engagement Metrics

Per Lenny Rachitsky's framework, companies must distinguish between:
- **Engagement growth** (MAU, DAU) — measures who's showing up
- **Consumption growth** (messages sent, images generated) — measures intensity of usage

For AI products, both matter. ChatGPT's Connectors (integrations with G Suite, Notion, Slack) aim to drive consumption depth, not just engagement frequency — transforming the product from a standalone tool to a work hub.

## Product / Interview Angle

### How Engagement Metrics Drive Product Decisions

AI PMs use DAU/MAU to prioritize features and identify problems:

1. **Feature stickiness audit**: Break down DAU/MAU by feature usage. Is low engagement due to weak core chat, or are new features not driving returns?
2. **Onboarding optimization**: New user engagement curves predict long-term DAU/MAU. If Day 7 retention is weak, no growth strategy will save you.
3. **Paid conversion funnels**: High DAU/MAU users convert to paid at 3-5x the rate of casual users. This informs freemium strategy.

### Common Interview Questions

**Q: "Your AI assistant has high MAU but low DAU/MAU. What might be wrong?"**
- **Framework:** Distinguish between awareness problems vs. habit formation problems. Low DAU/MAU with high MAU suggests the latter — you've failed to embed in workflows or solve frequent needs. Investigate: Are use cases sporadic? Is onboarding teaching lasting habits? Are competing products more accessible in the moment of need?

**Q: "ChatGPT's DAU/MAU is 36% while Gemini's is 21%. As a Gemini PM, what would you do?"**
- **Framework:**
  1. **Diagnose the gap**: Is it onboarding, core product quality, or feature discoverability? Look at cohort retention curves — where does engagement drop?
  2. **Identify jobs-to-be-done**: ChatGPT users likely have daily workflows (coding, writing, research). What daily job can Gemini own?
  3. **Segment the data**: Paid users retain comparably (57% vs. 68%), so focus on free user onboarding and habit formation
  4. **Test habit formation loops**: Push notifications, default apps, integration into existing workflows (Google Workspace)
  5. **Measure leading indicators**: Day 7 retention, feature adoption, session frequency

**Q: "Your DAU/MAU is declining quarter-over-quarter. Walk me through your investigation."**
- **Framework:**
  1. **Cohort analysis**: Is this new users failing to activate, or existing users churning?
  2. **Feature usage**: Did a recent launch cannibalize core engagement?
  3. **Competitive pressure**: Check relative DAU/MAU vs. competitors
  4. **Technical issues**: Performance degradation, bugs in key flows
  5. **External factors**: Seasonality, economic shifts, platform changes

**Q: "Should we prioritize growing MAU or improving DAU/MAU?"**
- **Depends on:**
  - **Stage**: Early products need MAU to find product-market fit; mature products optimize DAU/MAU
  - **Business model**: Freemium products can monetize low DAU/MAU users if LTV justifies CAC; ad-supported products need high engagement
  - **Competitive position**: Trailing players may need MAU growth to survive; leaders optimize engagement

### Red Flags in Engagement Analysis

- **Vanity metrics**: Celebrating MAU growth while ignoring DAU/MAU decline
- **Cherry-picked cohorts**: Reporting "paid user retention" without showing free-to-paid conversion rates
- **Ignoring power user curves**: Focusing on median metrics when top 10% drive 80% of value
- **Over-indexing on viral features**: Viral launches drive installs, but often don't improve core DAU/MAU
- Proposing solutions before diagnosing root causes (product, onboarding, awareness, or competition?)

**Strong candidates connect DAU/MAU to business outcomes**: "In AI where only 9% of users pay for multiple subscriptions, engagement determines revenue concentration. ChatGPT's engagement advantage compounds — higher DAU/MAU drives word-of-mouth, creates switching costs through chat history and custom GPTs, and justifies the $20/month subscription."

## Related

- [[engagement_metrics]] — broader category of metrics measuring user interaction depth and frequency
- [[user_retention]] — measures how many users return over time; complements DAU/MAU by showing long-term stickiness
- [[north_star_metric]] — framework for choosing which single metric to optimize around; engagement is one of six common categories
- [[product_metrics]] — comprehensive view of all measurement frameworks PMs use to evaluate product health
- [[product_health]] — along with retention curves, DAU/MAU forms the core of product health dashboards for consumer AI products
