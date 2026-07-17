"""Turn a title into a URL-safe slug. Stdlib only."""
from __future__ import annotations

import re
import sys
import unicodedata


def slugify(text: str, max_length: int = 80) -> str:
    """Lowercase, strip accents, replace non-alnum with '-', collapse and trim."""
    if not text:
        return "untitled"
    # Normalise unicode → ascii-ish
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = text.strip("-")
    text = re.sub(r"-{2,}", "-", text)
    if len(text) > max_length:
        text = text[:max_length].rstrip("-")
    return text or "untitled"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: python slugify.py <title...>", file=sys.stderr)
        sys.exit(1)
    print(slugify(" ".join(sys.argv[1:])))
