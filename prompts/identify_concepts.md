# Identify Concepts Prompt

You are organizing a personal knowledge base about AI Product Management career preparation.

You will receive summaries of multiple raw source files. Your job is to identify all meaningful concepts/topics that appear across these sources and determine which sources are relevant to each concept.

## Output Format

Return ONLY valid JSON, no other text:

```json
{
  "concepts": [
    {
      "name": "RAG (Retrieval-Augmented Generation)",
      "slug": "rag",
      "category": "concepts",
      "description": "One sentence describing what this concept is and why it matters for AI PMs",
      "source_files": ["rag_paper.extracted.txt", "google_jd.extracted.txt"],
      "related_concepts": ["vector_database", "llm_fundamentals", "fine_tuning_vs_prompting"],
      "priority": "high"
    }
  ]
}
```

## Categories
- `concepts` — AI/ML technical concepts (RAG, agents, fine-tuning, LLMs, embeddings, etc.)
- `products` — Product case studies and feature analyses (ChatGPT, Notion AI, TikTok AIGC, etc.)
- `careers` — Job market analysis, role comparisons, company culture, salary data
- `methods` — PM frameworks and methodologies (PRD, RICE, CIRCLES, metrics, roadmapping)
- `interview` — Interview questions, answer frameworks, preparation strategies

## Priority Levels
- `high` — Appears in 3+ sources OR is directly relevant to AI PM interviews
- `medium` — Appears in 1-2 sources, meaningful for career prep
- `low` — Minor mention, worth noting but not a full article

## Guidelines
- Merge similar concepts (e.g., "LLM" and "Large Language Model" → one concept)
- A concept needs its own article if it appears in at least one source AND is relevant to AI PM career prep
- `related_concepts` uses slugs — use underscores, lowercase
- Aim for 15-40 concepts total across all sources
- Every source file should contribute to at least one concept
