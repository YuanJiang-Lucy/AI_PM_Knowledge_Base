---
title: "Vector Databases and Embeddings"
category: "concepts"
tags: ["infrastructure", "retrieval", "embeddings", "search", "memory"]
related: ["[[rag]]", "[[external_knowledge_retrieval]]", "[[semantic_search]]", "[[long_term_memory]]"]
sources: ["lilianweng_llm_powered_agents.extracted.txt", "huggingface_rag_ray.extracted.txt"]
last_updated: "2026-05-15"
---

# Vector Databases and Embeddings

## What It Is

Vector databases are specialized storage systems that enable semantic search over large collections of text, images, or other data by converting them into high-dimensional numerical representations called embeddings. Unlike traditional databases that match exact keywords, vector databases use algorithms like Maximum Inner Product Search (MIPS) to find items that are semantically similar to a query, even when the exact words differ.

In the context of AI systems, these databases serve as external long-term memory, allowing agents and [[rag]] systems to retrieve relevant information that goes far beyond what fits in an LLM's context window.

## Why It Matters for AI PMs

Vector databases are foundational infrastructure for production AI systems. As an AI PM, you need to understand them because:

1. **They enable RAG architectures**: Most production AI applications today use [[rag]] to ground LLM responses in current, factual information rather than relying solely on training data
2. **They solve the context window problem**: While LLMs have finite context lengths (a key limitation identified in autonomous agent research), vector databases provide scalable [[long_term_memory]]
3. **They're a cost/performance tradeoff**: Choosing between in-memory search, disk-based indexing, or managed vector database services directly impacts your product's latency, cost, and scalability
4. **They affect user experience**: The quality of your retrieval directly determines answer relevance in Q&A systems, chatbots, and recommendation engines

## Key Details / How It Works

### The MIPS Algorithm
Maximum Inner Product Search is the core algorithm that makes vector databases fast. When a user query comes in:
1. The query is converted to a vector embedding using the same model that embedded your knowledge base
2. MIPS finds the vectors in your database with the highest inner product (similarity) to the query vector
3. The top-k most similar documents are retrieved and passed to your LLM

### Memory Architecture in AI Agents
Research on LLM-powered agents maps human memory types to technical implementations:
- **Short-term memory**: The LLM's context window (in-context learning)
- **Long-term memory**: External vector stores queried via MIPS

This architecture allows agents to reference historical information and domain knowledge that would never fit in a context window.

### Performance Considerations
Real-world RAG implementations show that document retrieval can become a bottleneck at scale. In the Hugging Face RAG implementation:
- Naive approaches using `torch.distributed` took 3.4+ seconds per retrieval with 4 GPUs
- Optimized implementations using Ray with 4 retrieval processes reduced this to 1.66 seconds
- **For AI PMs**: A 2x speedup in retrieval directly translates to 2x faster response times for end users

The bottleneck occurs because the document index is often too large for each training/inference worker to load independently, requiring careful architectural decisions about where indexes live and how queries are distributed.

## Product / Interview Angle

**In product discussions**, you'll need to make decisions about:
- Which vector database to use (Pinecone, Weaviate, Chroma, or self-hosted options like FAISS)
- How often to update your index as new information arrives
- What chunk size to use when splitting documents (longer chunks = more context, but potentially less precise retrieval)
- Whether to use hybrid search (combining vector similarity with keyword matching)

**Interview questions might include:**

*"You're building a customer support chatbot that needs to reference 10,000 internal documentation pages. How would you architect the system?"*
- **Strong answer**: Discusses using [[rag]] with a vector database, mentions chunking strategy, explains the tradeoff between retrieval precision and context length, considers update frequency for the knowledge base

*"Your RAG system is returning irrelevant results 30% of the time. How do you debug this?"*
- **Strong answer**: Checks embedding model quality, examines chunk boundaries, tests MIPS top-k parameter, considers whether the query and document embeddings use the same model, discusses hybrid search as a fallback

*"What's the difference between semantic search and keyword search, and when would you use each?"*
- **Strong answer**: Explains that semantic search uses embeddings and MIPS to find conceptually similar content even with different wording, while keyword search matches exact terms. Proposes hybrid approaches for production systems to capture both broad semantic matches and specific technical terms.

## Related

- [[rag]] — Vector databases provide the retrieval component that makes RAG systems work
- [[external_knowledge_retrieval]] — The broader pattern of augmenting LLMs with external information sources
- [[semantic_search]] — The search paradigm enabled by vector embeddings and MIPS algorithms
- [[long_term_memory]] — How AI agents overcome context window limitations using persistent vector storage