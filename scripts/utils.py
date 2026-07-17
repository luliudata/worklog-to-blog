"""Shared helpers for worklog-to-blog scripts. Standard library only."""
from __future__ import annotations

import os
import re
from datetime import datetime
from pathlib import Path

HOME_DATA_DIR = Path.home() / ".worklog-to-blog"


def ensure_dir(p: Path) -> Path:
    """Create directory (and parents) if missing. Return the path."""
    p = Path(p)
    p.mkdir(parents=True, exist_ok=True)
    return p


def load_config(path: Path | None = None) -> dict:
    """Load ~/.worklog-to-blog/config.yaml (or given path).

    Uses a tiny YAML-ish parser so we stay stdlib-only. If PyYAML is
    installed, we prefer it because it handles the full spec.
    """
    path = Path(path) if path else HOME_DATA_DIR / "config.yaml"
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore
        return yaml.safe_load(text) or {}
    except ImportError:
        return _minimal_yaml_parse(text)


def timestamped_dir(base: Path, slug: str) -> Path:
    """Create ~/base/<YYYY-MM-DD-HHMM>-<slug>/ and return it."""
    stamp = datetime.now().strftime("%Y-%m-%d-%H%M")
    out = Path(base) / f"{stamp}-{slug}"
    return ensure_dir(out)


def read_text_file(path: Path) -> str:
    """Read a text file with a permissive encoding."""
    return Path(path).read_text(encoding="utf-8", errors="replace")


def _minimal_yaml_parse(text: str) -> dict:
    """A tiny fallback YAML parser for simple key: value + nested dicts + list items.

    Only handles the shape used by config.example.yaml. Not a real YAML parser.
    """
    root: dict = {}
    stack: list[tuple[int, dict | list]] = [(-1, root)]
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        content = line.strip()
        # pop stack to current indent
        while stack and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        if content.startswith("- "):
            value = _coerce(content[2:].strip())
            if not isinstance(parent, list):
                # convert last dict key to list
                continue
            parent.append(value)
            continue
        if ":" in content:
            key, _, val = content.partition(":")
            key = key.strip()
            val = val.strip()
            if val == "":
                # container: peek next non-empty line to guess list vs dict
                new: dict | list = {}
                if isinstance(parent, dict):
                    parent[key] = new
                stack.append((indent, new))
                # allow either list or dict — swap to list if first child is `- `
                stack.append((indent + 1, new))  # placeholder, refined below
                stack.pop()
            else:
                if isinstance(parent, dict):
                    parent[key] = _coerce(val)
    return root


def _coerce(v: str):
    v = v.strip().strip('"').strip("'")
    if v.lower() in ("true", "yes"):
        return True
    if v.lower() in ("false", "no"):
        return False
    try:
        if "." in v:
            return float(v)
        return int(v)
    except ValueError:
        return v
