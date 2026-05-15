"""
extract.py - Extract text from raw source files into .extracted.txt files.

Text formats (PDF, DOCX, TXT, MD) are handled locally without any API call.
Images (PNG, JPG, WEBP) are sent to the configured vision-capable LLM.

Usage:
  python scripts/extract.py --all
  python scripts/extract.py --file raw/01_job_descriptions/google_jd.pdf
  python scripts/extract.py --dir  raw/02_ai_concepts/
"""

import argparse
import sys
from pathlib import Path

from llm import describe_image

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> None:
        return None


load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "raw"

TEXT_FORMATS = {".pdf", ".docx", ".txt", ".md"}
IMAGE_FORMATS = {".png", ".jpg", ".jpeg", ".webp"}
SUPPORTED = TEXT_FORMATS | IMAGE_FORMATS


def extract_pdf(path: Path) -> str:
    from pypdf import PdfReader

    reader = PdfReader(str(path))
    pages = [p.extract_text() or "" for p in reader.pages]
    text = "\n\n".join(pages).strip()
    if not text:
        raise ValueError("pypdf extracted no text; this may be a scanned PDF.")
    return text


def extract_docx(path: Path) -> str:
    from docx import Document

    doc = Document(str(path))
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


def extract_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="gb18030")


def extract_image(path: Path) -> str:
    prompt = (
        "Describe this image in detail for a knowledge base about AI Product "
        "Management. If it shows a diagram, architecture, or flowchart, explain "
        "all components and their relationships. If it's a screenshot, describe "
        "the UI and its purpose. Be thorough - this description will be used to "
        "generate a wiki article."
    )
    return describe_image(path, prompt, max_tokens=1500)


def extract_file(path: Path) -> Path | None:
    suffix = path.suffix.lower()

    if path.name.endswith(".extracted.txt") or path.name.endswith(".summary.json"):
        return None
    if suffix not in SUPPORTED:
        return None

    out_path = path.with_name(path.stem + ".extracted.txt")
    if out_path.exists():
        print(f"  [skip] already extracted: {path.name}")
        return out_path

    print(f"  Extracting [{suffix}]: {path.relative_to(BASE_DIR)}")

    try:
        if suffix == ".pdf":
            text = extract_pdf(path)
        elif suffix == ".docx":
            text = extract_docx(path)
        elif suffix in IMAGE_FORMATS:
            print("    (calling vision LLM...)")
            text = extract_image(path)
        else:
            text = extract_text(path)

        header = (
            f"[Extracted from: {path.name}]\n"
            f"[Original format: {suffix}]\n"
            f"{'-' * 60}\n\n"
        )
        out_path.write_text(header + text, encoding="utf-8")
        print(f"    -> {out_path.name} ({len(text):,} chars)")
        return out_path
    except Exception as e:
        print(f"  [ERROR] {path.name}: {e}")
        return None


def collect_targets(args) -> list[Path]:
    if args.all:
        root = RAW_DIR
    elif args.file:
        return [Path(args.file)]
    else:
        root = Path(args.dir)

    return [
        p for p in sorted(root.rglob("*"))
        if p.is_file()
        and p.suffix.lower() in SUPPORTED
        and not p.name.endswith(".extracted.txt")
        and not p.name.endswith(".summary.json")
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract text from raw source files")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true", help="Extract all files in raw/")
    group.add_argument("--file", metavar="PATH", help="Extract a single file")
    group.add_argument("--dir", metavar="DIR", help="Extract all files in a directory")
    args = parser.parse_args()

    targets = collect_targets(args)
    if not targets:
        print("No files to extract.")
        sys.exit(0)

    print(f"\nExtracting {len(targets)} file(s)...\n")
    done = sum(1 for p in targets if extract_file(p) is not None)
    print(f"\nDone. {done}/{len(targets)} files extracted.")
    print("Next step: python scripts/build_wiki.py --all")


if __name__ == "__main__":
    main()
