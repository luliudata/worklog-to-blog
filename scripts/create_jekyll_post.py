"""Create a Jekyll post file with correct filename and front matter.

Usage:
    python create_jekyll_post.py \
        --title "My post title" \
        --body-file body.md \
        --out-dir /path/to/pack \
        [--date 2026-07-14] \
        [--categories AI MLOps] \
        [--tags claude-code writing] \
        [--description "A one-liner"]

Writes:
    <out-dir>/_posts/YYYY-MM-DD-<slug>.md
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

# Allow running as a plain script.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from slugify import slugify  # noqa: E402


def build_front_matter(
    title: str, date: str, categories: list[str], tags: list[str], description: str
) -> str:
    cats = "[" + ", ".join(categories) + "]" if categories else "[]"
    tag_str = "[" + ", ".join(tags) + "]" if tags else "[]"
    return (
        "---\n"
        f'layout: post\n'
        f'title: "{title}"\n'
        f"date: {date}\n"
        f"categories: {cats}\n"
        f"tags: {tag_str}\n"
        f'description: "{description}"\n'
        "---\n\n"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--title", required=True)
    ap.add_argument("--body-file", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--date", default=None,
                    help="YYYY-MM-DD; default is today.")
    ap.add_argument("--categories", nargs="*", default=[])
    ap.add_argument("--tags", nargs="*", default=[])
    ap.add_argument("--description", default="")
    args = ap.parse_args()

    if not args.body_file.exists():
        print(f"error: body file not found: {args.body_file}", file=sys.stderr)
        return 1

    date_str = args.date or datetime.now().strftime("%Y-%m-%d")
    full_date = f"{date_str} 09:00:00 +0000"
    slug = slugify(args.title)

    posts_dir = args.out_dir / "_posts"
    posts_dir.mkdir(parents=True, exist_ok=True)
    out = posts_dir / f"{date_str}-{slug}.md"

    body = args.body_file.read_text(encoding="utf-8").strip() + "\n"
    fm = build_front_matter(
        args.title, full_date, args.categories, args.tags, args.description
    )
    out.write_text(fm + body, encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
