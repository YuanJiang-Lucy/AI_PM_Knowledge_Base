"""
ask.py  —  Ask questions against the wiki knowledge base.

Usage:
  python scripts/ask.py "What skills do ByteDance AI PM roles require?"
  python scripts/ask.py "Compare RAG vs fine-tuning" --save
  python scripts/ask.py --interactive
"""

import sys, argparse, re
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

# ── helpers ───────────────────────────────────────────────────────────────────

def load_prompt(name: str) -> str:
    return (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8")


def score(content: str, question: str) -> int:
    words = {w for w in re.split(r"\W+", question.lower()) if len(w) > 3}
    lower = content.lower()
    return sum(1 for w in words if w in lower)


def load_wiki_context(question: str, max_articles: int = 10) -> str:
    """
    Load context for answering the question:
    1. Always include index.md
    2. Include top-scoring articles by keyword overlap
    """
    parts: list[str] = []

    index = WIKI_DIR / "index.md"
    if index.exists():
        parts.append(f"## index.md\n{index.read_text(encoding='utf-8')}")

    articles = [p for p in WIKI_DIR.rglob("*.md") if p.name != "index.md"]
    scored   = sorted(
        ((score(p.read_text(encoding="utf-8"), question), p) for p in articles),
        reverse=True,
    )

    added = 0
    for s, p in scored:
        if added >= max_articles:
            break
        if s == 0 and added > 0:
            break
        rel = p.relative_to(WIKI_DIR)
        parts.append(f"## {rel}\n{p.read_text(encoding='utf-8')}")
        added += 1

    return "\n\n---\n\n".join(parts)


def answer(question: str) -> str:
    system = load_prompt("ask")
    ctx    = load_wiki_context(question)
    user   = f"## Question\n{question}\n\n## Wiki Context\n{ctx}"

    return call_llm(system, user, max_tokens=2000)


def save_output(question: str, response: str) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = re.sub(r"[^\w]", "_", question.lower())[:50]
    path = OUTPUT_DIR / f"{ts}_{slug}.md"
    path.write_text(
        f"---\nquestion: \"{question}\"\ndate: \"{datetime.now().strftime('%Y-%m-%d')}\"\n---\n\n"
        f"# Q: {question}\n\n{response}",
        encoding="utf-8",
    )
    return path


# ── CLI ───────────────────────────────────────────────────────────────────────

def check_wiki() -> bool:
    articles = list(WIKI_DIR.rglob("*.md"))
    if not articles:
        print("Wiki is empty. Run `python scripts/build_wiki.py --all` first.")
        return False
    return True


def run_single(question: str, save: bool) -> None:
    print(f"\nQ: {question}\n{'─'*60}\n")
    result = answer(question)
    print(result)
    if save:
        out = save_output(question, result)
        print(f"\n{'─'*60}\nSaved → {out.relative_to(BASE_DIR)}")


def run_interactive() -> None:
    print("\n=== AI PM Knowledge Base — Q&A ===")
    print("Enter your question. Append '--save' to save the answer.")
    print("Type 'exit' to quit.\n")
    while True:
        try:
            q = input("Q: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!"); break
        if not q:
            continue
        if q.lower() in {"exit", "quit"}:
            print("Bye!"); break
        save = q.endswith("--save")
        if save:
            q = q[:-6].strip()
        result = answer(q)
        print(f"\n{result}\n{'─'*60}\n")
        if save:
            out = save_output(q, result)
            print(f"Saved → {out.relative_to(BASE_DIR)}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask questions against the wiki")
    parser.add_argument("question",      nargs="?",          help="Question to ask")
    parser.add_argument("--save",        action="store_true", help="Save answer to wiki/outputs/")
    parser.add_argument("--interactive", "-i", action="store_true", help="Interactive mode")
    args = parser.parse_args()

    if not check_wiki():
        sys.exit(1)

    if args.interactive:
        run_interactive()
    elif args.question:
        run_single(args.question, args.save)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
