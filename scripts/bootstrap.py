"""First-run setup for worklog-to-blog.

Creates ~/.worklog-to-blog/{drafts,reflection_reports,content_packs}/ and
copies config/config.example.yaml -> ~/.worklog-to-blog/config.yaml if missing.

Idempotent. Safe to run multiple times.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

HOME_DATA_DIR = Path.home() / ".worklog-to-blog"
SUBDIRS = ("drafts", "reflection_reports", "content_packs")


def main() -> int:
    HOME_DATA_DIR.mkdir(parents=True, exist_ok=True)
    for sub in SUBDIRS:
        (HOME_DATA_DIR / sub).mkdir(parents=True, exist_ok=True)

    # Locate config.example.yaml relative to this script.
    skill_root = Path(__file__).resolve().parent.parent
    example_cfg = skill_root / "config" / "config.example.yaml"
    target_cfg = HOME_DATA_DIR / "config.yaml"

    if not example_cfg.exists():
        print(f"warning: {example_cfg} not found, skipping config seed",
              file=sys.stderr)
    elif target_cfg.exists():
        print(f"config already exists at {target_cfg} — leaving it alone")
    else:
        shutil.copy2(example_cfg, target_cfg)
        print(f"seeded config -> {target_cfg}")

    print(f"data dir ready: {HOME_DATA_DIR}")
    for sub in SUBDIRS:
        print(f"  - {sub}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
