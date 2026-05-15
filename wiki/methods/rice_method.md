---
title: "RICE Prioritization"
category: "methods"
tags: ["prioritization", "framework", "product-strategy", "roadmap-planning", "quantitative-analysis"]
related: ["[[circles_framework]]", "[[prioritization_methods]]", "[[product_roadmap]]", "[[trade_off_analysis]]"]
sources: ["circles.extracted.txt", "pm_interview_us.extracted.txt"]
last_updated: "2026-05-15"
---

# RICE Prioritization

## What It Is

RICE is a prioritization framework that scores potential features or initiatives by multiplying three factors—**Reach**, **Impact**, and **Confidence**—then dividing by **Effort**. The resulting score provides an objective, quantitative basis for deciding what to build next.

The formula: **RICE Score = (Reach × Impact × Confidence) / Effort**

This method was developed by [[Intercom]] and has become widely adopted across product organizations because it forces teams to explicitly consider both the upside (reach, impact) and the cost (effort) of each initiative, while accounting for uncertainty through the confidence factor.

## Why It Matters for AI PMs

AI product managers face uniquely complex prioritization decisions. Training new models is expensive, data pipelines take months to build, and the impact of AI features is often uncertain. RICE helps AI PMs:

- **Quantify uncertain bets**: The Confidence factor acknowledges when you're building something experimental (common in AI) versus iterating on proven features
- **Balance quick wins vs. long-term investments**: AI infrastructure work may have low reach initially but massive future impact—RICE makes these trade-offs explicit
- **Communicate with stakeholders**: Executives and engineers appreciate data-driven prioritization over gut feeling, especially when allocating scarce ML engineering resources
- **Combat recency bias**: Without a framework, teams often prioritize whatever was discussed most recently; RICE creates a stable, defensible backlog

## Key Details / How It Works

### The Four Components

**1. Reach** — How many people/customers will this feature affect within a given time period?
- Measured per time period (e.g., "1,000 users per quarter")
- For AI features: Consider both direct users and downstream effects (e.g., a recommendation engine improvement might reach all users, even if only 30% click)

**2. Impact** — How much will this feature move the needle for each person it reaches?
- Typically scored on a scale: 3 = massive, 2 = high, 1 = medium, 0.5 = low, 0.25 = minimal
- For AI: Think about metrics like accuracy improvement, time saved, or revenue lift per user

**3. Confidence** — How certain are you about your Reach and Impact estimates?
- Scored as a percentage: 100% = high confidence, 80% = medium, 50% = low
- AI PMs should lower confidence for untested models, new data sources, or cutting-edge techniques

**4. Effort** — How much work (in person-months) will this take to build?
- Includes design, development, testing, and deployment
- For AI: Don't forget data collection, annotation, model training time, and infrastructure setup

### Example Calculation

**Feature: Add semantic search to internal documentation**
- Reach: 200 employees per quarter
- Impact: 2 (high — saves significant time)
- Confidence: 70% (we've built similar embeddings-based search before, but documentation domain is new)
- Effort: 3 person-months (data prep, fine-tuning, frontend integration)

**RICE Score = (200 × 2 × 0.70) / 3 = 93.3**

Compare this against other backlog items with their own RICE scores to determine priorities.

## Product / Interview Angle

### How It Appears in Interviews

RICE is part of the broader [[circles_framework]] and often comes up in **prioritization and trade-offs** interview questions. Example prompts:

- "You have three AI features in your backlog. How do you decide what to build first?"
- "Walk me through how you'd prioritize between improving model accuracy vs. adding a new feature."

**Strong Answer Structure:**

1. **State you'll use a framework** (shows you're systematic): "I'd use RICE to score each option..."
2. **Walk through each component**: Explain your reasoning for each R, I, C, E value
3. **Show your work**: Calculate scores transparently
4. **Add nuance**: "RICE gives us a starting point, but I'd also consider strategic bets—if we're confident this could become a platform play, we might prioritize it even with a lower score"

### Common Pitfall

**Don't treat RICE as purely mechanical.** Interviewers want to see you understand *why* each factor matters and when to override the numbers (e.g., regulatory requirements, competitive threats). Good PMs use RICE as input, not gospel.

### Where RICE Fits in Product Strategy

RICE is most valuable during **roadmap planning** and **quarterly planning cycles**. It's less useful for:
- Strategic pivots (qualitative factors dominate)
- Fires and urgent bugs (no time to score)
- Tiny tasks (overhead isn't worth it)

It pairs well with [[product_roadmap]] planning and complements [[trade_off_analysis]] by making implicit trade-offs explicit through numbers.

## Related

- [[circles_framework]] — RICE is used in the "Cut (via prioritization)" step to narrow down customer needs into buildable features
- [[prioritization_methods]] — RICE is one of several methods (others include MoSCoW, Kano, ICE); knowing when to use which is key
- [[product_roadmap]] — RICE scores inform what makes it onto your roadmap and in what order
- [[trade_off_analysis]] — RICE quantifies trade-offs between competing initiatives, making decisions more transparent