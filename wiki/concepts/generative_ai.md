---
title: "Generative AI (AIGC)"
category: "concepts"
tags: ["generative-ai", "aigc", "foundational-technology", "content-creation", "llm"]
related: ["[[llm_fundamentals]]", "[[image_generation]]", "[[video_generation]]", "[[content_generation]]", "[[chatgpt]]", "[[midjourney]]"]
sources: ["AI PM JD.extracted.txt", "a16z_consumer_genai_report.extracted.txt", "chatgpt_2022_2025.extracted.txt"]
last_updated: "2026-05-15"
---

# Generative AI (AIGC)

## What It Is

Generative AI (AIGC, or AI-Generated Content) refers to AI systems capable of creating new content—text, images, video, audio, or code—rather than simply analyzing or classifying existing data. These systems use deep learning models like [[llm_fundamentals|Large Language Models]], diffusion models, and GANs to generate human-quality outputs from prompts. ChatGPT, Midjourney, DALL-E, and Stability AI exemplify this technology category.

The breakthrough came in 2022–2023 when consumer products demonstrated that AI could produce creative work at scale. ChatGPT reached 100 million users in two months (January 2023)—the fastest consumer app adoption in history, 30× faster than Instagram and 6× faster than TikTok. By mid-2023, ChatGPT alone commanded 60% of traffic across the top 50 generative AI products, with an estimated 1.6 billion monthly visits.

## Why It Matters for AI PMs

Generative AI represents the **core technology shift** redefining product management in 2025–2026. As an AI PM, you're not building traditional CRUD apps—you're orchestrating systems that create, adapt, and personalize content at unprecedented scale.

**Business model implications:** 80% of the top 50 GenAI products in 2023 were ground-up startups, not incumbents. Consumers demonstrated 3–4× higher willingness-to-pay ($252/year average) compared to pre-AI subscription apps ($70/year for products like Calm or Duolingo). This pricing power comes from genuine value creation—AIGC tools save hours of manual work.

**Product strategy:** Understanding the difference between proprietary models (requiring ~$98M average funding), fine-tuned models ($20M average), and wrapper products ($9M average) directly shapes your roadmap and competitive positioning. TikTok's job description explicitly requires PMs to "own both model performance metrics and related business KPIs"—you need to speak both languages.

**Platform vs. purpose-built:** While general assistants like ChatGPT dominate traffic (68%), niche products like Leonardo (gaming assets) and PhotoRoom (mobile-first photo editing) achieve strong product-market fit by solving specific use cases better than generalist tools.

## Key Details / How It Works

**Traffic Distribution (2023 data):**
- General LLM chatbots: 68% of consumer traffic
- Image generation: 41% of content creation traffic  
- Prosumer writing tools: 26%
- Video generation: 8%
- AI companions (CharacterAI): emerging growth category

**User Acquisition Patterns:**  
Bottom-quartile GenAI products averaged just 2% paid marketing traffic versus 70% for traditional subscription software. Growth came organically through Twitter, Reddit, Discord, and word-of-mouth—users genuinely wanted to share tools that felt magical.

**Mobile vs. Web:**  
As of mid-2023, only 15 of the top 50 GenAI products had mobile apps, and most received under 10% of traffic from mobile. Exceptions like PhotoRoom (88% app traffic) and CharacterAI (46%) hint at the mobile-first opportunity—consumers spend 36 more minutes daily on mobile versus desktop, but GenAI hasn't yet fully captured that shift.

**Technical Stack Choices:**  
Among top 10 products in 2023:
- 50% built proprietary models from scratch
- 40% fine-tuned existing open models  
- 10% built "wrapper" products on third-party APIs

Each approach carries different cost structures, development timelines, and competitive moats.

## Product / Interview Angle

**Sample PM Interview Questions:**

1. **Product Strategy:** "CharacterAI achieved 21% of ChatGPT's traffic scale despite launching later. Why did AI companions succeed as a differentiated use case, and what other vertical applications might reach similar scale?"

2. **Metrics Design:** "You're the PM for an AIGC advertising tool at TikTok. How would you balance model performance metrics (e.g., generation quality) against business KPIs (e.g., advertiser ROI)? What's your North Star metric?"

3. **Monetization:** "GenAI products command $252/year vs. $70/year for pre-AI apps. Is this sustainable, or will competition drive prices down? How would you defend premium pricing?"

4. **Platform Risk:** "You're building a GenAI wrapper product on OpenAI's API. What's your moat if OpenAI releases a competing feature? When does it make sense to invest in proprietary models?"

5. **Go-to-Market:** "Organic acquisition works for early GenAI products, but what changes as the market matures? When would you recommend shifting to paid acquisition?"

**Answer Framework:**  
Root your response in real usage data (the traffic distributions above), acknowledge the rapid evolution (2023 data may not hold in 2026), and demonstrate understanding of both the technology stack *and* business fundamentals. Great AI PMs don't just chase cool technology—they build sustainable businesses around genuine user needs.

## Educational Impact & Ethical Considerations

The education sector became AIGC's first major societal stress test. By early 2023, ~30% of college students had used ChatGPT for assignments, prompting school bans and moral panic about cheating. However, the narrative shifted by late 2023—educators began incorporating AI as a teaching assistant rather than banning it outright.

By 2025, surveys showed 88% of teachers viewed ChatGPT positively when used appropriately, focusing instruction on critical thinking, ethics, and originality that AI can't replicate. This transition from "ban it" to "embrace it thoughtfully" mirrors patterns AI PMs will encounter across industries: initial resistance, panic, then pragmatic integration.

The concept of AI "hallucinations"—confident but incorrect outputs—also emerged as a central product challenge. Every AIGC product must address truthfulness, safety, and user trust, making these not just engineering problems but core PM responsibilities.

## Related

- [[llm_fundamentals]] — the underlying technology powering text-based AIGC like ChatGPT
- [[image_generation]] — specific category representing 41% of content creation traffic in 2023
- [[video_generation]] — emerging category (8% of traffic) with high technical complexity
- [[content_generation]] — broader umbrella term covering all modalities of AIGC output
- [[chatgpt]] — the breakthrough consumer product that catalyzed mainstream AIGC adoption
- [[midjourney]] — dominant player in image generation, illustrating vertical specialization success