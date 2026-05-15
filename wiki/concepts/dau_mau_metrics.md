---
title: "DAU/MAU and Engagement Metrics"
category: "concepts"
tags: ["metrics", "product-health", "engagement", "retention", "AI-products"]
related: ["[[north_star_metrics]]", "[[user_retention]]", "[[product_health]]", "[[engagement_metrics]]"]
sources: ["ai_2025.extracted.txt", "north_star_metric.extracted.txt", "chatgpt_2022_2025.extracted.txt"]
last_updated: "2026-05-15"
---

# DAU/MAU and Engagement Metrics

## What It Is

DAU/MAU (Daily Active Users / Monthly Active Users) is a ratio metric that measures product stickiness by comparing how many of your monthly users return daily. The result is expressed as a percentage — for example, a 36% DAU/MAU means that on any given day, 36% of your monthly user base is active.

This metric sits within the broader category of **engagement growth metrics**, which focus on measuring not just whether users visit your product, but *how intensely* they use it. Related engagement metrics include:

- **WAU** (Weekly Active Users)
- **Consumption metrics** (messages sent, nights booked, videos generated)
- **Session frequency and duration**
- **Feature adoption rates**

In the consumer AI space, DAU/MAU has emerged as a critical differentiator between products that capture mindshare versus those that drive actual habit formation.

## Why It Matters for AI PMs

AI product managers live and die by engagement metrics because **AI products require sustained usage to justify compute costs and build moat**. Unlike traditional software with low marginal costs, every ChatGPT conversation or image generation burns real dollars in GPU time.

The competitive landscape in 2025 demonstrates this brutally:
- **ChatGPT**: 36% DAU/MAU, 800-900M weekly active users
- **Gemini**: 21% DAU/MAU, despite 155% YoY growth

ChatGPT's nearly 2x higher DAU/MAU translates to:
1. **Better unit economics** — more usage to amortize acquisition costs
2. **Stronger network effects** — daily users create more content, feedback loops
3. **Higher willingness to pay** — 68% month-12 retention for paid users vs. Gemini's 57%

For AI PMs, this means engagement metrics aren't just vanity KPIs — they're survival metrics. A product growing users but not DAU/MAU is burning cash to acquire tourists, not residents.

## Key Details: Interpreting the Numbers

### What "Good" Looks Like by Category

Per research on [[north_star_metrics]], engagement metrics performance varies by business model:

- **Social apps**: 40-60% DAU/MAU (daily habit formation)
- **Consumer AI assistants**: 20-40% DAU/MAU (emerging category, still establishing habits)
- **Productivity tools**: 15-30% DAU/MAU (weekly workflows)
- **Marketplaces**: Focus on consumption (transactions) over raw engagement

ChatGPT's 36% DAU/MAU places it in the upper tier of consumer AI, approaching social app-level stickiness. This is remarkable for a product category that didn't exist three years ago.

### The Retention Curve Connection

DAU/MAU correlates strongly with **retention curves** — the percentage of users who return after N days/months:

- **ChatGPT**: 50% month-12 desktop retention (free users)
- **Gemini**: 25% month-12 desktop retention

However, the gap narrows for paid users (68% vs. 57%), suggesting that willingness-to-pay somewhat compensates for lower engagement. This matters for monetization strategy: can you extract value from lower-frequency power users, or do you need daily habit formation?

### Growth vs. Engagement Trade-offs

Gemini's 155% YoY user growth vs. ChatGPT's 23% appears impressive — but with half the DAU/MAU, Gemini is acquiring users who engage less. For AI PMs, this raises strategic questions:

- Is it better to grow a smaller, stickier user base or a larger, casual one?
- Can viral features (like Gemini's Nano Banana image model) convert tourists to residents?
- What engagement threshold justifies the CAC?

## Product / Interview Angle

### How Engagement Metrics Drive Product Decisions

AI PMs use DAU/MAU to prioritize features and identify problems:

1. **Feature stickiness audit**: Break down DAU/MAU by feature usage. Is low engagement due to core chat being weak, or are new features (like ChatGPT's "Pulse" or "Group Chats") not driving returns?

2. **Onboarding optimization**: New user engagement curves predict long-term DAU/MAU. If Day 7 retention is weak, no growth strategy will save you.

3. **Paid conversion funnels**: High DAU/MAU users convert to paid at 3-5x the rate of casual users. This informs freemium strategy.

### Common PM Interview Questions

**Q: "ChatGPT has 36% DAU/MAU while Gemini has 21%. As a Gemini PM, how would you close this gap?"**

Strong answer framework:
1. **Diagnose the gap**: Is it onboarding, core product quality, or feature discoverability? Look at cohort retention curves — where does engagement drop?
2. **Identify jobs-to-be-done**: ChatGPT users likely have daily workflows (coding, writing, research). What daily job can Gemini own?
3. **Test habit formation loops**: Push notifications, default apps, integration into existing workflows (Google Workspace)
4. **Measure leading indicators**: Day 7 retention, feature adoption, session frequency

**Q: "Your DAU/MAU is declining quarter-over-quarter. Walk me through your investigation."**

Framework:
1. **Cohort analysis**: Is this new users failing to activate, or existing users churning?
2. **Feature usage**: Did a recent launch cannibalize core engagement?
3. **Competitive pressure**: Check relative DAU/MAU vs. competitors
4. **Technical issues**: Performance degradation, bugs in key flows
5. **External factors**: Seasonality, economic shifts, platform changes

**Q: "Should we prioritize growing MAU or improving DAU/MAU?"**

Depends on:
- **Stage**: Early products need MAU to find product-market fit; mature products optimize DAU/MAU
- **Business model**: Freemium products can monetize low DAU/MAU users if LTV justifies CAC; ad-supported products need high engagement
- **Competitive position**: Trailing players may need MAU growth to survive; leaders optimize engagement

### Red Flags in Engagement Analysis

- **Vanity metrics**: Celebrating MAU growth while ignoring DAU/MAU decline
- **Cherry-picked cohorts**: Reporting "paid user retention" without showing free-to-paid conversion rates
- **Ignoring power user curves**: Focusing on median metrics when top 10% drive 80% of value
- **Over-indexing on viral features**: Gemini's Nano Banana drove installs, but did it improve core DAU/MAU?

## Related

- [[north_star_metrics]] — DAU/MAU is one of six common North Star categories, most relevant for freemium products where engagement predicts monetization
- [[user_retention]] — DAU/MAU is a leading indicator of retention curves; improving Day 7 retention directly impacts long-term DAU/MAU
- [[product_health]] — Along with retention curves, DAU/MAU forms the core of product health dashboards for consumer AI products
- [[engagement_metrics]] — The broader family of metrics including WAU, consumption depth, and session frequency that complement DAU/MAU