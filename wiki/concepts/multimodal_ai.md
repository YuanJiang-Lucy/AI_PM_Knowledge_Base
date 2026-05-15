---
title: "Multimodal AI"
category: "concepts"
tags: ["ai-capabilities", "product-features", "gpt-4", "accessibility", "user-experience"]
related: ["[[aigc]]", "[[image_generation]]", "[[video_generation]]", "[[generative_ai_products]]"]
sources: ["chatgpt_2022_2025.extracted.txt", "ai_2025.extracted.txt"]
last_updated: "2026-05-15"
---

# Multimodal AI

## What It Is

Multimodal AI refers to artificial intelligence systems that can process, understand, and generate content across multiple types of input and output — typically text, images, audio, and video. Rather than being limited to a single modality (like text-only chatbots or image-only recognition systems), multimodal models can seamlessly work across different data types within the same system.

The breakthrough example is **GPT-4 Vision** (also known as GPT-4o with image capabilities), which extended text-based ChatGPT to accept image inputs alongside text prompts. This allowed users to upload photos and ask questions about them, analyze diagrams, or generate creative variations. By March 2025, when OpenAI launched 4o-image generation, the feature went viral, adding "1M users per hour at the peak" and sparking the "mass Ghibli event" where users generated anime-style portraits.

## Why It Matters for AI PMs

Multimodal AI fundamentally expands the **product design space** for AI features. As a PM, understanding multimodal capabilities means you can:

1. **Design More Natural User Experiences**: Users don't think in single modalities — they want to show you a photo and ask "what is this?" or describe an idea and say "draw it for me." Multimodal AI matches human communication patterns better than text-only systems.

2. **Unlock New Use Cases**: Products like **Sora** (standalone video generation app with "more than 12M global downloads") and ChatGPT's **Record** feature (transcription) demonstrate how each new modality creates entirely new product categories.

3. **Drive Accessibility**: Multimodal systems can make products accessible to users with different abilities — voice input for those with mobility challenges, image-to-text for visual impairments, text-to-speech for reading difficulties.

4. **Compete in a Crowded Market**: In 2025, "the vast majority of consumers are still using only one" AI assistant, and "fewer than 10% of ChatGPT weekly users even visited another one of the big model providers." Multimodal features are key differentiators that drive user retention and engagement.

## Key Details / How It Works

### Technical Architecture
Multimodal models typically use **unified representations** that map different input types into a shared embedding space. This allows the model to reason about relationships across modalities — for example, understanding that a photo of a dog and the word "dog" refer to the same concept.

### Leading Examples (2022-2025)

**GPT-4 Vision/4o** (OpenAI): Accepts text and image inputs, generates text and images. Drove viral adoption with features like Ghibli-style portrait generation.

**Gemini** (Google): Showed strong multimodal performance with models like **Nano Banana** for image generation and **Veo** for video. These "insanely viral" models helped Gemini grow desktop users 155% YoY versus ChatGPT's 23% YoY in 2025.

**Sora** (OpenAI): Video generation tool launched as a standalone app in 2025. While successful as a "creative tool," it struggled as a social app with "retention sub-8% at day 30."

### Product Implementation Challenges

The sources reveal several PM considerations:

- **Interface Design**: OpenAI found that "it's hard to deliver a first class product experience within the constraints of the existing ChatGPT interface." Some multimodal features (like Sora) work better as standalone apps.

- **Retention vs. Virality**: Features like 4o-image generation can drive massive viral adoption but don't always translate to long-term retention. Day 30 retention for top consumer apps exceeds 30%, while Sora struggled at under 8%.

- **User Concentration**: Despite multimodal capabilities across providers, "only 9% of consumers pay for more than one subscription across ChatGPT, Gemini, Claude, and Cursor" — suggesting winner-take-most dynamics.

## Product / Interview Angle

### Sample PM Interview Questions

**Product Design**: "How would you design a multimodal AI assistant for a specific vertical (e.g., healthcare, education, legal)? What modalities matter most and why?"

**Prioritization**: "GPT-4 can now accept images and text. How would you decide which multimodal features to build first — image generation, video understanding, or audio transcription?"

**Metrics**: "How would you measure success for a new multimodal feature? What's the difference between measuring a viral image generation tool versus a productivity-focused multimodal assistant?"

**Trade-offs**: "Multimodal models are more expensive to run than text-only models. How do you balance feature richness against compute costs and latency?"

### Framework for Answering

When discussing multimodal AI in interviews, structure your answer around:

1. **User Jobs-to-be-Done**: What are users trying to accomplish that requires multiple modalities?
2. **Technical Constraints**: Latency, compute costs, model accuracy across modalities
3. **Competitive Landscape**: How are ChatGPT, Gemini, Claude differentiating on multimodal features?
4. **Metrics**: Distinguish between viral growth (new users per hour) and sustainable engagement (DAU/MAU, retention)
5. **Accessibility Impact**: How does this feature expand your addressable market or improve inclusivity?

## Related

- [[aigc]] — Multimodal AI is a key form of AI-Generated Content, extending beyond text to images, video, and audio
- [[image_generation]] — Specific multimodal capability; GPT-4o's image features drove viral adoption with "mass Ghibli event"
- [[video_generation]] — Represented by products like Sora; demonstrates both the potential and retention challenges of new modalities
- [[generative_ai_products]] — Multimodal capabilities are becoming table stakes for competitive generative AI products in the 2025 landscape