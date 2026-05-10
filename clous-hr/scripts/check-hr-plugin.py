#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORBIDDEN_ACTIVE = ("hr" + "eng" + "-", "hr" + "eng" + "_", "clous-" + "hr" + "eng")


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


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
    if not skills:
        fail("no skills found")
    seen: set[str] = set()
    for skill in skills:
        text = skill.read_text()
        expected = skill.parent.name
        match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", text, re.MULTILINE)
        if not match:
            fail(f"{skill} missing name frontmatter")
        name = match.group(1)
        if name != expected:
            fail(f"{skill} name {name!r} must match folder {expected!r}")
        if name.endswith("-router") or name.endswith("-skills"):
            fail(f"forbidden skill suffix: {name}")
        if name in seen:
            fail(f"duplicate skill name: {name}")
        seen.add(name)
        if not (skill.parent / "references.md").exists():
            fail(f"{skill.parent} missing references.md")
        for dirname in ("templates", "examples"):
            folder = skill.parent / dirname
            if not folder.exists() or not any(folder.iterdir()):
                fail(f"{skill.parent} missing nonempty {dirname}/")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf"}:
            continue
        text = path.read_text(errors="ignore")
        for token in FORBIDDEN_ACTIVE:
            if token in text:
                fail(f"forbidden legacy token {token!r} in {path.relative_to(ROOT)}")

    print(f"Validated clous-hr: {len(skills)} skills")


if __name__ == "__main__":
    main()
