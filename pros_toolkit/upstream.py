"""Fetch pinned upstream files, verify checksums, and enforce security gate."""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Dict, List, Optional

from .core import state_dir
from .security_gate import evaluate_security


def tree_hash(root: Path) -> str:
    """Hash file paths and contents, so results don't depend on archive format."""
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file() or p.is_symlink()):
        if path.is_symlink():
            raise ValueError(f"symlink in upstream content: {path}")
        digest.update(path.relative_to(root).as_posix().encode() + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "core.hooksPath=/dev/null", *args], cwd=str(cwd), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def fetch(item: dict, dest: Path) -> str:
    """Check out the pinned paths into dest and return their tree hash."""
    with tempfile.TemporaryDirectory(prefix="pros-fetch-") as tmp:
        work = Path(tmp)
        _git(work, "init", "-q")
        _git(work, "remote", "add", "origin", item["repo"])
        _git(work, "sparse-checkout", "set", "--no-cone", *[f"/{p}" for p in item["paths"]])
        _git(work, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", item["commit"])
        _git(work, "checkout", "-q", "FETCH_HEAD")
        source = work / item.get("strip", "")
        shutil.rmtree(work / ".git")
        result = tree_hash(source)
        if dest.exists():
            shutil.rmtree(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(str(source), str(dest))
    return result


def _retention_limit() -> int:
    try:
        return max(1, int(os.environ.get("PROS_BACKUP_RETENTION", "3")))
    except ValueError:
        return 3


def _archive_previous(item: dict, dest: Path, stamp: Path) -> None:
    """Save previous verified upstream version to history/ with retention pruning."""
    if not dest.exists():
        return
    history_root = state_dir() / "history" / item["id"]
    history_root.mkdir(parents=True, exist_ok=True)
    ts = time.strftime("%Y%m%d-%H%M%S")
    snap = history_root / ts
    idx = 1
    while snap.exists():
        idx += 1
        snap = history_root / f"{ts}-{idx}"
    shutil.copytree(str(dest), str(snap / "content"))
    prev_hash = stamp.read_text(encoding="utf-8").strip() if stamp.exists() else tree_hash(dest)
    meta = {
        "id": item["id"],
        "commit": item.get("commit", ""),
        "tree_sha256": prev_hash,
        "repo": item.get("repo", ""),
        "license": item.get("license", ""),
        "saved_at": ts,
    }
    (snap / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    snaps = sorted(p for p in history_root.iterdir() if p.is_dir())
    limit = _retention_limit()
    for old in snaps[:-limit] if len(snaps) > limit else []:
        shutil.rmtree(old)


def sync_item(
    item: dict,
    require_skillspector: bool = False,
    semantic: bool = False,
    force: bool = False,
) -> Path:
    """Stage, hash-verify, security-scan, and atomically promote one upstream item."""
    dest = state_dir() / "upstream" / item["id"]
    stamp = dest.parent / f"{item['id']}.verified"
    expected = item["tree_sha256"]
    if not force and dest.exists() and stamp.exists() and stamp.read_text().strip() == expected:
        return dest

    with tempfile.TemporaryDirectory(prefix="pros-stage-") as tmp:
        staged = Path(tmp) / item["id"]
        actual = fetch(item, staged)
        if actual != expected:
            raise ValueError(f"{item['id']}: hash mismatch, expected {expected}, got {actual}")
        report = evaluate_security(staged, item, require_skillspector=require_skillspector, semantic=semantic)
        if not report.passed:
            reasons = [f"{f.severity.upper()} {f.rule_id} ({f.path}): {f.title}" for f in report.findings
                       if f.severity in ("critical", "high")]
            if report.incomplete:
                reasons.append(f"incomplete scan: {report.error}")
            raise ValueError(f"{item['id']}: blocked by security gate: {'; '.join(reasons)}")

        backup = None
        if dest.exists():
            _archive_previous(item, dest, stamp)
            backup = Path(tmp) / f"{item['id']}.backup"
            shutil.move(str(dest), str(backup))
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(str(staged), str(dest))
            stamp.write_text(expected + "\n", encoding="utf-8")
        except Exception:
            if dest.exists():
                shutil.rmtree(dest)
            if backup and backup.exists():
                shutil.move(str(backup), str(dest))
            raise
    return dest


def list_backups() -> List[Dict[str, str]]:
    """List available rollback snapshots under ~/.pros-toolkit/history."""
    root = state_dir() / "history"
    if not root.exists():
        return []
    rows = []
    for item_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        for snap in sorted(p for p in item_dir.iterdir() if p.is_dir()):
            meta_file = snap / "metadata.json"
            if not meta_file.exists():
                continue
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            rows.append({
                "id": meta.get("id", item_dir.name),
                "snapshot": snap.name,
                "commit": meta.get("commit", "")[:7],
                "tree_sha256": meta.get("tree_sha256", ""),
                "path": str(snap),
            })
    return rows


def rollback_item(
    item_id: str,
    item_def: Optional[dict] = None,
    dry_run: bool = False,
    require_skillspector: bool = False,
) -> str:
    """Restore the latest verified backup snapshot for item_id atomically."""
    history_root = state_dir() / "history" / item_id
    snaps = sorted(p for p in history_root.iterdir() if p.is_dir() and (p / "metadata.json").exists()) \
        if history_root.exists() else []
    if not snaps:
        raise ValueError(f"no rollback backup found for {item_id}")
    snap = snaps[-1]
    meta = json.loads((snap / "metadata.json").read_text(encoding="utf-8"))
    content = snap / "content"
    actual_hash = tree_hash(content)
    expected_hash = meta.get("tree_sha256", "")
    if expected_hash and actual_hash != expected_hash:
        raise ValueError(f"{item_id}: backup hash mismatch ({actual_hash} != {expected_hash})")

    item_for_scan = dict(item_def or {"id": item_id, "commit": meta.get("commit", ""), "security": {}})
    item_for_scan["commit"] = meta.get("commit", item_for_scan.get("commit", ""))
    report = evaluate_security(content, item_for_scan, require_skillspector=require_skillspector, save_record=not dry_run)
    if not report.passed:
        raise ValueError(f"{item_id}: backup failed security validation")

    if dry_run:
        return f"Would restore {item_id} from snapshot {snap.name} (sha256={actual_hash[:12]})"

    dest = state_dir() / "upstream" / item_id
    stamp = dest.parent / f"{item_id}.verified"
    with tempfile.TemporaryDirectory(prefix="pros-rb-") as tmp:
        prev_tmp = Path(tmp) / "prev"
        if dest.exists():
            shutil.move(str(dest), str(prev_tmp))
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(str(content), str(dest))
            stamp.write_text(actual_hash + "\n", encoding="utf-8")
        except Exception:
            if dest.exists():
                shutil.rmtree(dest)
            if prev_tmp.exists():
                shutil.move(str(prev_tmp), str(dest))
            raise
    return f"Restored {item_id} from snapshot {snap.name} (sha256={actual_hash[:12]})"


def check_remote_updates(items: List[dict]) -> List[Dict[str, str]]:
    """Compare pinned commits against remote HEAD without modifying local state."""
    results = []
    for item in items:
        try:
            run = subprocess.run(
                ["git", "ls-remote", item["repo"], "HEAD"],
                capture_output=True, text=True, timeout=20, check=True,
            )
            remote_sha = run.stdout.strip().split()[0] if run.stdout.strip() else ""
            status = "up-to-date" if remote_sha == item["commit"] else "update-available"
            results.append({"id": item["id"], "pinned": item["commit"][:7], "remote": remote_sha[:7], "status": status})
        except (OSError, subprocess.SubprocessError, IndexError) as err:
            results.append({"id": item["id"], "pinned": item["commit"][:7], "remote": "", "status": f"error: {err}"})
    return results
