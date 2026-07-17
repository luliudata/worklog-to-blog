"""Collect .md/.txt/.html files (or folders of them) into a single source-material.md.

Usage:
    python collect_sources.py <path> [<path>...] --out <output_dir>

Writes:
    <output_dir>/source-material.md

Unsupported file types are logged in a `## Skipped` section at the bottom.
Stdlib only.
"""
from __future__ import annotations

import argparse
import sys
from html.parser import HTMLParser
from pathlib import Path

SUPPORTED_EXTS = {".md", ".markdown", ".txt", ".html", ".htm"}


class _HTMLStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.chunks: list[str] = []

    def handle_data(self, data):  # noqa: D401
        self.chunks.append(data)

    def get_text(self) -> str:
        return "".join(self.chunks)


def html_to_text(html: str) -> str:
    s = _HTMLStripper()
    s.feed(html)
    return s.get_text()


def gather_files(paths: list[Path]) -> tuple[list[Path], list[Path]]:
    """Return (supported_files, skipped_files) from a list of paths."""
    supported: list[Path] = []
    skipped: list[Path] = []
    for p in paths:
        if p.is_file():
            (supported if p.suffix.lower() in SUPPORTED_EXTS else skipped).append(p)
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file():
                    (supported if f.suffix.lower() in SUPPORTED_EXTS else skipped).append(f)
        else:
            print(f"warning: path does not exist: {p}", file=sys.stderr)
    return supported, skipped


def concatenate(files: list[Path], root_hint: Path | None = None) -> str:
    parts: list[str] = ["# Source material\n"]
    for f in files:
        try:
            rel = f.relative_to(root_hint) if root_hint and root_hint in f.parents else f
        except ValueError:
            rel = f
        text = f.read_text(encoding="utf-8", errors="replace")
        if f.suffix.lower() in {".html", ".htm"}:
            text = html_to_text(text)
        parts.append(f"\n\n## Source: {rel}\n\n{text.strip()}\n")
    return "".join(parts)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="+", type=Path)
    ap.add_argument("--out", required=True, type=Path,
                    help="Output directory. source-material.md will be written here.")
    args = ap.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    supported, skipped = gather_files(args.paths)

    if not supported:
        print("error: no supported files found (.md/.txt/.html)", file=sys.stderr)
        return 1

    content = concatenate(supported)
    if skipped:
        content += "\n\n## Skipped (unsupported types)\n\n"
        for s in skipped:
            content += f"- {s}\n"
        content += (
            "\n> Screenshots and images are not extracted in v0. "
            "Paste the relevant text manually and re-run.\n"
        )

    out_file = args.out / "source-material.md"
    out_file.write_text(content, encoding="utf-8")
    print(f"wrote {out_file} ({len(supported)} files, {len(skipped)} skipped)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
