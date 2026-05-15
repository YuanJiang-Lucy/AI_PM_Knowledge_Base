---
title: "Generative AI Product Categories"
category: "concepts"
tags: ["genai", "product-strategy", "market-analysis", "llm", "content-generation"]
related: ["[[chatgpt]]", "[[image_generation]]", "[[video_generation]]", "[[aigc]]", "[[consumer_ai_adoption]]"]
sources: ["a16z_consumer_genai_report.extracted.txt", "ai_2025.extracted.txt", "AI PM JD.extracted.txt"]
last_updated: "2026-05-15"
---

# Generative AI Product Categories

## What It Is

The consumer generative AI market has coalesced around three major product categories based on traffic and usage patterns: **LLM assistants** (dominating with 68% of total traffic), **content generation tools** (images, video, and writing), and **model hubs** (platforms for discovering and downloading AI models). These categories emerged from analysis of the top 50 GenAI web products by monthly traffic in 2023 and have continued to define the market through 2025.

Within these broad categories, specialized use cases are emerging. Content generation breaks down into image generation (41% of content generation traffic), prosumer writing tools (26%), and video generation (8%). A fourth category—AI companions and chatbots like CharacterAI—has shown surprisingly strong mobile retention and represents an emerging growth area.

## Why It Matters for AI PMs

Understanding these categories is essential for AI PMs because **product strategy, monetization, and technical architecture differ dramatically across categories**:

- **LLM assistants** require massive compute infrastructure, prioritize general-purpose utility, and compete on speed/quality of model responses
- **Content generation tools** need specialized fine-tuning, often serve niche creative workflows, and monetize through tiered subscriptions based on output volume
- **Model hubs** act as platforms requiring community management, discovery algorithms, and infrastructure for safe model distribution

The data also reveals **where market consolidation is occurring versus where categories remain open**. ChatGPT achieved 60% of all top-50 traffic in 2023 and maintains 800-900M weekly active users in 2025—a "winner take most" dynamic. Meanwhile, most other categories show less than 2x traffic gap between #1 and #2 players, signaling opportunity for differentiated products.

For PMs joining established companies or startups, category choice determines: funding requirements (proprietary models average $98M raised vs. $9M for wrapper products), go-to-market strategy (90% rely on organic acquisition), and pricing models (average $252/year for GenAI subscriptions vs. <$70/year for pre-AI consumer apps).

## Key Details / How It Works

**LLM Assistants (68% of traffic):**
- General-purpose chatbots like ChatGPT, Google Gemini (formerly Bard), Claude, and Quora Poe
- ChatGPT alone captured 1.6B monthly visits and 200M monthly users by mid-2023
- By 2025, fewer than 10% of ChatGPT weekly users visit another LLM provider
- Only 9% of consumers pay for multiple subscriptions across major providers
- DAU/MAU ratios: ChatGPT 36%, Gemini 21%
- 12-month retention: ChatGPT 50% (free users), Gemini 25%

**Content Generation Tools:**
- **Image generation** (Midjourney, Leonardo, Nano Banana): 41% of content generation traffic; varies from broad creative use (Midjourney) to vertical-specific (Leonardo targets gaming assets)
- **Writing tools** (QuillBot, Jasper): 26% of content generation traffic; mostly prosumer/business use cases
- **Video generation** (Sora, Veo, ElevenLabs): 8% of content generation traffic but rapidly growing; Sora achieved 12M global downloads post-launch but struggles with retention (sub-8% at day 30 vs. 30%+ for top consumer apps)

**Model Hubs:**
- Civitai and Hugging Face both rank in top 10 by web traffic
- Actual usage underrepresented in traffic data because local model downloads aren't tracked
- Serve developers and power users who download models for local inference

**Emerging Patterns:**
- 80% of top 50 products are newly created (not incumbents adapting)
- Only 5 products from established tech companies made top 50 (Google Bard, Quora Poe, QuillBot, Pixlr, Clipchamp)
- 48% of top products bootstrapped; 15% raised >$50M
- Products growing 50% month-over-month on average over six months (2023 data)
- 90% already monetizing via subscriptions; consumer willingness-to-pay significantly exceeds pre-AI apps

## Product / Interview Angle

**For Product Strategy Interviews:**

*Sample question:* "You're launching a new GenAI product. Would you build a general LLM assistant, a specialized content tool, or something else? Why?"

**Strong answer framework:**
1. **Acknowledge the market dynamics**: "LLM assistants show winner-take-most behavior—ChatGPT has 60% of traffic and 800M+ WAUs. Unless I have proprietary model advantages and $100M+ in funding, competing head-on is difficult."
2. **Identify category whitespace**: "Content generation categories show <2x gap between leaders, and purpose-built tools (like Leonardo for gaming) coexist with generalists (Midjourney). I'd target a specific vertical with differentiated workflows."
3. **Consider defensibility**: "I'd evaluate: Do I have unique training data? A workflow only possible with my product? Distribution through an existing platform? Model hubs succeed through community effects; content tools through workflow specificity."
4. **Address go-to-market**: "90% of top GenAI products use organic acquisition. I'd prioritize viral sharing mechanics, Discord/Twitter community building, and freemium tiers before paid marketing."

*Sample question:* "Why are GenAI products charging $252/year on average when pre-AI consumer apps charged <$70/year?"

**Key points to hit:**
- Compute costs are orders of magnitude higher for GenAI (inference costs)
- Value creation is more immediate and measurable (saved hours, creative output)
- Early adopters demonstrate higher willingness-to-pay for novel capabilities
- Tiered pricing based on usage (API calls, generations, compute time) allows targeting prosumers and businesses
- Comparison: Traditional apps monetize attention; GenAI apps monetize productivity gains

**For Company Research:**

If interviewing at TikTok, Google, or other platforms expanding into GenAI:
- TikTok's "Creative and Brand Innovation" team focuses on **text, image, and video generation in advertising contexts**—this is a B2B application of consumer GenAI categories
- Google's Gemini grew paid subscriptions 300% YoY (2025) through **viral image models like Nano Banana**—understand how viral moments translate to sustained product usage
- Platform companies must balance: building in-house capabilities vs. partnering with specialized tools vs. allowing third-party integrations

## Related

- [[chatgpt]] — The dominant LLM assistant with 60% of top-50 GenAI traffic and 800-900M WAUs as of 2025
- [[image_generation]] — Largest content generation category at 41% of traffic; includes Midjourney, Leonardo, Nano Banana
- [[video_generation]] — Fastest-growing content category (8% of traffic); includes Sora, Veo, and ElevenLabs
- [[aigc]] — The underlying technology powering all GenAI product categories through AI-generated content
- [[consumer_ai_adoption]] — The broader trend driving 50% month-over-month growth and $252/year willingness-to-pay in GenAI products