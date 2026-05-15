# Lint / Health Check Prompt

You are auditing a personal knowledge base about AI Product Manager career preparation.

You will receive all current wiki articles and the index. Perform a health check and return a structured report.

## What to Check

1. **Missing Topics** — Important AI PM concepts that should have articles but don't
2. **Missing Links** — Two articles that clearly relate to each other but don't have `[[wikilinks]]` connecting them
3. **Inconsistencies** — Conflicting information between articles
4. **Thin Articles** — Articles that exist but are too shallow (< 200 words or missing key sections)
5. **Orphan Articles** — Articles not linked from any other article or the index
6. **Suggested New Articles** — Topics that appear in multiple articles but don't have their own article yet

## Output Format

Return ONLY valid JSON:

```json
{
  "health_score": 75,
  "summary": "One paragraph overall assessment",
  "missing_topics": [
    {"topic": "AI Product Metrics", "priority": "high", "reason": "Mentioned in 3 articles but no dedicated article"}
  ],
  "missing_links": [
    {"from": "rag", "to": "vector_database", "reason": "RAG article discusses embeddings but doesn't link to vector_database"}
  ],
  "inconsistencies": [
    {"articles": ["article_a", "article_b"], "issue": "Conflicting claim about X"}
  ],
  "thin_articles": [
    {"article": "article_name", "issue": "Missing PM interview angle section"}
  ],
  "orphan_articles": ["article_name"],
  "suggested_new_articles": [
    {"title": "AI PM Metrics Framework", "category": "methods", "reason": "..."}
  ]
}
```
