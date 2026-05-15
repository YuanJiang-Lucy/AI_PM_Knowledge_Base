"""
build_wiki.py  —  Compile raw/ extracted text into a linked wiki via an LLM API.

Two-pass process:
  Pass 1  Per-source summarization  →  raw/xxx.summary.json
  Pass 2a Cross-source concept ID   →  concept_map (in memory)
  Pass 2b Write article per concept →  wiki/{category}/{slug}.md
  Pass 3  Build wiki/index.md

Usage:
  python scripts/build_wiki.py --all        # full pipeline
  python scripts/build_wiki.py --summarize  # Pass 1 only
  python scripts/build_wiki.py --build      # Pass 2+3 only (re-uses existing summaries)
"""

import re, sys, json, argparse, time
from pathlib import Path
from datetime import datetime

from llm import call_llm

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> None:
        return None

load_dotenv()

BASE_DIR    = Path(__file__).resolve().parent.parent
RAW_DIR     = BASE_DIR / "raw"
WIKI_DIR    = BASE_DIR / "wiki"
PROMPTS_DIR = BASE_DIR / "prompts"

WIKI_CATEGORIES = ["concepts", "products", "careers", "methods", "interview", "outputs"]


# ── helpers ───────────────────────────────────────────────────────────────────

def load_prompt(name: str) -> str:
    return (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8")


def parse_json(text: str) -> dict | list:
    """Extract JSON from an LLM response (may be wrapped in markdown code blocks)."""
    # Strip markdown code fences (opening and closing)
    clean = re.sub(r"```(?:json)?", "", text).strip().strip("`").strip()
    try:
        return json.loads(clean)
    except json.JSONDecodeError:
        pass
    # Try extracting the outermost {...} or [...]
    for pattern in [r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", r"\[.*?\]", r"\{.*\}", r"\[.*\]"]:
        m = re.search(pattern, text, re.DOTALL)
        if m:
            try:
                return json.loads(m.group())
            except json.JSONDecodeError:
                continue
    raise ValueError(f"Could not parse JSON from response:\n{text[:300]}")


def get_source_files() -> list[Path]:
    """Return all .extracted.txt files in raw/, sorted."""
    return sorted(RAW_DIR.rglob("*.extracted.txt"))


# ── Pass 1: summarize ─────────────────────────────────────────────────────────

def summarize_source(extracted_path: Path) -> dict:
    """Call the configured LLM to summarize one extracted source. Returns summary dict."""
    summary_path = extracted_path.with_suffix("").with_suffix(".summary.json")

    if summary_path.exists():
        print(f"  [cached] {extracted_path.name}")
        return json.loads(summary_path.read_text(encoding="utf-8"))

    print(f"  Summarizing: {extracted_path.relative_to(BASE_DIR)}")
    content = extracted_path.read_text(encoding="utf-8")

    # Trim to ~10k chars to stay within context
    if len(content) > 10000:
        content = content[:10000] + "\n\n[... content truncated for summarization ...]"

    system = load_prompt("summarize")
    user   = f"## Source File\n{extracted_path.name}\n\n## Content\n{content}"

    try:
        raw = call_llm(system, user, max_tokens=1200)
        parsed = parse_json(raw)
        if isinstance(parsed, list):
            parsed = parsed[0] if parsed else {}
        if not isinstance(parsed, dict):
            raise ValueError(f"Expected dict, got {type(parsed).__name__}")
        summary = parsed
    except Exception as e:
        print(f"  [WARN] Falling back to minimal summary for {extracted_path.name}: {e}")
        summary = {
            "title": extracted_path.stem,
            "source_type": "article",
            "summary": content[:500],
            "key_concepts": [],
            "category_hint": "concepts",
            "key_quotes": [],
            "companies_mentioned": [],
            "tags": [],
        }

    summary["_source_file"] = extracted_path.name

    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2),
                            encoding="utf-8")
    print(f"    -> {summary_path.name}")
    return summary


def pass1_summarize(sources: list[Path]) -> list[dict]:
    """Run Pass 1 on all sources. Returns list of summary dicts."""
    print(f"\n{'='*60}")
    print(f"PASS 1: Summarizing {len(sources)} source(s)")
    print(f"{'='*60}\n")
    summaries = [summarize_source(p) for p in sources]
    print(f"\nPass 1 complete — {len(summaries)} summaries ready.\n")
    return summaries


# ── Pass 2a: identify concepts ────────────────────────────────────────────────

def pass2a_identify_concepts(summaries: list[dict]) -> list[dict]:
    """Ask the configured LLM to identify all concepts across all summaries."""
    print(f"{'='*60}")
    print(f"PASS 2a: Identifying concepts across {len(summaries)} sources")
    print(f"{'='*60}\n")

    system = load_prompt("identify_concepts")
    user   = (f"Here are summaries of {len(summaries)} source files.\n\n"
              + json.dumps(summaries, ensure_ascii=False, indent=2))

    raw      = call_llm(system, user, max_tokens=8192)
    result   = parse_json(raw)
    concepts = result.get("concepts", result) if isinstance(result, dict) else result
    # Filter out any non-dict items
    concepts = [c for c in concepts if isinstance(c, dict)]

    print(f"  Identified {len(concepts)} concept(s):")
    for c in concepts:
        print(f"    [{c.get('category','?'):10s}] {c.get('name','?')}")
    print()
    return concepts


