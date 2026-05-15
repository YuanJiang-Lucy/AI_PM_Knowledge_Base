# AI PM Knowledge Base

An LLM-powered personal knowledge base for AI Product Management interview preparation, inspired by Andrej Karpathy's personal wiki workflow.

Raw source materials (papers, articles, job descriptions, interview guides) are automatically compiled by Claude into a structured, interlinked wiki. The result can be queried with natural-language questions and audited for quality.

## How It Works

```
raw/  →  extract.py  →  build_wiki.py  →  wiki/  →  ask.py / lint.py
```

1. **collect.py** — Fetch a web article by URL and save it to `raw/`
2. **extract.py** — Extract plain text from PDFs, DOCX, TXT, and images (Claude Vision)
3. **build_wiki.py** — Two-pass LLM compilation: summarize each source → identify cross-source concepts → write one wiki article per concept with `[[WikiLinks]]`
4. **ask.py** — Answer questions against the wiki with inline source citations
5. **lint.py** — LLM-as-judge health check: returns a health score, missing topics, broken links, and duplicate articles

## Knowledge Base Contents

22 raw source files compiled into 72 wiki articles across 5 modules:

| Module | Articles | Topics |
|--------|----------|--------|
| `concepts/` | 38 | Transformer, RLHF, RAG, LLM Agents, Prompt Engineering, CoT... |
| `products/` | 11 | ChatGPT, Cursor, Perplexity, Humane AI Pin, GenAI market... |
| `methods/` | 14 | CIRCLES, North Star Metrics, RICE, 0-to-1, PLG... |
| `careers/` | 4 | AI PM roles, DS-to-PM transition, technical PM skills... |
| `interview/` | 5 | AI PM interview prep, STAR/SPSIL frameworks, product sense... |

## Setup

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Configure API key**

Copy `.env.example` to `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=sk-ant-...
ANTHROPIC_MODEL=claude-sonnet-4-5
```

**3. Add source materials**

Place your raw files into `raw/` subdirectories, or fetch web articles:
```bash
python scripts/collect.py --url "https://example.com/article" --category 02_ai_concepts
```

**4. Build the wiki**
```bash
python scripts/extract.py --all       # extract text from all raw files
python scripts/build_wiki.py --all    # compile wiki (resumable on failure)
```

**5. Ask questions**
```bash
python scripts/ask.py "What are the key RLHF tradeoffs an AI PM should know?" --save
python scripts/ask.py --interactive
```

**6. Run health check**
```bash
python scripts/lint.py
```

## Project Structure

```
├── raw/                    # Source materials (PDFs, DOCX, TXT, images)
│   ├── 01_job_descriptions/
│   ├── 02_ai_concepts/
│   ├── 03_product_cases/
│   ├── 04_pm_methodology/
│   └── 05_interview_questions/
├── wiki/                   # LLM-compiled wiki articles
│   ├── concepts/
│   ├── products/
│   ├── methods/
│   ├── careers/
│   ├── interview/
│   ├── outputs/            # Saved Q&A answers and lint reports
│   └── index.md
├── scripts/
│   ├── collect.py
│   ├── extract.py
│   ├── build_wiki.py
│   ├── ask.py
│   ├── lint.py
│   └── llm.py              # Anthropic API adapter with retry logic
├── prompts/                # System prompts for each LLM step
├── report/                 # Project report (INDENG 231)
├── .env.example
└── requirements.txt
```

## Notes

- `wiki/` is fully LLM-generated — do not edit articles manually
- The build pipeline is resumable: re-run `build_wiki.py --build` after any failure to continue from where it left off
- `.env` is gitignored; never commit your API key
