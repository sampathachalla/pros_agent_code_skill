"""Central global and project-level configuration and deterministic precedence."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Dict, List, Optional

from .core import REPO, load_lock, state_dir

STATES = (
    "installed",
    "enabled",
    "disabled",
    "inherited",
    "unavailable",
    "security-blocked",
    "not-applicable",
)


def global_config_path() -> Path:
    return state_dir() / "config.json"


def find_repo_root(start: Optional[Path] = None) -> Path:
    cur = (start or Path.cwd()).resolve()
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=str(cur), capture_output=True, text=True, check=True,
        ).stdout.strip()
        if out:
            return Path(out)
    except (OSError, subprocess.SubprocessError):
        pass
    for parent in [cur, *cur.parents]:
        if (parent / ".pros" / "project.json").exists() or (parent / ".git").exists():
            return parent
    return cur


def project_config_path(root: Optional[Path] = None) -> Path:
    return find_repo_root(root) / ".pros" / "project.json"


def _read_json(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def load_global_config() -> dict:
    data = _read_json(global_config_path())
    data.setdefault("disabled_skills", [])
    data.setdefault("agent_disabled", {})
    data.setdefault("integrations", {})
    return data


def save_global_config(data: dict) -> None:
    path = global_config_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_project_config(root: Optional[Path] = None) -> dict:
    data = _read_json(project_config_path(root))
    data.setdefault("disabled_skills", [])
    data.setdefault("enabled_skills", [])
    data.setdefault("agent_disabled", {})
    data.setdefault("integrations", {})
    return data


def save_project_config(data: dict, root: Optional[Path] = None) -> Path:
    path = project_config_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def all_known_skills() -> List[str]:
    local = [p.name for p in (REPO / "skills").iterdir() if (p / "SKILL.md").exists()]
    upstream = [i["id"] for i in load_lock()["upstream"] if i.get("install") == "skill"]
    return sorted(set(local + upstream))


def _skill_security_blocked(skill: str) -> bool:
    lock = load_lock()
    by_id = {i["id"]: i for i in lock["upstream"]}
    if skill in by_id:
        scan_file = state_dir() / "scans" / f"{skill}.json"
        if scan_file.is_file():
            scan = _read_json(scan_file)
            if scan.get("passed") is False:
                return True
        return False
    # Also check dependent upstream resources for local pros-* skills?
    # Upstream resources block installation in sync_item; missing/blocked resources are reported separately.
    return False


def _skill_installed(skill: str) -> bool:
    return (state_dir() / "skills" / skill / "SKILL.md").is_file()


def resolve_skill_state(
    skill: str,
    agent_id: Optional[str] = None,
    root: Optional[Path] = None,
    scope: str = "project",
) -> Dict[str, str]:
    """Resolve effective skill state using strict 6-level precedence."""
    installed = _skill_installed(skill)
    if _skill_security_blocked(skill):
        return {"skill": skill, "state": "security-blocked", "source": "security-gate", "installed": installed}

    gcfg = load_global_config()
    if skill in gcfg.get("disabled_skills", []):
        return {"skill": skill, "state": "disabled", "source": "global", "installed": installed}

    if agent_id and skill in gcfg.get("agent_disabled", {}).get(agent_id, []):
        return {"skill": skill, "state": "disabled", "source": f"global:{agent_id}", "installed": installed}

    if scope == "project":
        pcfg = load_project_config(root)
        if skill in pcfg.get("disabled_skills", []):
            return {"skill": skill, "state": "disabled", "source": "project", "installed": installed}
        if agent_id and skill in pcfg.get("agent_disabled", {}).get(agent_id, []):
            return {"skill": skill, "state": "disabled", "source": f"project:{agent_id}", "installed": installed}
        if skill in pcfg.get("enabled_skills", []):
            state = "enabled" if installed else "unavailable"
            return {"skill": skill, "state": state, "source": "project", "installed": installed}

    if not installed:
        return {"skill": skill, "state": "unavailable", "source": "default", "installed": False}
    return {"skill": skill, "state": "enabled", "source": "inherited" if scope == "project" else "default", "installed": True}
