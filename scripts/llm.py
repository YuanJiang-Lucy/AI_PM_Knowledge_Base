"""
Small LLM adapter used by the knowledge-base scripts.
Uses Anthropic Claude exclusively.
"""

import base64
import os
import time
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> None:
        return None

_BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(_BASE_DIR / ".env", override=True)

_DEFAULT_MODEL = "claude-sonnet-4-5"
_MAX_RETRIES = 4
_RETRY_DELAYS = [3, 8, 20, 40]  # seconds between retries


def _client():
    import anthropic
    return anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def _model() -> str:
    return os.environ.get("ANTHROPIC_MODEL", _DEFAULT_MODEL)


def _call_with_retry(fn):
    """Call fn(), retrying on connection/API errors with backoff."""
    import anthropic
    for attempt, delay in enumerate(_RETRY_DELAYS, start=1):
        try:
            return fn()
        except (anthropic.APIConnectionError, anthropic.APIStatusError) as e:
            if attempt == len(_RETRY_DELAYS):
                raise
            print(f"  [retry {attempt}/{len(_RETRY_DELAYS)}] {type(e).__name__}: {e} — waiting {delay}s")
            time.sleep(delay)


def call_llm(system: str, user: str, max_tokens: int = 4096) -> str:
    """Call Claude and return plain text."""
    def _call():
        resp = _client().messages.create(
            model=_model(),
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        return resp.content[0].text

    return _call_with_retry(_call)


def describe_image(path: Path, prompt: str, max_tokens: int = 1500) -> str:
    """Describe an image using Claude vision."""
    media_type = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
    }.get(path.suffix.lower(), "image/png")
    b64_data = base64.standard_b64encode(path.read_bytes()).decode("utf-8")

    def _call():
        resp = _client().messages.create(
            model=_model(),
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": [
                {"type": "image", "source": {
                    "type": "base64",
                    "media_type": media_type,
                    "data": b64_data,
                }},
                {"type": "text", "text": prompt},
            ]}],
        )
        return resp.content[0].text

    return _call_with_retry(_call)
