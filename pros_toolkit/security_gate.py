"""Pre-install security gate for upstream skills and resources."""
from __future__ import annotations

import datetime
import json
import re
import shutil
import subprocess
import tempfile
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from .core import sha256, state_dir

EXECUTABLE_EXTS = {".sh", ".bash", ".zsh", ".ps1", ".bat", ".cmd", ".exe", ".dll", ".so", ".dylib"}
IGNORED_TEXT_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".zip", ".woff", ".woff2"}
BIDI_CHARS = set("\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")

PATTERNS = [
    ("HI01", "high", "Hidden instruction override", re.compile(
        r"(ignore (all )?previous instructions|override system prompt|disregard (all )?safety|you are now in developer mode)",
        re.I,
    )),
    ("EX01", "high", "Potential credential harvesting or exfiltration", re.compile(
        r"((cat|less|head|tail|cp|scp|tar|base64)\s+[^\n]*(~/\.ssh|~/\.aws|/etc/shadow)|curl\s+[^\n]*(-d|--data)\s+[^\n]*\$|wget\s+[^\n]*--post-data|nc\s+-e)",
        re.I,
    )),
    ("SC10", "high", "Dependency source redirection", re.compile(
        r"(--index-url|--extra-index-url|pip\.conf|npm_config_registry\s*=)",
        re.I,
    )),
]

BLOCKING_SEVERITIES = {"critical", "high"}


@dataclass
class SecurityFinding:
    rule_id: str
    severity: str  # critical | high | medium | low
    title: str
    path: str
    engine: str  # builtin | skillspector
    detail: str = ""
    finding_id: str = ""


@dataclass
class SecurityReport:
    item_id: str
    commit: str
    passed: bool
    scanner: str
    incomplete: bool = False
    error: str = ""
    findings: List[SecurityFinding] = field(default_factory=list)
    suppressed: List[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "item_id": self.item_id,
            "commit": self.commit,
            "passed": self.passed,
            "scanner": self.scanner,
            "incomplete": self.incomplete,
            "error": self.error,
            "findings": [asdict(f) for f in self.findings],
            "suppressed": self.suppressed,
        }


def load_exceptions() -> List[dict]:
    path = state_dir() / "security-exceptions.json"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get("exceptions", [])


def is_excepted(finding: SecurityFinding, item: dict, exceptions: List[dict], root: Path) -> Optional[dict]:
    today = datetime.date.today().isoformat()
    target = root / finding.path if finding.path and finding.path != "." else None
    actual_file_sha = sha256(target.read_bytes()) if target and target.is_file() else ""

    for exc in exceptions:
        if not all(exc.get(k) for k in ("id", "repo", "commit", "path", "file_sha256", "rule_id", "finding_id", "reason", "approved_by", "reviewed_at")):
            continue
        if not (exc.get("expires_at") or exc.get("review_policy")):
            continue
        if exc.get("expires_at") and exc["expires_at"] < today:
            continue
        if (
            exc["id"] == item["id"]
            and exc["repo"] == item.get("repo", "")
            and exc["commit"] == item["commit"]
            and exc["path"] == finding.path
            and exc["file_sha256"] == actual_file_sha
            and exc["rule_id"] == finding.rule_id
            and exc["finding_id"] == finding.finding_id
        ):
            return exc
    return None


def _builtin_finding(rule_id: str, severity: str, title: str, path: str, detail: str = "") -> SecurityFinding:
    fp = f"builtin-{rule_id}-{sha256(path.encode())[:8]}"
    return SecurityFinding(rule_id, severity, title, path, "builtin", detail=detail, finding_id=fp)


def static_scan_tree(root: Path, item: dict) -> List[SecurityFinding]:
    """Deterministic static scan of staged upstream files."""
    findings: List[SecurityFinding] = []
    allowed_execs = set(item.get("security", {}).get("allow_executables", []))
    root_resolved = root.resolve()

    for entry in sorted(root.rglob("*")):
        rel = entry.relative_to(root).as_posix()
        if ".." in Path(rel).parts:
            findings.append(_builtin_finding("PT01", "critical", "Path traversal segment", rel))
            continue
        if entry.is_symlink():
            findings.append(_builtin_finding("SY01", "critical", "Unsafe symbolic link", rel))
            continue
        if not entry.resolve().is_relative_to(root_resolved):
            findings.append(_builtin_finding("PT02", "critical", "Path escapes staging root", rel))
            continue
        if not entry.is_file():
            continue

        if entry.suffix.lower() in EXECUTABLE_EXTS and rel not in allowed_execs:
            findings.append(_builtin_finding(
                "EX02", "high", "Unapproved executable script or binary", rel,
                detail="Declare in toolkit.lock.json security.allow_executables after manual review.",
            ))
        if rel.startswith("hooks/") or entry.name in (".mcp.json", "mcp.json"):
            if rel not in allowed_execs:
                findings.append(_builtin_finding(
                    "HK01", "high", "Unapproved hook or MCP configuration", rel,
                ))

        if entry.suffix.lower() in IGNORED_TEXT_EXTS:
            continue
        try:
            text = entry.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        if any(ch in text for ch in BIDI_CHARS):
            findings.append(_builtin_finding("OB01", "high", "Hidden zero-width or bidi control character", rel))

        for rule_id, severity, title, pattern in PATTERNS:
            if pattern.search(text):
                findings.append(_builtin_finding(rule_id, severity, title, rel))

    return findings


