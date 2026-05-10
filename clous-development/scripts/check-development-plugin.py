#!/usr/bin/env python3
from __future__ import annotations

import json
import py_compile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except Exception as exc:
        fail(f"{path} is not valid JSON: {exc}")


def main() -> None:
    for rel in [
        ".codex-plugin/plugin.json",
        ".claude-plugin/plugin.json",
        ".cursor-plugin/plugin.json",
        ".mcp.json",
        "sdk/typescript/package.json",
        "sdk/typescript/tsconfig.json",
    ]:
        load_json(ROOT / rel)

    py_root = ROOT / "sdk/python/src/clous_sdk"
    for path in sorted(py_root.glob("*.py")):
        py_compile.compile(str(path), doraise=True)

    skill_names = []
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = skill.read_text()
        expected = skill.parent.name
        if f"name: {expected}" not in text:
            fail(f"{skill} frontmatter name must be {expected}")
        skill_names.append(expected)
    if len(skill_names) != len(set(skill_names)):
        fail("duplicate skill names")

    print(f"Validated clous-development: {len(skill_names)} skills and SDK Python modules")


if __name__ == "__main__":
    main()
