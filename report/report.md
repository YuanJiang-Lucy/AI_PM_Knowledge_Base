# INDENG 231 — Project 2: LLM-Powered Personal Knowledge Base

**Author:** Yuan Jiang | **Date:** May 2026 | **Topic:** AI Product Management Career Preparation

---

## 1. What I Built

I built an end-to-end LLM-powered knowledge base system inspired by Andrej Karpathy's personal wiki workflow. The system automatically compiles raw source materials into a structured, interlinked wiki and supports natural-language Q&A against the compiled knowledge.

### System Architecture

The pipeline has four stages:

```
raw/  ──►  extract.py  ──►  build_wiki.py  ──►  wiki/
(22 sources)  (text extraction)  (LLM compilation)   (72 articles)
                                                          │
                                               ask.py ◄──┘──► lint.py
                                             (Q&A queries)  (health check)
```

**Stage 1 — Collection (`collect.py`):** A URL-fetching script that scrapes web articles, strips boilerplate using BeautifulSoup, and saves raw `.txt` files with source metadata. PDFs, DOCX files, and images can also be dropped directly into `raw/`.

**Stage 2 — Extraction (`extract.py`):** A format-agnostic extractor that dispatches by file type: `pypdf` for PDFs, `python-docx` for Word documents, plain read for `.txt`, and Claude Vision (base64) for images. Outputs `.extracted.txt` files alongside originals without modifying the source.

**Stage 3 — LLM Compilation (`build_wiki.py`):** The core engine, implemented as a two-pass pipeline using the Anthropic Claude API (`claude-sonnet-4-5`):
- **Pass 1** calls Claude once per source to produce a structured `.summary.json` (title, key concepts, category hint, tags). Results are cached to avoid re-processing.
- **Pass 2a** sends all summaries together in a single prompt, asking Claude to identify 30–40 cross-source concepts and assign each to a category (`concepts`, `products`, `careers`, `methods`, `interview`).
- **Pass 2b** writes one wiki article per concept, pulling relevant source texts as grounding context. Each article follows a fixed template with YAML frontmatter, structured sections, and `[[WikiLinks]]` to related articles.
- **Pass 3** auto-generates `wiki/index.md` listing all articles by category.

**Stage 4 — Query & Audit:** `ask.py` loads `index.md` plus the top keyword-scored articles as context, then calls Claude to answer questions with inline citations. `lint.py` implements an LLM-as-judge health check: it sends the full wiki to Claude and receives a structured JSON report covering health score, missing topics, broken links, thin articles, and inconsistencies.

### Technical Stack

- **LLM:** Anthropic Claude (`claude-sonnet-4-5`) via the `anthropic` Python SDK
- **Libraries:** `pypdf`, `python-docx`, `Pillow`, `requests`, `BeautifulSoup4`, `python-dotenv`
- **Resilience:** Exponential backoff retry logic (up to 4 retries: 3s → 8s → 20s → 40s) for handling network interruptions during long compilation runs

---

## 2. Knowledge Topic

The knowledge base focuses on **AI Product Management career preparation** — specifically designed for a graduate student targeting AI PM roles at US/China tech companies.

**22 raw source files** were collected across 5 categories:

| Category | Files | Examples |
|---|---|---|
| Job Descriptions | 1 PDF | 9 AI PM JDs from Google, ByteDance, Salesforce, etc. |
| AI Concepts | 7 (1 PDF + 6 txt) | "Attention Is All You Need," InstructGPT, Lilian Weng's agent survey, RAG paper |
| Product Cases | 6 txt | ChatGPT evolution, Cursor growth story, Humane AI Pin failure, Perplexity, Xiaohongshu AI |
| PM Methodology | 5 (1 DOCX + 4 txt) | CIRCLES framework, North Star metrics, Product Sense, DS-to-PM transition |
| Interview Questions | 3 (2 DOCX + 1 txt) | US/China AI PM interview question banks |

The compiled wiki covers topics ranging from transformer architecture and RLHF tradeoffs to CIRCLES framework, product-led growth, and behavioral interview strategies — providing both technical depth and interview-practical framing.

---

## 3. What Worked

**Cross-source synthesis was the standout result.** The two-pass approach — summarizing sources first, then identifying concepts across all summaries — produced articles that genuinely synthesized multiple sources. For example, the `rlhf.md` article drew from the InstructGPT paper, the job description requirements, and interview question banks simultaneously, producing an answer that a single-source approach could not generate.

**Q&A quality was strong.** The keyword-retrieval context loading proved effective: when asked *"What are the key RLHF tradeoffs an AI PM should know?"*, the system retrieved the correct articles and produced a structured answer citing KL divergence penalties, the 1.3B vs 175B parameter comparison, and three actionable product decisions — all grounded in source material.

**LLM-as-judge provided genuine signal.** The `lint.py` health check returned a 78/100 score with specific, actionable findings: it correctly identified 6 pairs of near-duplicate articles created by separate compilation runs, 8 missing cross-links, and 5 thin articles. This required no manual inspection.

**The cached pipeline made iteration practical.** Because Pass 1 summaries and Pass 2b articles are cached on disk, re-running after a network failure resumes exactly where it left off. This was essential given connection instability during 38+ sequential API calls.

---

## 4. What I Would Further Improve

**Deduplication in Pass 2a.** The most significant issue was duplicate articles — `context_window.md` and `context_windows.md`, `north_star_metric.md` and `north_star_metrics.md`, etc. — created when multiple compilation runs identified the same concept under slightly different names. A slug-normalization step (fuzzy matching against existing articles before writing) would prevent this. The lint health check successfully detected these, demonstrating that the audit layer works, but prevention is better than detection.

**Smarter context retrieval in `ask.py`.** The current keyword-overlap scoring is fast but imprecise — it misses semantic matches (e.g., "alignment" matching `rlhf.md` without the exact word). Replacing it with embedding-based retrieval (a small local model or the Anthropic embeddings API) would significantly improve recall on nuanced questions.

**Incremental updates.** Currently, adding a new raw source requires re-running the full Pass 2a concept identification across all sources. A delta approach — summarizing only new sources and merging their concepts into the existing map — would make the system practical for ongoing use as new articles and papers are collected.

**Richer source types.** The current pipeline handles text well but image content is described rather than indexed. Adding OCR for diagram labels and structured extraction for tables (e.g., salary data from JDs) would improve coverage for visually-presented information.

**Evaluation framework.** The lint health score is a useful proxy but it is self-referential — Claude is judging content Claude generated. A small held-out question set with ground-truth answers drawn directly from source documents would give a more objective measure of retrieval and synthesis quality.
