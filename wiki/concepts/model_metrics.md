---
title: "Model Evaluation and Quality Metrics"
category: "concepts"
tags: ["evaluation", "metrics", "rlhf", "technical-skills", "data-analysis"]
related: ["[[ai_pm_technical_skills]]", "[[product_metrics]]", "[[quality_assurance]]", "[[rlhf]]", "[[bleu_score]]", "[[human_preference_evaluation]]"]
sources: ["arxiv_instructgpt_rlhf.extracted.txt", "attention_is_all_you_need.extracted.txt", "AI PM JD.extracted.txt", "becoming_aipm.extracted.txt"]
last_updated: "2026-05-15"
---

# Model Evaluation and Quality Metrics

## What It Is

Model evaluation and quality metrics comprise the dual measurement system AI products require: **technical model performance metrics** (BLEU, perplexity, accuracy) that assess raw capability, and **business KPIs** (conversion rate, user satisfaction, retention) that measure actual value delivery. The critical bridge between these two is **human preference evaluation**, which became the foundation of modern LLM alignment through [[rlhf]].

This isn't just about tracking numbers—it's about understanding whether an AI system is actually solving the customer problem it's supposed to solve. A model can have impressive technical metrics while delivering a terrible user experience, or vice versa.

## Why It Matters for AI PMs

**You own both metrics and the connection between them.** TikTok's AI PM job description explicitly states: "Responsible for applying text, image, or video generation models in advertising scenarios, **owning both model performance metrics and related business KPIs**." Google's AI/ML PM role emphasizes "taking technical products from conception to launch"—which requires understanding when technical improvements translate to user value.

As Aman Khan (Arize AI, ex-Spotify/Apple) notes, top AI PMs "focus on solving customer problems rather than just implementing trendy AI features." You cannot assess whether you're solving problems without the right evaluation framework. Model metrics tell you if the AI works; business metrics tell you if it matters.

## Key Details / How It Works

### Technical Metrics by Model Type

**For Language Models:**
- **BLEU Score**: Measures translation quality by comparing model output to reference translations (Transformer paper achieved 28.4 BLEU on WMT 2014 English-German, "improving over existing best results by over 2 BLEU")
- **Perplexity**: Measures how well a probability model predicts text—lower is better
- **Exact Match / F1**: For question-answering tasks

**For All Models:**
- **Precision/Recall**: Balance between getting things right vs. catching everything
- **Latency**: Response time matters—especially in real-time applications
- **Throughput**: How many requests the model handles per second

### Human Preference Evaluation

The InstructGPT paper demonstrates why this matters: "InstructGPT outputs preferred over GPT-3 outputs by labelers **85% of the time**." Despite GPT-3 having 175B parameters vs. InstructGPT's 1.3B, the smaller model won because it was optimized for what humans actually valued.

**The RLHF evaluation pipeline:**
1. **Collect comparison data**: Human labelers rank multiple model outputs for the same prompt
2. **Train a reward model**: Learn to predict human preference scores
3. **Use as optimization target**: Guide model training toward higher human ratings

**What gets measured:**
- Helpfulness: Does it answer the question?
- Truthfulness: Is the information accurate?
- Harmlessness: Does it avoid toxic/unsafe outputs?

### Business KPIs

From the TikTok JD: "Analyze and validate data related to **ad performance using AIGC products** to improve product development efficiency and advertiser experience." Business metrics might include:

- **Conversion metrics**: Click-through rate, sign-up rate, purchase rate
- **Engagement metrics**: Time spent, messages sent, feature adoption
- **Efficiency metrics**: Cost per generation, user time saved
- **Quality metrics**: User ratings, bug reports, support tickets

Aman Khan's advice: "Develop **specific metrics for your AI initiatives**, even if they don't directly correlate to revenue right away. Track how many **prototypes you create** and how many ideas are generated from hackathons, and gather **feedback on usability**."

### The Gap Between Them

**The PM's job is bridging technical metrics and business outcomes.** A model might have:
- **High BLEU score** but slow latency → users bounce
- **Low perplexity** but wrong outputs for edge cases → low conversion in specific segments
- **High accuracy** but expensive inference costs → unsustainable unit economics

## Product / Interview Angle

### Likely Interview Questions

**Technical Understanding:**
- "How would you evaluate if our new recommendation model is better than the old one?"
- "What metrics would you track for a generative AI feature launch?"
- "If your model's accuracy improves but user satisfaction drops, what happened?"

**Execution:**
- "Walk me through how you'd set up an A/B test for an AI feature."
- "How do you balance model performance vs. inference costs?"
- "What would your evaluation dashboard look like for [specific AI product]?"

**Strategy:**
- "Should we optimize for technical metrics or user metrics first?"
- "How would you convince leadership to invest in human evaluation infrastructure?"

### Strong Answer Framework

1. **Start with the user problem**: "First, what are we trying to achieve for users?"
2. **Define success holistically**: "We need both technical metrics (to ensure quality) and business metrics (to measure impact)"
3. **Show the connection**: "I'd track [technical metric] because it predicts [business outcome]"
4. **Include feedback loops**: "We'd run human evaluation on a sample, correlate with business metrics, then..."
5. **Address tradeoffs**: "We might accept 5% lower accuracy if it halves latency and improves conversion"

**Example:** "For a code generation feature, I'd track compilation rate and code quality (technical), but also developer time saved and feature adoption rate (business). We'd sample 100 outputs daily for human review on 'usefulness' and 'correctness,' correlate those ratings with compilation rate, then use that proxy metric for faster iteration. If compilation rate improves but developers aren't adopting the feature, we're solving the wrong problem—maybe it's the UX, not the model."

## Related

- [[ai_pm_technical_skills]] — evaluation literacy is a core technical skill for AI PMs
- [[product_metrics]] — business KPIs must connect to model performance
- [[quality_assurance]] — evaluation is part of the broader QA process for AI systems
- [[rlhf]] — human preference evaluation powers alignment via reinforcement learning
- [[bleu_score]] — specific translation quality metric mentioned in Transformer paper
- [[human_preference_evaluation]] — the labeling and ranking process that guides model improvement