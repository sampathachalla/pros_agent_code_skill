"""Global, project, and agent-specific skill management (list, status, enable, disable, reset)."""
from __future__ import annotations

import json
import os
import shutil
from pathlib import Path
from typing import Dict, List, Optional

from . import agents as ag
from .config import (
    all_known_skills,
    find_repo_root,
    load_global_config,
    load_project_config,
    project_config_path,
    resolve_skill_state,
    save_global_config,
    save_project_config,
)
from .core import Manifest, state_dir
from .install import MARKER, is_ours, remove_link


def _validate_skills(skills: List[str]) -> List[str]:
    known = set(all_known_skills())
    unknown = sorted(set(skills) - known)
    if unknown:
        raise SystemExit(f"Unknown skill(s): {', '.join(unknown)}. Run `pros list` to see valid names.")
    return skills


def _validate_agent(agent_id: Optional[str]) -> Optional[str]:
    if agent_id and agent_id not in ag.SUPPORTED:
        raise SystemExit(f"Unknown agent: {agent_id}. Choose from {', '.join(ag.SUPPORTED)}.")
    return agent_id


def _target_agents(agent_id: Optional[str]) -> List[ag.Agent]:
    agents = ag.all_agents()
    if agent_id:
        return [a for a in agents if a.id == agent_id]
    manifest = Manifest()
    if manifest.agents:
        return [a for a in agents if a.id in manifest.agents]
    return [a for a in agents if a.detected]


def _sync_global_links(skills: List[str], enable: bool, agent_id: Optional[str], dry_run: bool) -> List[str]:
    """Create or remove actual global skill symlinks in agent skill folders."""
    notes: List[str] = []
    targets = _target_agents(agent_id)
    shared_agents_dir = Path.home() / ".agents" / "skills"
    if agent_id in ("codex", "cursor"):
        other = "cursor" if agent_id == "codex" else "codex"
        notes.append(f"Note: {agent_id} and {other} share {shared_agents_dir}; symlink changes affect discovery in both.")

    seen_dirs: List[Path] = []
    for agent in targets:
        for d in agent.skills_dirs:
            if d not in seen_dirs:
                seen_dirs.append(d)

    for directory in seen_dirs:
        if not directory.exists() and not enable:
            continue
        for skill in skills:
            link = directory / skill
            src = state_dir() / "skills" / skill
            if enable:
                if not src.is_dir():
                    notes.append(f"{skill}: not installed in {state_dir() / 'skills'}; run `pros install` first.")
                    continue
                if link.exists() or link.is_symlink():
                    continue
                if not dry_run:
                    directory.mkdir(parents=True, exist_ok=True)
                    try:
                        link.symlink_to(src, target_is_directory=True)
                    except OSError:
                        shutil.copytree(str(src), str(link))
                        (link / MARKER).write_text("managed by pros-toolkit\n", encoding="utf-8")
            else:
                if (link.exists() or link.is_symlink()) and is_ours(link):
                    if not dry_run:
                        remove_link(link)
    return notes


def cmd_list(args) -> int:
    scope = "global" if getattr(args, "global_scope", False) else "project"
    agent_id = _validate_agent(getattr(args, "agent", None))
    root = None if scope == "global" else find_repo_root()
    rows = [resolve_skill_state(s, agent_id=agent_id, root=root, scope=scope) for s in all_known_skills()]
    if getattr(args, "json", False):
        print(json.dumps({"scope": scope, "agent": agent_id, "skills": rows}, indent=2))
        return 0
    print(f"Scope: {scope}" + (f" (agent={agent_id})" if agent_id else ""))
    for row in rows:
        print(f"  {row['skill']:24s} {row['state']:16s} ({row['source']})")
    return 0


