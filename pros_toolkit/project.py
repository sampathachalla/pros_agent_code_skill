"""Idempotent per-project initialization and deinitialization."""
from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Dict, List

from .config import find_repo_root, load_project_config, project_config_path, save_project_config
from .install import rules_text
from .integrations import detect_integrations, init_speckit

HEADER = "---\ndescription: Pros Toolkit coding, security, testing and token rules\nalwaysApply: true\n---\n\n"


def detect_stack(root: Path) -> Dict[str, object]:
    languages: List[str] = []
    frameworks: List[str] = []
    tests: List[str] = []
    monorepo = False

    pkg_file = root / "package.json"
    if pkg_file.is_file():
        languages.append("javascript/typescript")
        try:
            pkg = json.loads(pkg_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pkg = {}
        if pkg.get("workspaces") or (root / "pnpm-workspace.yaml").is_file() or (root / "turbo.json").is_file():
            monorepo = True
        deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
        for fw in ("next", "react", "react-native", "expo", "vue", "svelte"):
            if fw in deps:
                frameworks.append(fw)
        for runner in ("@playwright/test", "jest", "vitest", "@testing-library/react-native", "@testing-library/react"):
            if runner in deps:
                tests.append(runner)

    if (root / "pyproject.toml").is_file() or (root / "requirements.txt").is_file():
        languages.append("python")
    if (root / "Cargo.toml").is_file():
        languages.append("rust")
    if (root / "go.mod").is_file():
        languages.append("go")
    if (root / ".maestro").is_dir():
        tests.append("maestro")

    return {
        "languages": languages,
        "frameworks": frameworks,
        "tests": tests,
        "monorepo": monorepo,
        "tools": {t: bool(shutil.which(t)) for t in ("graphify", "specify", "maestro", "skillspector")},
    }


def _project_status(root: Path) -> dict:
    return {
        "repo_root": str(root),
        "initialized": project_config_path(root).is_file(),
        "cursor_rule": (root / ".cursor" / "rules" / "pros-toolkit.mdc").is_file(),
        "speckit": (root / ".specify").is_dir(),
        "graphify": (root / "graphify-out" / "graph.json").is_file(),
        "stack": detect_stack(root),
        "integrations": detect_integrations(root),
    }


def init(args) -> int:
    target = Path(getattr(args, "path", ".") or ".").resolve()
    root = find_repo_root(target) if target == Path.cwd().resolve() else target
    rule = root / ".cursor" / "rules" / "pros-toolkit.mdc"

    if getattr(args, "remove", False):
        return deinit(args)

    if getattr(args, "status", False):
        status = _project_status(root)
        if getattr(args, "json", False):
            print(json.dumps(status, indent=2))
            return 0
        print(f"Project: {root} ({'initialized' if status['initialized'] else 'not initialized'})")
        print(f"  Stack: languages={status['stack']['languages']} frameworks={status['stack']['frameworks']} monorepo={status['stack']['monorepo']}")
        print(f"  Cursor rule: {status['cursor_rule']} | Spec Kit: {status['speckit']} | Graphify: {status['graphify']}")
        return 0

    stack = detect_stack(root)
    pcfg = load_project_config(root)
    pcfg["schema_version"] = 1
    pcfg["stack"] = {
        "languages": stack["languages"],
        "frameworks": stack["frameworks"],
        "tests": stack["tests"],
        "monorepo": stack["monorepo"],
    }
    content = HEADER + rules_text()
    rule_changed = not rule.exists() or rule.read_text(encoding="utf-8") != content
    cfg_path = project_config_path(root)
    cfg_changed = not cfg_path.is_file() or json.loads(cfg_path.read_text(encoding="utf-8")) != pcfg

    skip_speckit = getattr(args, "skip_speckit", False)
    if getattr(args, "dry_run", False):
        sk = None if skip_speckit else init_speckit(root, dry_run=True)
        if getattr(args, "json", False):
            print(json.dumps({"ok": True, "dry_run": True, "root": str(root), "rule_changed": rule_changed, "config_changed": cfg_changed, "speckit": sk}, indent=2))
        else:
            print(f"Dry run ({root}): " + ("would write " + str(cfg_path) if cfg_changed else "config up to date") +
                  (", would write " + str(rule) if rule_changed else ", Cursor rule up to date") +
                  (f", Spec Kit: {sk}" if sk else ""))
        return 0

    if cfg_changed:
        save_project_config(pcfg, root)
    if rule_changed:
        rule.parent.mkdir(parents=True, exist_ok=True)
        rule.write_text(content, encoding="utf-8")
    sk_res = None if skip_speckit else init_speckit(root)
    sk_changed = bool(sk_res and sk_res.get("installed"))

    if getattr(args, "json", False):
        print(json.dumps({"ok": True, "root": str(root), "config": str(cfg_path), "cursor_rule": str(rule), "changed": cfg_changed or rule_changed or sk_changed, "speckit": sk_res}, indent=2))
        return 0
    if not cfg_changed and not rule_changed and not sk_changed:
        print("Already up to date.")
    else:
        print(f"Initialized {root}\n  config: {cfg_path}\n  cursor rule: {rule}")
        if sk_res:
            print(f"  speckit: installed={sk_res.get('installed', [])}, errors={sk_res.get('errors', [])}")
    return 0


def deinit(args) -> int:
    target = Path(getattr(args, "path", ".") or ".").resolve()
    root = find_repo_root(target) if target == Path.cwd().resolve() else target
    cfg_path = project_config_path(root)
    rule = root / ".cursor" / "rules" / "pros-toolkit.mdc"
    removed: List[str] = []

    if getattr(args, "dry_run", False):
        would = [str(p) for p in (cfg_path, rule) if p.is_file()]
        if getattr(args, "json", False):
            print(json.dumps({"ok": True, "dry_run": True, "would_remove": would}, indent=2))
        else:
            print("Would remove: " + (", ".join(would) if would else "nothing"))
        return 0

    for p in (cfg_path, rule):
        if p.is_file():
            p.unlink()
            removed.append(str(p))
    pros_dir = cfg_path.parent
    if pros_dir.is_dir() and not any(pros_dir.iterdir()):
        pros_dir.rmdir()

    if getattr(args, "json", False):
        print(json.dumps({"ok": True, "removed": removed}, indent=2))
        return 0
    print(("Removed: " + ", ".join(removed)) if removed else f"Nothing to remove at {root}.")
    return 0
