"""
collect.py  —  Fetch a URL and save it as a raw source file in raw/.

Usage:
  python scripts/collect.py --url https://arxiv.org/abs/1706.03762 --category 02_ai_concepts
  python scripts/collect.py --url https://some-article.com/post  --category 03_product_cases
  python scripts/collect.py --urls urls.txt --category 02_ai_concepts   # batch from file

The script fetches the page, strips boilerplate, and saves a clean .txt
file into raw/<category>/. You can then run build_wiki.py to turn it into
a wiki article.
"""

import os, re, sys, argparse
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> None:
        return None

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR  = BASE_DIR / "raw"

CATEGORIES = [
    "01_job_descriptions",
    "02_ai_concepts",
    "03_product_cases",
    "04_pm_methodology",
    "05_interview_questions",
    "06_personal_materials",
]

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; KnowledgeBaseBot/1.0)"}


# ── fetch helpers ─────────────────────────────────────────────────────────────

def fetch_page(url: str) -> str:
    """Fetch URL and return cleaned plain text."""
    resp = requests.get(url, timeout=20, headers=HEADERS)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    # Remove noise tags
    for tag in soup(["script", "style", "nav", "footer", "header",
                     "aside", "form", "iframe", "noscript"]):
        tag.decompose()

    # Try to find main content block first
    main = (soup.find("article") or soup.find("main") or
            soup.find(id=re.compile(r"content|article|post", re.I)) or
            soup.find(class_=re.compile(r"content|article|post|body", re.I)) or
            soup.body)

    text = main.get_text(separator="\n", strip=True) if main else soup.get_text()

    # Collapse blank lines
    lines = [l.strip() for l in text.splitlines()]
    cleaned = "\n".join(l for l in lines if l)
    return cleaned


def url_to_filename(url: str) -> str:
    """Turn a URL into a safe filename stem."""
    parsed = urlparse(url)
    parts  = [parsed.netloc.replace("www.", "")]
    path   = parsed.path.strip("/").replace("/", "_")
    if path:
        parts.append(path[:60])
    stem = "_".join(parts)
    stem = re.sub(r"[^\w\-]", "_", stem)
    return stem[:80] or "article"


# ── save ──────────────────────────────────────────────────────────────────────

def save_raw(content: str, filename: str, category: str) -> Path:
    target_dir = RAW_DIR / category
    target_dir.mkdir(parents=True, exist_ok=True)
    out_path = target_dir / f"{filename}.txt"

    # Avoid overwriting — append timestamp if collision
    if out_path.exists():
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = target_dir / f"{filename}_{ts}.txt"

    out_path.write_text(content, encoding="utf-8")
    return out_path


# ── CLI ───────────────────────────────────────────────────────────────────────

def process_url(url: str, category: str) -> None:
    print(f"  Fetching: {url}")
    try:
        text     = fetch_page(url)
        header   = f"Source URL: {url}\nFetched: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        filename = url_to_filename(url)
        out      = save_raw(header + text, filename, category)
        print(f"  Saved → {out.relative_to(BASE_DIR)}  ({len(text):,} chars)")
    except Exception as e:
        print(f"  [ERROR] {url}: {e}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch URLs and save as raw source files")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--url",  help="Single URL to fetch")
    src.add_argument("--urls", metavar="FILE",
                     help="Text file with one URL per line")
    parser.add_argument("--category", required=True,
                        choices=CATEGORIES,
                        help="Target raw/ subdirectory")
    args = parser.parse_args()

    if args.url:
        urls = [args.url]
    else:
        path = Path(args.urls)
        if not path.exists():
            print(f"File not found: {path}")
            sys.exit(1)
        urls = [l.strip() for l in path.read_text(encoding="utf-8").splitlines()
                if l.strip() and not l.startswith("#")]

    print(f"\nCollecting {len(urls)} URL(s) → raw/{args.category}/\n")
    for url in urls:
        process_url(url, args.category)

    print("\nDone. Run `python scripts/extract.py --all`, then `python scripts/build_wiki.py --all`.")


if __name__ == "__main__":
    main()