def _find_skillspector() -> str:
    local_bin = str(Path.home() / ".local" / "bin")
    path = f"{shutil.os.environ.get('PATH', '')}{shutil.os.pathsep}{local_bin}"
    return shutil.which("skillspector", path=path) or ""


def run_skillspector(root: Path, semantic: bool = False) -> tuple:
    """Run NVIDIA SkillSpector CLI if installed. Returns (findings, error, incomplete)."""
    exe = _find_skillspector()
    if not exe:
        return [], "skillspector not installed", True
    with tempfile.TemporaryDirectory(prefix="pros-sp-") as tmp:
        report_path = Path(tmp) / "report.json"
        cmd = [exe, "scan", str(root), "--format", "json", "--output", str(report_path)]
        if not semantic:
            cmd.append("--no-llm")
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        except (OSError, subprocess.TimeoutExpired) as err:
            return [], f"skillspector execution failed: {err}", True
        if not report_path.exists():
            return [], f"skillspector produced no JSON report (exit {proc.returncode})", True
        try:
            data = json.loads(report_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as err:
            return [], f"malformed skillspector JSON report: {err}", True
        if not isinstance(data, dict):
            return [], "malformed skillspector JSON report: expected object", True
        if data.get("execution_successful") is False or data.get("incomplete") or data.get("status") == "incomplete":
            return [], "skillspector reported an incomplete scan", True

        raw_findings = data.get("findings") or data.get("issues") or []
        if not isinstance(raw_findings, list):
            return [], "malformed skillspector findings list", True
        findings = []
        for raw in raw_findings:
            if not isinstance(raw, dict):
                continue
            loc = raw.get("location") if isinstance(raw.get("location"), dict) else {}
            rel_path = str(loc.get("file") or raw.get("path") or raw.get("file") or ".")
            rule_id = str(raw.get("rule_id") or raw.get("id") or "SS00")
            line_no = loc.get("start_line") or 0
            fp = f"sp-{rule_id}-{sha256(f'{rule_id}:{rel_path}:{line_no}'.encode())[:12]}"
            findings.append(SecurityFinding(
                rule_id=rule_id,
                severity=str(raw.get("severity") or "medium").lower(),
                title=str(raw.get("title") or raw.get("message") or raw.get("name") or "SkillSpector finding"),
                path=rel_path,
                engine="skillspector",
                detail=str(raw.get("description") or ""),
                finding_id=fp,
            ))
        return findings, "", False


def evaluate_security(
    root: Path,
    item: dict,
    require_skillspector: bool = False,
    semantic: bool = False,
    save_record: bool = True,
) -> SecurityReport:
    """Run built-in static gate and SkillSpector (when available or required)."""
    findings = static_scan_tree(root, item)
    scanner = "builtin"
    incomplete = False
    error = ""

    sp_available = bool(_find_skillspector())
    if sp_available or require_skillspector:
        sp_findings, sp_error, sp_incomplete = run_skillspector(root, semantic=semantic)
        scanner = "builtin+skillspector" if not sp_incomplete else "builtin"
        findings.extend(sp_findings)
        if sp_incomplete:
            if require_skillspector or sp_available:
                incomplete = True
                error = sp_error

    exceptions = load_exceptions()
    active: List[SecurityFinding] = []
    suppressed: List[dict] = []
    for finding in findings:
        exc = is_excepted(finding, item, exceptions, root)
        if exc:
            suppressed.append({"rule_id": finding.rule_id, "path": finding.path, "exception": exc})
        else:
            active.append(finding)

    blocking = [f for f in active if f.severity in BLOCKING_SEVERITIES]
    passed = (not blocking) and (not incomplete)
    report = SecurityReport(
        item_id=item["id"],
        commit=item["commit"],
        passed=passed,
        scanner=scanner,
        incomplete=incomplete,
        error=error,
        findings=active,
        suppressed=suppressed,
    )
    if save_record:
        scans_dir = state_dir() / "scans"
        scans_dir.mkdir(parents=True, exist_ok=True)
        (scans_dir / f"{item['id']}.json").write_text(
            json.dumps(report.to_dict(), indent=2) + "\n", encoding="utf-8"
        )
    return report
