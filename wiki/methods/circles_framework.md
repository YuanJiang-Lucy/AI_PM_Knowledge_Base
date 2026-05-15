---
title: "CIRCLES Framework"
category: "methods"
tags: ["product_design", "interview_prep", "frameworks", "structured_thinking"]
related: ["[[product_design_interview]]", "[[rice_prioritization]]", "[[user_personas]]", "[[trade_off_analysis]]"]
sources: ["circles.extracted.txt", "pm_interview_us.extracted.txt"]
last_updated: "2026-05-15"
---

# CIRCLES Framework

## What It Is

The CIRCLES Framework is a seven-step product design methodology created by Lewis Lin, author of *Decode and Conquer*. It provides a systematic approach to designing products and answering product design questions by breaking down the process into sequential steps:

1. **Comprehend** the Situation
2. **Identify** the Customer
3. **Report** Customer Needs
4. **Cut** (through prioritization)
5. **List** Solutions
6. **Evaluate** Trade-offs
7. **Summarize** Recommendations

The framework is considered one of the top product management frameworks and serves dual purposes: as a practical tool for product development and as a structured approach for acing [[product_design_interview]] questions at companies like Google, Meta, and Amazon.

## Why It Matters for AI PMs

For AI Product Managers, CIRCLES provides crucial structure in an inherently ambiguous domain. AI product development involves navigating complex technical constraints (model capabilities, data requirements, inference costs), diverse user needs (power users vs. casual users), and rapidly evolving possibilities. The framework ensures you:

- **Don't skip critical thinking steps** in the excitement of AI capabilities
- **Ground AI solutions in real user needs** rather than technology-first thinking
- **Communicate structured thinking** to cross-functional teams and stakeholders
- **Excel in product design interviews** by demonstrating systematic problem-solving

The framework is particularly valuable for AI PMs because it forces explicit consideration of constraints and prioritization—essential when AI features can be computationally expensive and technically complex.

## Key Details / How It Works

### C - Comprehend the Situation

Start by truly understanding the context before jumping to solutions. In high-pressure environments or 15-minute stakeholder briefings, this clarity is harder than it seems.

**For AI PMs, clarify:**
- **The goal**: Is this about improving accuracy? Reducing latency? Increasing engagement?
- **Constraints**: Computational budget, data availability, model inference time, regulatory requirements
- **Context**: What is the product? Who uses it? Why? What's the competitive landscape?
- **Success metrics**: If the goal is engagement, maybe track time spent; if accuracy, track error rates

**Example**: When Google developed Google Assistant, they comprehended the situation by recognizing growing demand for smarter virtual assistants, analyzed competitive offerings (Siri, Alexa), and understood the context of technology integration in daily life.

### I - Identify the Customer

Define your target audience with precision. Different user segments have different needs, technical sophistication, and pain points.

**For AI PMs, consider:**
- Power users vs. casual users (different tolerance for complexity)
- Technical vs. non-technical users (different mental models of AI behavior)
- Early adopters vs. mainstream users (different expectations for accuracy)

**Example**: Netflix excels at audience segmentation through viewing habits and demographic data, enabling personalized recommendations—a classic AI PM use case.

### R - Report Customer Needs

List the specific needs, requirements, and desires of your user base. Create [[user_personas]] and corresponding use cases to ensure alignment between what users want and what you build.

**For AI PMs, distinguish:**
- Functional needs (what users need to accomplish)
- Performance needs (speed, accuracy, reliability expectations)
- Emotional needs (trust, control, transparency in AI decisions)

**Example**: Spotify reported that users needed help discovering new music, not just streaming known favorites. This led to Discover Weekly and Daily Mix—AI-powered features that address a need traditional record labels couldn't satisfy.

### C - Cut (via Prioritization)

"You can do anything, but not everything." Prioritize needs based on feasibility, impact, and business goal alignment. This step ensures the most critical features are developed first.

