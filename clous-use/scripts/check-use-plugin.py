#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    for rel in [
        ".codex-plugin/plugin.json",
        ".claude-plugin/plugin.json",
        ".cursor-plugin/plugin.json",
        ".mcp.json",
        "hooks/hooks.json",
    ]:
        json.loads((ROOT / rel).read_text())
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for skill in skills:
        expected = skill.parent.name
        text = skill.read_text()
        if f"name: {expected}" not in text:
            raise SystemExit(f"{skill} frontmatter name must be {expected}")
    print(f"Validated clous-use: {len(skills)} skills")


if __name__ == "__main__":
    main()
