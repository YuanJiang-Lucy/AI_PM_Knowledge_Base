---
title: "Usage-Based Pricing"
category: "concepts"
tags: ["pricing", "monetization", "ai_products", "saas", "business_model"]
related: ["[[subscription_monetization]]", "[[business_models]]", "[[value_pricing]]", "[[product_led_growth]]"]
sources: ["cursor_growth_story.extracted.txt"]
last_updated: "2026-05-15"
---

# Usage-Based Pricing

## What It Is

Usage-based pricing is a monetization model where customers pay based on their actual consumption of a product or service, rather than paying a fixed subscription fee. The billing scales directly with usage metrics—API calls made, compute hours consumed, data processed, tokens generated, or features utilized.

Unlike traditional subscription models where users pay a flat fee regardless of usage, usage-based pricing creates a direct relationship between the value a customer extracts and what they pay. For AI products specifically, this often means charging based on inference runs, tokens processed, model calls, or compute resources consumed.

This model has become increasingly common in SaaS, particularly for AI-native products, cloud infrastructure, and developer tools where consumption naturally varies significantly between users and over time.

## Why It Matters for AI PMs

AI PMs must understand usage-based pricing because AI products have fundamentally variable cost structures. Running inference on large language models, training custom models, or processing large datasets incurs real, fluctuating compute costs. A pricing model that doesn't reflect this reality can either leave money on the table or create unsustainable unit economics.

For AI products, usage-based pricing offers several strategic advantages:

**Cost alignment**: Your costs scale with customer usage, so margins remain predictable even as individual customers grow. A customer who processes 1,000 requests pays less than one processing 1 million requests—and you're not losing money on either.

**Reduced friction**: Customers can start small without committing to expensive upfront plans. This lowers adoption barriers, particularly for [[product_led_growth]] strategies where users need to experience value before buying.

**Natural expansion**: As customers extract more value, revenue grows automatically without requiring pricing negotiations or plan upgrades. The monetization scales with usage.

**Fairness perception**: Users feel they're paying for what they actually use rather than subsidizing features they don't need. This is particularly important for developers and technical buyers who understand compute costs.

## Key Details / How It Works

Usage-based pricing requires careful metric selection and implementation:

**Choosing the right unit**: The billing metric must be understandable, predictable, and tied to value. For AI products, this might be:
- API calls or requests (Stripe's approach for APIs)
- Tokens processed (OpenAI's model for ChatGPT API)
- Compute hours (cloud providers like AWS)
- Actions completed (automation tools)
- Data volume processed (data pipeline tools)

**Hybrid models**: Many successful AI products combine usage-based pricing with base subscriptions. For example, [[Cursor]]—which grew to $1.2B ARR by 2025—likely uses a model where users have a base subscription tier but pay additional fees for heavy AI compute usage. This provides revenue predictability while scaling with power users.

**Preventing bill shock**: A critical implementation detail is helping users predict and control costs. This includes:
- Usage dashboards showing consumption in real-time
- Spending limits and alerts
- Tiered pricing that offers volume discounts
- Predictable rate cards so developers can estimate costs

**Infrastructure requirements**: Implementing usage-based pricing requires robust metering infrastructure, accurate tracking, and billing systems that can handle variable charges. For AI PMs, this means close partnership with engineering on instrumentation from day one.

## Product / Interview Angle

**Sample Interview Question**: "You're launching an AI code completion tool. How would you decide between subscription pricing and usage-based pricing, and what would your implementation look like?"

**Strong Answer Framework**:

1. **Analyze cost structure**: "First, I'd map our unit economics. AI inference costs are variable and directly tied to usage—a developer who codes 2 hours/day costs us much less than one coding 10 hours/day. This variable cost structure favors usage-based pricing."

2. **Consider user behavior**: "Code completion has highly variable usage patterns. Junior developers might use it occasionally, senior developers constantly, and some teams have seasonal usage based on sprints. A flat subscription would either overprice light users or underprice heavy users."

3. **Balance predictability and fairness**: "I'd recommend a hybrid model—a base subscription tier that includes a certain amount of usage (say, 1,000 AI suggestions per month), with usage-based pricing beyond that threshold. This gives revenue predictability while scaling with value delivered."

4. **Implementation details**: "We'd need to instrument every AI inference call, build a usage dashboard showing daily/monthly consumption, and provide spending alerts. The metric should be simple—'AI suggestions used'—not technical like 'tokens processed' which developers don't think in."

5. **Competitive context**: "Looking at [[Cursor]]'s growth—they reached $1.2B ARR with zero marketing spend—suggests their pricing created minimal friction. I'd study their model closely, as they likely optimized for adoption over near-term revenue."

**Red flags in weak answers**:
- Choosing pricing without considering cost structure
- Ignoring the need for predictability (both for company and users)
- Not addressing bill shock or usage visibility
- Copying competitors without understanding your specific context

**Follow-up areas**: How would you prevent gaming of the system? What happens when underlying AI costs (like GPT-4 API prices) change? How do you migrate existing subscription users to usage-based pricing? What retention risks does usage-based pricing introduce?

## Related

- [[subscription_monetization]] — the traditional alternative to usage-based pricing; understanding when each model works better
- [[business_models]] — usage-based pricing is one of several fundamental revenue models AI PMs must evaluate
- [[value_pricing]] — the principle that pricing should reflect value delivered, which usage-based pricing achieves by tying cost to consumption
- [[product_led_growth]] — usage-based pricing reduces adoption friction, enabling PLG strategies where users experience value before committing to large plans