# ── Pass 2b: write articles ───────────────────────────────────────────────────

def load_source_texts(source_files: list[str]) -> str:
    """Load the full extracted text of listed source files."""
    parts = []
    for fname in source_files:
        # Search for the file anywhere in raw/
        matches = list(RAW_DIR.rglob(fname))
        if not matches:
            continue
        text = matches[0].read_text(encoding="utf-8")
        # Trim long sources
        if len(text) > 5000:
            text = text[:5000] + "\n[... truncated ...]"
        parts.append(f"## {fname}\n{text}")
    return "\n\n---\n\n".join(parts)


def write_article(concept: dict, today: str) -> Path:
    """Write one wiki article for a concept."""
    slug     = concept.get("slug", re.sub(r"[^\w]", "_", concept["name"].lower()))
    category = concept.get("category", "concepts")
    sources  = concept.get("source_files", [])

    out_path = WIKI_DIR / category / f"{slug}.md"
    if out_path.exists():
        print(f"  [skip] already exists: {out_path.relative_to(BASE_DIR)}")
        return out_path

    print(f"  Writing [{category}]: {slug}.md")

    source_texts = load_source_texts(sources)
    related      = concept.get("related_concepts", [])

    system = load_prompt("write_article")
    user   = (
        f"## Concept\n"
        f"Name: {concept['name']}\n"
        f"Description: {concept.get('description', '')}\n"
        f"Related concepts: {', '.join(f'[[{r}]]' for r in related)}\n"
        f"Today's date: {today}\n\n"
        f"## Source Texts\n{source_texts if source_texts else '(No source texts found — write based on concept description)'}"
    )

    article = call_llm(system, user, max_tokens=2048)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(article, encoding="utf-8")
    print(f"    → {out_path.relative_to(BASE_DIR)}")
    return out_path


def pass2b_write_articles(concepts: list[dict]) -> list[Path]:
    """Write wiki articles for all concepts."""
    today    = datetime.now().strftime("%Y-%m-%d")
    # Sort: high priority first
    priority = {"high": 0, "medium": 1, "low": 2}
    ordered  = sorted(concepts, key=lambda c: priority.get(c.get("priority", "medium"), 1))

    print(f"{'='*60}")
    print(f"PASS 2b: Writing {len(ordered)} wiki article(s)")
    print(f"{'='*60}\n")

    paths = []
    for c in ordered:
        paths.append(write_article(c, today))
        time.sleep(1)
    print(f"\nPass 2b complete — {len(paths)} articles written.\n")
    return paths


# ── Pass 3: build index ───────────────────────────────────────────────────────

def build_index() -> None:
    """Generate wiki/index.md from all current wiki articles."""
    print(f"{'='*60}")
    print("PASS 3: Building wiki/index.md")
    print(f"{'='*60}\n")

    entries: dict[str, list[str]] = {}
    for p in sorted(WIKI_DIR.rglob("*.md")):
        if p.name == "index.md":
            continue
        cat = p.parent.name
        if cat == "wiki":
            cat = "uncategorized"
        heading = next(
            (l.lstrip("#").strip() for l in p.read_text(encoding="utf-8").splitlines()
             if l.startswith("#")),
            p.stem,
        )
        entries.setdefault(cat, []).append(f"- [[{p.stem}]] — {heading}")

    sections = []
    for cat in WIKI_CATEGORIES:
        if cat in entries:
            sections.append(f"## {cat.capitalize()}\n" + "\n".join(entries[cat]))

    total    = sum(len(v) for v in entries.values())
    index_md = (
        f"# AI PM Knowledge Base — Index\n\n"
        f"*Last compiled: {datetime.now().strftime('%Y-%m-%d %H:%M')} — {total} articles*\n\n"
        f"> This index is auto-maintained by build_wiki.py. "
        f"Use `ask.py` to query the knowledge base.\n\n"
        + "\n\n".join(sections)
    )

    (WIKI_DIR / "index.md").write_text(index_md, encoding="utf-8")
    print(f"  index.md updated — {total} articles\n")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compile raw/ extracted text into linked wiki/ articles"
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--all",       action="store_true", help="Run full pipeline")
    mode.add_argument("--summarize", action="store_true", help="Pass 1 only: summarize sources")
    mode.add_argument("--build",     action="store_true", help="Pass 2+3: build wiki from existing summaries")
    args = parser.parse_args()

    sources = get_source_files()
    if not sources:
        print("No .extracted.txt files found in raw/.")
        print("Run `python scripts/extract.py --all` first.")
        sys.exit(1)

    if args.all or args.summarize:
        summaries = pass1_summarize(sources)
    else:
        # Load existing summaries
        summaries = []
        for p in sources:
            sp = p.with_suffix("").with_suffix(".summary.json")
            if sp.exists():
                s = json.loads(sp.read_text(encoding="utf-8"))
                s["_source_file"] = p.name
                summaries.append(s)
        if not summaries:
            print("No .summary.json files found. Run with --all or --summarize first.")
            sys.exit(1)
        print(f"Loaded {len(summaries)} cached summaries.\n")

    if args.all or args.build:
        concepts = pass2a_identify_concepts(summaries)
        pass2b_write_articles(concepts)
        build_index()

    print("="*60)
    print("Done. Run `python scripts/ask.py --interactive` to query the wiki.")
    print("="*60)


if __name__ == "__main__":
    main()
