"""
lint.py  —  LLM health check over the wiki.

Finds: missing topics, broken links, inconsistencies, thin articles, orphans.
Saves a report to wiki/outputs/lint_report_YYYYMMDD.md

Usage:
  python scripts/lint.py
"""

import sys, json, re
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
WIKI_DIR    = BASE_DIR / "wiki"
PROMPTS_DIR = BASE_DIR / "prompts"
OUTPUT_DIR  = WIKI_DIR / "outputs"

def load_prompt(name: str) -> str:
    return (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8")


def parse_json(text: str) -> dict:
    clean = re.sub(r"```(?:json)?\s*", "", text).strip().rstrip("`").strip()
    try:
        return json.loads(clean)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, re.DOTALL)
        if m:
            try:
                return json.loads(m.group())
            except json.JSONDecodeError:
                pass
    return {"error": "Could not parse lint report JSON", "raw": text[:500]}


def load_all_articles() -> str:
    """Load all wiki articles as a single context string."""
    parts = []
    for p in sorted(WIKI_DIR.rglob("*.md")):
        rel = p.relative_to(WIKI_DIR)
        parts.append(f"## {rel}\n{p.read_text(encoding='utf-8')}")
    return "\n\n---\n\n".join(parts)


def format_report(data: dict) -> str:
    """Format the JSON lint report as a readable markdown document."""
    score   = data.get("health_score", "?")
    summary = data.get("summary", "")
    today   = datetime.now().strftime("%Y-%m-%d %H:%M")

    lines = [
        f"---\ntitle: Wiki Health Check\ndate: \"{today}\"\n---\n",
        f"# Wiki Health Check — {today}",
        f"\n**Health Score: {score}/100**\n",
        f"{summary}\n",
    ]

    def section(title: str, items: list, fmt) -> list[str]:
        if not items:
            return [f"## {title}\n_None found._\n"]
        return [f"## {title}\n"] + [fmt(i) for i in items] + [""]

    lines += section("Missing Topics", data.get("missing_topics", []),
        lambda i: f"- **{i.get('topic','?')}** `{i.get('priority','?')}` — {i.get('reason','')}")

    lines += section("Missing Links", data.get("missing_links", []),
        lambda i: f"- [[{i.get('from','?')}]] → [[{i.get('to','?')}]] — {i.get('reason','')}")

    lines += section("Inconsistencies", data.get("inconsistencies", []),
        lambda i: f"- {', '.join(f'[[{a}]]' for a in i.get('articles',[]))} — {i.get('issue','')}")

    lines += section("Thin Articles", data.get("thin_articles", []),
        lambda i: f"- [[{i.get('article','?')}]] — {i.get('issue','')}")

    orphans = data.get("orphan_articles", [])
    if orphans:
        lines += [f"## Orphan Articles\n" + "\n".join(f"- [[{a}]]" for a in orphans) + "\n"]
    else:
        lines += ["## Orphan Articles\n_None found._\n"]

    lines += section("Suggested New Articles", data.get("suggested_new_articles", []),
        lambda i: f"- **{i.get('title','?')}** `{i.get('category','?')}` — {i.get('reason','')}")

    return "\n".join(lines)


def main() -> None:
    articles = list(WIKI_DIR.rglob("*.md"))
    if not articles:
        print("Wiki is empty. Run `python scripts/build_wiki.py --all` first.")
        sys.exit(1)

    print(f"\nRunning health check on {len(articles)} wiki article(s)...\n")

    system  = load_prompt("lint")
    context = load_all_articles()
    user    = f"Please audit the following wiki:\n\n{context}"

    raw    = call_llm(system, user, max_tokens=3000)
    data   = parse_json(raw)
    report = format_report(data)

    # Print summary
    print(report)

    # Save
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ts       = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = OUTPUT_DIR / f"lint_report_{ts}.md"
    out_path.write_text(report, encoding="utf-8")
    print(f"\nFull report saved → {out_path.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()
