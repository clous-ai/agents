#!/usr/bin/env python3
from __future__ import annotations

import json
import py_compile
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_NAMES = ("clous-development", "clous-use", "clous-hr")
FORBIDDEN_ACTIVE = ("hr" + "eng" + "-", "hr" + "eng" + "_", "clous-" + "hr" + "eng")


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except Exception as exc:
        fail(f"{path.relative_to(ROOT)} is not valid JSON: {exc}")


def validate_marketplaces() -> None:
    for rel in [
        ".agents/plugins/marketplace.json",
        ".claude-plugin/marketplace.json",
        ".cursor-plugin/marketplace.json",
    ]:
        data = load_json(ROOT / rel)
        plugins = data.get("plugins")
        if not isinstance(plugins, list):
            fail(f"{rel} missing plugins list")
        names = [entry.get("name") for entry in plugins if isinstance(entry, dict)]
        if names != list(PLUGIN_NAMES):
            fail(f"{rel} plugin order must be {PLUGIN_NAMES}, got {names}")
        for entry in plugins:
            name = entry.get("name")
            path = entry.get("source", {}).get("path") if isinstance(entry.get("source"), dict) else None
            if not path or not path.startswith("./"):
                fail(f"{rel} entry {name} missing ./ source path")
            if not (ROOT / path).is_dir():
                fail(f"{rel} points to missing directory {path}")
            policy = entry.get("policy")
            if not isinstance(policy, dict):
                fail(f"{rel} entry {name} missing policy")
            if policy.get("installation") not in {"AVAILABLE", "INSTALLED_BY_DEFAULT", "NOT_AVAILABLE"}:
                fail(f"{rel} entry {name} has invalid installation policy")
            if policy.get("authentication") not in {"ON_INSTALL", "ON_USE"}:
                fail(f"{rel} entry {name} has invalid authentication policy")
            if not entry.get("category"):
                fail(f"{rel} entry {name} missing category")


def validate_plugin(plugin: str) -> None:
    root = ROOT / plugin
    for rel in [
        ".codex-plugin/plugin.json",
        ".claude-plugin/plugin.json",
        ".cursor-plugin/plugin.json",
        ".mcp.json",
        "hooks/hooks.json",
        "TEAM.md",
        "profile.yaml",
    ]:
        path = root / rel
        if not path.exists():
            fail(f"{plugin} missing {rel}")
        if path.suffix == ".json":
            load_json(path)

    manifest_name = load_json(root / ".codex-plugin/plugin.json").get("name")
    if manifest_name != plugin:
        fail(f"{plugin} codex manifest name must match directory")

    for dirname in ("skills", "commands", "agents", "hooks", "scripts", "assets"):
        if not (root / dirname).is_dir():
            fail(f"{plugin} missing {dirname}/")

    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        fail(f"{plugin} has no skills")
    seen: set[str] = set()
    for skill in skills:
        text = skill.read_text()
        match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", text, re.MULTILINE)
        if not match:
            fail(f"{skill.relative_to(ROOT)} missing name frontmatter")
        name = match.group(1)
        if name != skill.parent.name:
            fail(f"{skill.relative_to(ROOT)} name {name!r} must match folder")
        if name.endswith("-router") or name.endswith("-skills"):
            fail(f"{skill.relative_to(ROOT)} uses forbidden suffix")
        if name in seen:
            fail(f"{plugin} duplicate skill name {name}")
        seen.add(name)


def validate_sdks() -> None:
    py_root = ROOT / "clous-development/sdk/python/src/clous_sdk"
    for path in sorted(py_root.glob("*.py")):
        py_compile.compile(str(path), doraise=True)

    ts_file = ROOT / "clous-development/sdk/typescript/src/index.ts"
    if not ts_file.exists():
        fail("missing TypeScript SDK entrypoint")

    tsc = subprocess.run(
        ["bash", "-lc", "command -v tsc"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if tsc.returncode == 0:
        subprocess.run(
            ["tsc", "--noEmit", "-p", "clous-development/sdk/typescript/tsconfig.json"],
            cwd=ROOT,
            check=True,
        )
    else:
        print("warning: tsc not found; skipped TypeScript typecheck", file=sys.stderr)


def validate_no_legacy_tokens() -> None:
    allowed = {
        Path("scripts/validate_plugins.py"),
    }
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        rel = path.relative_to(ROOT)
        if rel in allowed:
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".pyc"}:
            continue
        text = path.read_text(errors="ignore")
        for token in FORBIDDEN_ACTIVE:
            if token in text:
                fail(f"forbidden legacy token {token!r} in {rel}")


def main() -> None:
    validate_marketplaces()
    for plugin in PLUGIN_NAMES:
        validate_plugin(plugin)
    validate_sdks()
    validate_no_legacy_tokens()
    print("Validated Clous plugin marketplace and all plugin roots")


if __name__ == "__main__":
    main()
