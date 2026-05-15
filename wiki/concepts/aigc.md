---
title: "AIGC (AI Generated Content)"
category: "concepts"
tags: ["generative_ai", "content_creation", "advertising", "commercial_applications", "ai_capabilities"]
related: ["[[generative_ai_products]]", "[[image_generation]]", "[[video_generation]]", "[[chatgpt]]", "[[content_generation]]"]
sources: ["AI PM JD.extracted.txt", "a16z_consumer_genai_report.extracted.txt"]
last_updated: "2026-05-15"
---

# AIGC (AI Generated Content)

## What It Is

AIGC (AI Generated Content) refers to AI systems that automatically generate text, images, video, or other creative content for commercial and business applications. Unlike general-purpose generative AI tools used by consumers, AIGC specifically focuses on productized solutions that deliver business value—particularly in advertising, marketing, and brand campaigns. The technology combines generative models (text-to-image, text-to-video, LLMs) with delivery mechanisms like ad platforms, APIs, and creative tools to help brands produce content at scale.

## Why It Matters for AI PMs

AIGC represents one of the fastest-growing commercial applications of generative AI, with companies like TikTok, Google, and major ad platforms investing heavily in AIGC-powered product lines. For AI PMs:

- **Business Model Clarity**: AIGC focuses on B2B monetization through advertising platforms—a proven revenue stream with measurable ROI (impressions, conversions, ad spend)
- **Cross-Functional Complexity**: AIGC products require coordinating ML engineers (model training), creative teams (output quality), sales/partnerships (advertiser adoption), and platform engineers (API/delivery infrastructure)
- **Dual Metrics Ownership**: You're accountable for both **model performance** (generation quality, latency, cost-per-request) AND **business KPIs** (advertiser adoption, ad performance lift, revenue impact)
- **Rapid Innovation Cycle**: The field moves fast—staying current on model capabilities (Stable Diffusion, DALL-E 3, Sora) and competitive offerings is essential

## Key Details / How It Works

### Core Components of AIGC Products

1. **Generation Models**: Text-to-image (Midjourney, Stable Diffusion), text-to-video (Runway, Pika), LLM-based copywriting
2. **Derivation Strategies**: Taking a single creative concept and generating multiple variations (A/B testing at scale)
3. **Delivery Mechanisms**: Ad platform integrations, API endpoints for programmatic access, frontend creative tools for manual use
4. **Performance Optimization**: Adapting generated content to match delivery strategies (targeting, bidding, placement optimization)

### Example: TikTok's AIGC Platform

TikTok's Creative and Brand Innovation team builds "full-funnel marketing solutions" that:
- Generate ad creatives (images, videos, copy) using AI models
- Package them into content bundles or creative tool outputs
- Deliver via TikTok One platform and APIs
- Track business outcomes: awareness → engagement → conversion → purchase

### Commercial Application Patterns

**General Products**: One-size-fits-all AIGC tools available through ad platforms (e.g., Google's auto-generated ad variations)

**Customized Solutions**: Industry-specific AIGC offerings (e.g., fashion brand product shots, gaming character assets, travel destination videos)

**Hybrid Workflows**: Combining AI generation with human-in-the-loop editing—AI drafts 80%, humans refine 20%

## Product / Interview Angle

### Likely Interview Questions

**Strategy & Vision**
- "How would you prioritize building text, image, or video generation capabilities for an advertising platform?"
- "An advertiser complains that AI-generated ads perform 20% worse than human-created ones. How do you respond?"

**Metrics & Measurement**
- "What metrics would you track for an AIGC product? How do you balance model quality vs. business impact?"
- "How would you measure the ROI of adding AIGC features to an existing ad platform?"

**Technical Product Design**
- "Design an API for advertisers to programmatically generate ad creatives. What parameters do you expose?"
- "How would you handle model latency when an advertiser needs 50 video variations in under 5 minutes?"

**Go-to-Market**
- "Should AIGC features be bundled into existing ad products or sold separately? Why?"
- "How would you convince a skeptical advertiser to trust AI-generated content for their brand?"

### Strong Answer Framework

1. **Start with Business Value**: "AIGC primarily reduces creative production costs and increases testing velocity for advertisers..."
2. **Acknowledge Trade-offs**: "While generation speed is critical, brand safety and quality control are non-negotiable..."
3. **Define Success Metrics**: "I'd track adoption rate (% of advertisers using AIGC), quality acceptance rate (% of generated assets used without editing), and performance lift (AIGC ads vs. human baseline)..."
4. **Show Technical Awareness**: "We'd likely fine-tune a base model like SDXL on advertiser brand assets rather than training from scratch, given cost and time constraints..."

### Market Context (from a16z Report)

- **Content Generation Traffic Breakdown**: 41% image generation, 26% prosumer writing tools, 8% video generation
- **Monetization Success**: 90% of top GenAI products already charge subscriptions—consumers willing to pay $252/year on average (vs. <$70 for pre-AI apps)
- **Growth Rate**: Top products growing 50% month-over-month as of mid-2023
- **Platform Distribution**: Most traffic still web-based (only 15 of top 50 have mobile apps), indicating opportunity for mobile-first AIGC tools

## Related

- [[generative_ai_products]] — AIGC is a specialized commercial application of broader generative AI technologies
- [[image_generation]] — Core capability within AIGC for producing visual ad creatives
- [[video_generation]] — Emerging high-value AIGC capability for video ad platforms like TikTok and YouTube
- [[chatgpt]] — Represents the consumer LLM assistant category; AIGC adapts similar tech for B2B advertising use cases
- [[content_generation]] — Parent category encompassing AIGC plus non-commercial creative applications