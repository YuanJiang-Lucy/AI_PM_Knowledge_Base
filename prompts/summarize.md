# Summarize Source Prompt

You are building a personal knowledge base about AI Product Management career preparation.

A raw source file has been provided. Your job is to produce a structured summary that will later be used to identify cross-source concepts and write wiki articles.

## Output Format

Return ONLY valid JSON, no other text:

```json
{
  "title": "Short descriptive title of this source",
  "source_type": "jd | paper | article | case_study | note | image",
  "summary": "300-500 word summary of the key content",
  "key_concepts": ["concept1", "concept2", "..."],
  "category_hint": "careers | concepts | products | methods | interview",
  "key_quotes": ["most important quote or data point", "second most important"],
  "companies_mentioned": ["company1", "company2"],
  "tags": ["tag1", "tag2", "tag3"]
}
```

## Guidelines
- `summary`: Extract the most important information — what a reader needs to know
- `key_concepts`: List every AI/PM concept, framework, or tool mentioned (RAG, fine-tuning, RLHF, RICE, etc.)
- `category_hint`: Best guess at which wiki section this source belongs to
- `key_quotes`: Include specific numbers, requirements, or statements worth preserving verbatim
- Be concise but complete — this summary is the foundation for wiki article generation