def cmd_status(args) -> int:
    scope = "global" if getattr(args, "global_scope", False) else "project"
    agent_id = _validate_agent(getattr(args, "agent", None))
    root = None if scope == "global" else find_repo_root()
    rows = [resolve_skill_state(s, agent_id=agent_id, root=root, scope=scope) for s in all_known_skills()]
    counts: Dict[str, int] = {}
    for r in rows:
        counts[r["state"]] = counts.get(r["state"], 0) + 1
    payload = {
        "scope": scope,
        "agent": agent_id,
        "repo_root": str(root) if root else None,
        "project_initialized": project_config_path(root).is_file() if root else False,
        "counts": counts,
        "skills": rows,
    }
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
        return 0
    print(f"Scope: {scope}" + (f" | Agent: {agent_id}" if agent_id else ""))
    if root:
        print(f"Project: {root} ({'initialized' if payload['project_initialized'] else 'not initialized'})")
    print("Summary: " + ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    for r in rows:
        if r["state"] != "enabled":
            print(f"  [{r['state']}] {r['skill']} (source: {r['source']})")
    return 0


def _resolve_targets(args) -> List[str]:
    if getattr(args, "all", False):
        return all_known_skills()
    skills = list(getattr(args, "skills", []) or [])
    if not skills:
        raise SystemExit("Specify one or more skill names, or pass --all.")
    return _validate_skills(skills)


def _set_enabled(args, enable: bool) -> int:
    scope = "global" if getattr(args, "global_scope", False) else "project"
    agent_id = _validate_agent(getattr(args, "agent", None))
    dry_run = getattr(args, "dry_run", False)
    skills = _resolve_targets(args)
    notes: List[str] = []

    if enable:
        blocked = [s for s in skills if resolve_skill_state(s, agent_id=agent_id, scope="global")["state"] == "security-blocked"]
        if blocked:
            msg = f"Refused: security-blocked skill(s) cannot be enabled: {', '.join(blocked)}"
            if getattr(args, "json", False):
                print(json.dumps({"ok": False, "error": msg, "blocked": blocked}, indent=2))
            else:
                print(msg)
            return 1

    if scope == "global":
        cfg = load_global_config()
        if agent_id:
            cur = set(cfg["agent_disabled"].get(agent_id, []))
            cur = cur - set(skills) if enable else cur | set(skills)
            cfg["agent_disabled"][agent_id] = sorted(cur)
        else:
            cur = set(cfg.get("disabled_skills", []))
            cur = cur - set(skills) if enable else cur | set(skills)
            cfg["disabled_skills"] = sorted(cur)
        notes.extend(_sync_global_links(skills, enable=enable, agent_id=agent_id, dry_run=dry_run))
        if not dry_run:
            save_global_config(cfg)
    else:
        root = find_repo_root()
        if enable:
            g_disabled = [
                s for s in skills
                if resolve_skill_state(s, agent_id=agent_id, root=root, scope="global")["state"] == "disabled"
            ]
            if g_disabled:
                msg = f"Refused: globally disabled skill(s) cannot be enabled at project level: {', '.join(g_disabled)}"
                if getattr(args, "json", False):
                    print(json.dumps({"ok": False, "error": msg, "globally_disabled": g_disabled}, indent=2))
                else:
                    print(msg)
                return 1
        pcfg = load_project_config(root)
        if agent_id:
            cur = set(pcfg["agent_disabled"].get(agent_id, []))
            cur = cur - set(skills) if enable else cur | set(skills)
            pcfg["agent_disabled"][agent_id] = sorted(cur)
        else:
            dis = set(pcfg.get("disabled_skills", []))
            en = set(pcfg.get("enabled_skills", []))
            if enable:
                dis -= set(skills)
                en |= set(skills)
            else:
                dis |= set(skills)
                en -= set(skills)
            pcfg["disabled_skills"] = sorted(dis)
            pcfg["enabled_skills"] = sorted(en)
        if not dry_run:
            save_project_config(pcfg, root)
        notes.append(
            "Advisory project override saved in .pros/project.json; global skill links remain untouched."
        )

    action = "enable" if enable else "disable"
    if getattr(args, "json", False):
        print(json.dumps({
            "ok": True,
            "action": action,
            "scope": scope,
            "agent": agent_id,
            "dry_run": dry_run,
            "skills": skills,
            "notes": notes,
        }, indent=2))
        return 0
    prefix = "Would " if dry_run else ""
    print(f"{prefix}{action} {len(skills)} skill(s) ({scope}" + (f", agent={agent_id}" if agent_id else "") + ").")
    for n in notes:
        print(f"  {n}")
    return 0


def cmd_enable(args) -> int:
    return _set_enabled(args, enable=True)


def cmd_disable(args) -> int:
    return _set_enabled(args, enable=False)


def cmd_reset(args) -> int:
    root = find_repo_root()
    dry_run = getattr(args, "dry_run", False)
    pcfg = load_project_config(root)
    if not project_config_path(root).is_file():
        if getattr(args, "json", False):
            print(json.dumps({"ok": True, "changed": False, "message": "No .pros/project.json found."}, indent=2))
        else:
            print("Nothing to reset: no .pros/project.json found.")
        return 0
    if not dry_run:
        pcfg["disabled_skills"] = []
        pcfg["enabled_skills"] = []
        pcfg["agent_disabled"] = {}
        save_project_config(pcfg, root)
    if getattr(args, "json", False):
        print(json.dumps({"ok": True, "changed": True, "dry_run": dry_run, "repo_root": str(root)}, indent=2))
        return 0
    print(("Would reset" if dry_run else "Reset") + f" project skill overrides in {project_config_path(root)}.")
    return 0
