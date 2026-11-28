"""Project-level integration management (Spec Kit, Graphify, Playwright, Maestro, EGM, Headroom, Task Observer)."""
from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Dict, List

from .config import find_repo_root, load_project_config, save_project_config
from .core import state_dir

INTEGRATIONS = ("speckit", "graphify", "playwright", "maestro", "egm", "headroom", "task-observer")


def _pkg_deps(root: Path) -> dict:
    pkg = root / "package.json"
    if not pkg.is_file():
        return {}
    try:
        data = json.loads(pkg.read_text(encoding="utf-8"))
        return {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    except (OSError, json.JSONDecodeError):
        return {}


def detect_integrations(root: Path) -> List[Dict[str, object]]:
    deps = _pkg_deps(root)
    pcfg = load_project_config(root)
    overrides = pcfg.get("integrations", {})

    def state_for(name: str, applicable: bool, available: bool, active_on_disk: bool) -> str:
        if name in overrides:
            return "enabled" if overrides[name] else "disabled"
        if not applicable:
            return "not-applicable"
        if not available and not active_on_disk:
            return "unavailable"
        return "enabled" if active_on_disk else "inherited"

    specs = [
        ("speckit", True, bool(shutil.which("specify")), (root / ".specify").is_dir(),
         "Spec-driven planning (/speckit-*)"),
        ("graphify", True, bool(shutil.which("graphify")), (root / "graphify-out" / "graph.json").is_file(),
         "Local codebase relationship graph"),
        ("playwright", "@playwright/test" in deps or any(root.glob("playwright.config.*")),
         "@playwright/test" in deps, any(root.glob("playwright.config.*")),
         "Web end-to-end testing (pros-test-web)"),
        ("maestro", "react-native" in deps or "expo" in deps or (root / ".maestro").is_dir(),
         bool(shutil.which("maestro")), (root / ".maestro").is_dir(),
         "Mobile UI flow testing (pros-test-mobile)"),
        ("egm", True, False, (root / "docs" / "designs").is_dir(),
         "Elephant-Goldfish Model architecture review (separate plugin)"),
        ("headroom", True, (state_dir() / "venv-headroom").is_dir() or bool(shutil.which("headroom")), False,
         "Opt-in context compression (disabled by default)"),
        ("task-observer", True, (state_dir() / "upstream" / "task-observer").is_dir(), False,
         "Manual local-only skill improvement observations (pros-learn)"),
    ]
    rows = []
    for name, applicable, available, active, desc in specs:
        rows.append({
            "name": name,
            "state": state_for(name, applicable, available, active),
            "applicable": applicable,
            "available": available,
            "description": desc,
        })
    return rows


def cmd_integrations(args) -> int:
    root = find_repo_root()
    action = getattr(args, "int_action", "list")
    if action == "list":
        rows = detect_integrations(root)
        if getattr(args, "json", False):
            print(json.dumps({"repo_root": str(root), "integrations": rows}, indent=2))
            return 0
        print(f"Integrations ({root}):")
        for r in rows:
            print(f"  {r['name']:15s} {r['state']:15s} - {r['description']}")
        return 0

    name = args.name
    if name not in INTEGRATIONS:
        raise SystemExit(f"Unknown integration: {name}. Choose from {', '.join(INTEGRATIONS)}.")
    enable = action == "enable"
    dry_run = getattr(args, "dry_run", False)
    rows = {r["name"]: r for r in detect_integrations(root)}
    info = rows[name]

    if enable and not info["applicable"]:
        msg = f"{name} is not applicable to this repository."
        if getattr(args, "json", False):
            print(json.dumps({"ok": False, "error": msg}, indent=2))
        else:
            print(msg)
        return 1

    if not dry_run:
        pcfg = load_project_config(root)
        pcfg.setdefault("integrations", {})[name] = enable
        save_project_config(pcfg, root)

    note = ""
    if not enable and name in ("speckit", "graphify", "egm"):
        note = f"Existing {name} data preserved."
    if getattr(args, "json", False):
        print(json.dumps({"ok": True, "integration": name, "enabled": enable, "dry_run": dry_run, "note": note}, indent=2))
        return 0
    print(("Would " if dry_run else "") + f"{'enable' if enable else 'disable'} {name}." + (f" {note}" if note else ""))
    return 0
