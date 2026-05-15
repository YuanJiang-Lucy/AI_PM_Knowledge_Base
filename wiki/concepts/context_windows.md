---
title: "Context Windows and Attention Complexity"
category: "concepts"
tags: ["llm-architecture", "transformers", "computational-efficiency", "context-length"]
related: ["[[transformer_architecture]]", "[[sparse_attention]]", "[[computational_efficiency]]", "[[rope_encoding]]"]
sources: ["lilianweng_transformer_family_v2.extracted.txt", "lilianweng_llm_powered_agents.extracted.txt"]
last_updated: "2026-05-15"
---

# Context Windows and Attention Complexity

## What It Is

Context window refers to the maximum length of text (measured in tokens) that a large language model can process in a single forward pass. The size of this window has evolved dramatically:

- **GPT-3 (2020)**: 4,000 tokens (~3,000 words)
- **Claude 2.1 (2023)**: 200,000 tokens (~150,000 words)
- **Gemini 1.5 (2024)**: 1,000,000 tokens (~750,000 words)

This evolution is directly tied to **attention complexity** — the computational cost of the attention mechanism that underlies transformer models. The original "scaled dot-product attention" operates in O(n²) time, where n is the sequence length. This quadratic complexity creates a bottleneck: doubling the context length quadruples the computational cost.

## Why It Matters for AI PMs

Context window size is one of the most important **product differentiators** in LLM applications:

1. **Use case enablement**: Longer context enables document analysis, codebase understanding, multi-turn conversations, and retrieval-augmented generation (RAG) with minimal chunking
2. **Competitive positioning**: Context length is a headline spec customers compare (like camera megapixels in phones)
3. **Cost implications**: Architectural improvements that reduce attention complexity directly impact inference costs and response latency
4. **Memory architecture decisions**: Limited context windows drive product decisions around [[external_memory]] systems and chunking strategies

As noted in the sources, "finite context length restricting historical information retention" is a core challenge for LLM-powered autonomous agents. The context window determines whether an agent can maintain conversation history, reference documentation, or track multi-step reasoning.

## Key Details / How It Works

### The Original Bottleneck

Standard transformer attention compares every token to every other token — an O(n²) operation. For a 4k token context, that's 16 million comparisons. For 200k tokens, that's 40 billion comparisons.

### Architectural Solutions

The sources describe multiple approaches that enabled longer contexts:

**1. Sparse Attention Patterns**
- Local attention (attend only to nearby tokens)
- Strided attention (attend to every k-th token)
- Combined global-local patterns (some positions attend globally, others locally)

**2. Efficient Approximations**
- **Reformer**: Uses locality-sensitive hashing (LSH) to find relevant keys without comparing all pairs
- **Linformer**: Approximates the attention matrix as low-rank, reducing complexity to O(n)
- **Performers**: Uses kernel methods to achieve linear attention in O(n) time

**3. Positional Encoding Improvements**
- **Rotary Position Embedding (RoPE)**: Encodes position through rotation matrices; particularly effective for length extrapolation beyond training sequence lengths
- Used in LLaMA, GPT-NeoX, and other modern models
- Enables models trained on shorter sequences to generalize to longer ones

**4. Memory Reuse Architectures**
- **Transformer-XL**: Reuses hidden states across segments, extending effective context while maintaining fixed window size
- **Compressive Transformer**: Adds memory compression for even longer historical context

**5. Blockwise Attention**
- Partitions the attention matrix into sparse blocks
- Reduces both memory and computational requirements

### The Product Evolution

These technical improvements map directly to product capabilities:

- **GPT-3** (standard O(n²) attention): 4k tokens
- **Claude** (sparse attention + ALiBi encoding): 100k→200k tokens  
- **Gemini 1.5** (mixture of experts + efficient attention): 1M tokens

## Product / Interview Angle

### Sample Interview Questions

**Technical understanding:**
"Why can't we just give GPT-4 a million-token context window tomorrow? What's the constraint?"

**Strong answer framework:**
- Acknowledge the O(n²) attention complexity bottleneck
- Explain memory and computational costs scale quadratically
- Mention 2-3 architectural approaches (sparse attention, linear approximations, RoPE)
- Connect to product tradeoffs (accuracy vs. cost vs. latency)

**Product strategy:**
"A customer asks why they should pay more for Claude's 200k context vs. GPT-4's 128k. How do you position this?"

**Strong answer framework:**
- Start with use cases where it matters (document analysis, codebase RAG, conversation history)
- Quantify the difference (50% more context = X fewer chunking operations)
- Address the "do they actually need it" question (most prompts use <10k tokens)
- Tie to specific customer workflows where longer context provides measurable value

**System design:**
"You're building a coding assistant. Do you optimize for maximum context window or faster response times?"

**Strong answer framework:**
- Recognize the tradeoff: longer context = higher latency and cost
- Propose hybrid approach: use [[sparse_attention]] or [[chunking_strategies]] for most requests
- Reserve full context window for explicit "analyze entire codebase" requests
- Monitor actual context usage patterns to inform architecture decisions

### Red Flags in Interviews

- Treating context window as purely a "bigger is better" spec without understanding computational constraints
- Not connecting attention complexity to product costs and latency
- Inability to explain why RoPE or sparse attention matters for real applications

## Related

- [[transformer_architecture]] — the base architecture where attention complexity originates; understanding self-attention is prerequisite to context window discussions
- [[sparse_attention]] — specific technique for reducing O(n²) to O(n log n) or O(n); enables 10-100x longer contexts
- [[computational_efficiency]] — broader category covering inference optimization, quantization, and other cost-reduction techniques
- [[rope_encoding]] — the specific positional encoding method that enables length extrapolation; used in LLaMA and other models to extend context beyond training length