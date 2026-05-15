---
title: "Transformer Architecture"
category: "concepts"
tags: ["deep_learning", "nlp", "architecture", "foundational"]
related: ["[[attention_mechanism]]", "[[llm_fundamentals]]", "[[positional_encoding]]", "[[multi_head_attention]]"]
sources: ["attention_is_all_you_need.extracted.txt", "lilianweng_transformer_family_v2.extracted.txt"]
last_updated: "2026-05-15"
---

# Transformer Architecture

## What It Is

The Transformer is a neural network architecture introduced in the 2017 paper "Attention Is All You Need" by Vaswani et al. at Google. It **replaced recurrent neural networks (RNNs) and convolutional networks** as the dominant approach for sequence modeling tasks like machine translation and language understanding.

The key innovation: **relying entirely on [[attention_mechanism|attention mechanisms]]** rather than processing sequences step-by-step. This allows the model to:
- Process all tokens in parallel (not sequentially)
- Model long-range dependencies efficiently
- Scale to much larger datasets and model sizes

Every modern large language model—GPT-4, Claude, Gemini, LLaMA—uses transformer architecture as its foundation.

## Why It Matters for AI PMs

Understanding transformers helps you:

1. **Evaluate product capabilities**: Context window length (4k vs 200k tokens) directly correlates with architectural choices around attention complexity
2. **Assess computational costs**: Training time scales with sequence length and attention mechanism design—impacting your product's inference latency and costs
3. **Understand technical tradeoffs**: Efficiency improvements (sparse attention, linear attention) enable longer contexts but may sacrifice quality
4. **Communicate with engineers**: Terms like "multi-head attention," "positional encoding," and "O(n²) complexity" appear in every technical roadmap discussion

When a vendor says "we use an optimized transformer," you need to ask: *Which specific architectural improvements? What's the tradeoff?*

## Key Details / How It Works

### Core Mechanism: Scaled Dot-Product Attention

The transformer computes attention as:
- **Output** = weighted sum of value vectors
- **Weights** = determined by dot-product of query with corresponding keys
- **Scaling** = divided by sqrt(d_k) to prevent vanishing gradients

This happens in parallel for all positions, unlike RNNs which process tokens one-at-a-time.

### Critical Components

**[[positional_encoding|Positional Encoding]]**: Since transformers process all tokens simultaneously, they need explicit position information. The original paper used sinusoidal functions; modern variants use learned embeddings or Rotary Position Embedding (RoPE, used in LLaMA).

**[[multi_head_attention|Multi-Head Attention]]**: Instead of one attention function, transformers use multiple "heads" that attend to different aspects of the input. Each head learns different relationships (e.g., syntactic vs semantic).

**Encoder-Decoder Structure**: Original transformers had both, but modern LLMs often use decoder-only architecture (GPT family) for autoregressive generation.

### Evolution: Addressing the O(n²) Problem

The original transformer's attention mechanism scales **quadratically** with sequence length—doubling context length quadruples compute. This is why improvements matter:

- **Sparse attention patterns**: Only attend to local or strided positions (reduces to O(n√n) or O(n log n))
- **Reformer**: Uses locality-sensitive hashing to find relevant tokens efficiently
- **Linformer**: Low-rank approximation of attention matrix (O(n) complexity)
- **Performers**: Kernel-based linear attention approximation

Each breakthrough enables **longer context windows**:
- GPT-3: 4k tokens (original quadratic attention)
- Claude: 200k tokens (efficient attention variants)
- Gemini 1.5: 1M tokens (advanced architectural optimizations)

### Real-World Impact: The 2014 Translation Benchmark

The original paper achieved:
- **28.4 BLEU** on English-to-German translation (>2 BLEU improvement over previous best)
- **41.8 BLEU** on English-to-French after training **3.5 days on 8 GPUs** (previous models took weeks)

This wasn't just a research win—it demonstrated transformers could **train faster and perform better**, making them commercially viable.

## Product / Interview Angle

### Product Questions You'll Face

**"Why can't we just increase the context window to 10M tokens?"**
- Answer framework: Explain O(n²) attention complexity, current architectural limits, and the engineering/cost tradeoffs of sparse vs dense attention

**"Should we use a fine-tuned BERT or build a custom GPT?"**
- You need to know: BERT uses bidirectional encoder-only architecture (good for classification); GPT uses decoder-only (good for generation)

**"Our inference latency increased 4x when we doubled context length—why?"**
- This reveals whether you understand quadratic scaling and can propose mitigation strategies (KV cache optimization, sparse attention, prompt compression)

### Interview Questions to Expect

1. **"Explain how transformers differ from RNNs and why that matters for product use cases."**
   - Key points: Parallelization enables faster training and inference; long-range dependencies are easier to learn; no vanishing gradient problem for distant tokens

2. **"What limits how long a context window can be, and how do architectural improvements address this?"**
   - Discuss O(n²) attention complexity, memory constraints, and specific solutions (sparse attention, linear attention, external memory)

3. **"A vendor claims their model has 'efficient transformers'—what should you ask?"**
   - Which specific mechanism? (Sparse patterns, LSH, low-rank approximation, etc.)
   - What's the quality-performance tradeoff?
   - How does it perform on your specific task distribution?

4. **"Why do we use positional encoding, and what are the tradeoffs of different approaches?"**
   - Transformers have no inherent notion of order; sinusoidal is parameter-free but fixed; learned encodings are flexible but don't extrapolate to longer sequences; RoPE enables better length generalization

### Sample Answer Framework

**Question**: "Our team wants to increase context window from 8k to 128k tokens. What should we consider?"

**Strong PM Answer**:
"First, I'd clarify the user need—are we solving for longer document understanding, or is this a technical curiosity? Assuming there's a validated use case, we need to evaluate:

1. **Architecture**: Does our current model use quadratic attention? If so, 16x longer context means ~256x compute. We'd need sparse attention or efficient variants like Reformer.

2. **Cost structure**: Inference cost scales with context length. I'd model the per-request cost increase and compare to willingness-to-pay.

3. **Quality validation**: Efficient attention mechanisms can degrade performance. We need benchmarks on our specific task—maybe 128k isn't necessary if 32k + RAG achieves 95% of the benefit.

4. **Competitive positioning**: If competitors offer 128k, we need it for table stakes even if utilization is low.

I'd propose an experiment: Test sparse attention on a 32k context with real user queries, measure quality delta, and extrapolate costs before committing to 128k."

This answer shows you understand the technical constraint ([[attention_mechanism]] complexity), can translate it to business impact (cost), and know how to de-risk with experiments.

## Related

- [[attention_mechanism]] — The core computation that makes transformers work; understanding scaled dot-product attention is essential
- [[llm_fundamentals]] — Transformers are the architectural foundation that enables modern LLMs
- [[positional_encoding]] — Critical component that gives transformers awareness of token order; different methods (sinusoidal, RoPE) enable different context lengths
- [[multi_head_attention]] — The specific mechanism that allows transformers to attend to multiple aspects of input simultaneously; directly impacts model capacity