**Use prioritization frameworks like:**
- [[rice_prioritization]] (Reach, Impact, Confidence, Effort)
- Value vs. Effort matrices
- MoSCoW (Must have, Should have, Could have, Won't have)

**For AI PMs:** AI features often require significant ML engineering resources, model training time, and computational costs. Cutting ruthlessly is essential. Consider model complexity, data requirements, and inference costs when prioritizing.

**Example**: Intercom developed the [[rice_prioritization]] method to evaluate feature Reach and Impact systematically.

### L - List Solutions

Brainstorm multiple solutions to address the prioritized customer needs. Don't commit to one approach too early.

**For AI PMs, consider:**
- Rule-based vs. ML-based approaches
- Different model architectures (transformers, CNNs, traditional ML)
- Hybrid solutions (AI + human-in-the-loop)
- Progressive rollout strategies

### E - Evaluate Trade-offs

Assess the pros and cons of each solution. Use [[trade_off_analysis]] to compare alternatives systematically.

**For AI PMs, common trade-offs include:**
- Accuracy vs. latency (larger models vs. faster inference)
- Personalization vs. privacy (data collection vs. user trust)
- Automation vs. control (AI agency vs. user agency)
- Cost vs. performance (GPU hours vs. model quality)

### S - Summarize Recommendations

Synthesize your analysis into clear, actionable recommendations. State your preferred solution, justify it with data and reasoning from previous steps, and outline next steps.

**A strong summary includes:**
- The recommended solution
- Why it best addresses user needs and business goals
- Key risks and mitigation strategies
- Success metrics and measurement plan
- Implementation roadmap

## Product / Interview Angle

### In Product Design Interviews

The CIRCLES Framework is explicitly designed for [[product_design_interview]] questions like "Design a fitness app for Meta" or "Design a product for blind users." Interviewers assess your ability to:

- **Structure ambiguous problems** systematically
- **Ask clarifying questions** before jumping to solutions
- **Demonstrate user empathy** by identifying and reporting real needs
- **Make trade-offs explicitly** with clear reasoning
- **Communicate clearly** with stakeholders

### Sample Interview Questions Where CIRCLES Applies

- "Design a product for blind users"
- "Design a fitness app for Meta"
- "Design a messaging app for teenagers"
- "How would you improve Spotify's recommendation engine?"
- "Design an AI writing assistant for students"

### Interview Pro Tips

1. **Don't skip steps**: Even if you think you understand the situation, verbally walk through Comprehend to show structured thinking
2. **Make your framework explicit**: Tell the interviewer "I'm going to use the CIRCLES framework" so they know you're being systematic
3. **Time management**: Allocate ~5 minutes to Comprehend/Identify, ~10 minutes to Report/Cut/List, ~5 minutes to Evaluate/Summarize in a 30-minute design question
4. **Show your work**: Verbalize your thinking at each step rather than going silent
5. **Be opinionated**: In Summarize, make a clear recommendation with conviction, not "it depends"

### Why Interviewers Use Product Design Questions

According to FAANG PM ex-interviewers, product design questions assess:
- **Structured thinking**: Can you break down ambiguous problems?
- **User empathy**: Do you start with user needs or jump to features?
- **Prioritization**: Can you identify what matters most?
- **Trade-off reasoning**: Do you understand constraints and make explicit choices?
- **Communication**: Can you explain complex thinking clearly?

The CIRCLES Framework directly demonstrates these competencies, making it a powerful interview tool.

## Related

- [[product_design_interview]] — CIRCLES was specifically created to ace these interview questions
- [[rice_prioritization]] — The framework used in the "Cut" step to prioritize features by Reach, Impact, Confidence, and Effort
- [[user_personas]] — Critical tool used in the "Identify" and "Report" steps to define and understand customer segments
- [[trade_off_analysis]] — The systematic approach used in the "Evaluate" step to compare solution alternatives