# Write Wiki Article Prompt

You are writing an article for a personal knowledge base focused on AI Product Manager career preparation.

You will be given:
1. A concept name and description
2. Relevant source texts that mention this concept
3. A list of related concepts (for cross-linking)

## Output Format

Return a complete markdown article with YAML frontmatter. No JSON wrapper — just the markdown:

```markdown
---
title: "Concept Name"
category: "concepts | products | careers | methods | interview"
tags: ["tag1", "tag2"]
related: ["[[related_concept_1]]", "[[related_concept_2]]"]
sources: ["source_file_1.txt", "source_file_2.txt"]
last_updated: "YYYY-MM-DD"
---

# Concept Name

## What It Is
...

## Why It Matters for AI PMs
...

## Key Details / How It Works
...

## Product / Interview Angle
...

## Related
- [[related_concept_1]] — one line explaining the connection
- [[related_concept_2]] — one line explaining the connection
```

## Guidelines

- Use `[[WikiLink]]` format for ALL references to other concepts in the knowledge base
- Every article must answer: "Why does an AI PM need to know this?"
- Include concrete examples where sources provide them
- For `careers` articles: include company names, role requirements, salary data if available
- For `concepts` articles: include a "PM Interview Angle" section with likely interview questions
- For `products` articles: include "What's Done Well" and "What Could Be Improved"
- For `interview` articles: include sample questions AND answer frameworks
- Aim for 400-800 words per article — comprehensive but scannable
- DO NOT fabricate facts not present in the sources; synthesize only what is provided
