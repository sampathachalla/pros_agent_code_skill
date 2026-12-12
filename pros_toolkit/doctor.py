"""Health checks. Runs nothing that launches a browser, emulator or test suite."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from . import agents as ag
from .core import Manifest, load_lock, state_dir

COMMANDS = ("pros-plan", "pros-implement", "pros-review", "pros-audit", "pros-design", "pros-graph",
            "pros-test-web", "pros-test-mobile", "pros-test-components", "pros-tokens", "pros-egm",
            "pros-security", "pros-debug", "pros-release", "pros-learn", "pros-setup", "pros-context",
            "pros-scrollytelling", "pros-cinematic-design", "pros-2d-animation", "pros-3d-animation",
            "pros-parallax", "pros-product-visualization", "pros-isometric", "pros-claymorphism",
            "pros-kinetic-typography", "pros-motion-design")


def find(name: str) -> str:
    """Like shutil.which, but also checks where the toolkit and uv install tools."""
    path = os.pathsep.join([os.environ.get("PATH", ""), str(Path.home() / ".local" / "bin")])
    return shutil.which(name, path=path) or ""


class Report:
    def __init__(self) -> None:
        self.failed = 0

    def __call__(self, level: str, message: str) -> None:
        self.failed += level == "fail"
        print(f"[{level}] {message}")


def version(command: list) -> str:
    try:
        run = subprocess.run(command, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    lines = (run.stdout or run.stderr).strip().splitlines()
    return lines[-1][:60] if run.returncode == 0 and lines else ""


def check_agents(report: Report, manifest: Manifest) -> None:
    print("\nAgents")
    for agent in ag.all_agents():
        managed = agent.id in manifest.agents
        if not agent.detected and not managed:
            report("info", f"{agent.name}: not detected")
            continue
        report("ok" if managed else "warn",
               f"{agent.name}: {'installed' if managed else 'detected, not installed'}; tests {agent.enforcement}")
        if not managed:
            continue
        for directory in agent.skills_dirs:
            missing = [name for name in COMMANDS if not (directory / name / "SKILL.md").exists()]
            report("fail" if missing else "ok",
                   f"  {directory}: " + (f"missing {', '.join(missing)}" if missing else f"all {len(COMMANDS)} commands present"))
        for path in (agent.rules_block, agent.rules_file, agent.codex_rules, agent.ask_settings):
            if path:
                report("ok" if path.exists() else "fail", f"  {path}")


def check_skills(report: Report) -> None:
    print("\nSkills")
    root = state_dir() / "skills"
    names = sorted(p.name for p in root.iterdir()) if root.exists() else []
    report("ok" if names else "fail", f"{len(names)} skills: {', '.join(names)}")
    for item in load_lock()["upstream"]:
        stamp = state_dir() / "upstream" / f"{item['id']}.verified"
        good = stamp.exists() and stamp.read_text().strip() == item["tree_sha256"]
        scan_file = state_dir() / "scans" / f"{item['id']}.json"
        scan_note = ""
        if scan_file.exists():
            scan = json.loads(scan_file.read_text(encoding="utf-8"))
            scan_note = f", scan={'pass' if scan.get('passed') else 'FAIL'} ({scan.get('scanner', 'builtin')})"
        report("ok" if good else "warn",
               f"{item['id']}: {'verified at ' + item['commit'][:7] + scan_note if good else 'not installed'}")
    sp = find("skillspector")
    report("ok" if sp else "info",
           f"skillspector: {'available' if sp else 'not installed (using built-in static gate)'}")
    hr_venv = state_dir() / "venv-headroom" / "bin" / "python"
    hr = find("headroom") or (str(hr_venv) if hr_venv.exists() else "")
    report("info", f"headroom-ai: {'available (opt-in)' if hr else 'not installed (optional: pros install --with-headroom)'}")


def check_tools(report: Report) -> None:
    print("\nTools")
    lock = load_lock()
    for name, pin in (("graphify", lock["pypi"]["graphifyy"]), ("specify", lock["pypi"]["specify-cli"])):
        found = version([find(name), "--version"]) if find(name) else ""
        report("ok" if found else "warn", f"{name}: {found or 'not installed'} (pin {pin})")
    maestro = find("maestro")
    found = version([maestro, "--version"]) if maestro else ""
    report("ok" if found else "info", f"maestro: {found or 'not installed (pros install --with-maestro)'}")
    report("ok" if shutil.which("java") else "info", f"java for maestro: {'found' if shutil.which('java') else 'missing'}")
    run = subprocess.run(["npm", "ls", "-g", "--depth=0", "puppeteer-core"], capture_output=True, text=True) \
        if shutil.which("npm") else None
    if run and "puppeteer-core" in run.stdout:
        report("warn", "puppeteer-core is global: Hallmark can open a browser during builds")
    print("\nThis project (not run, only detected)")
    package = Path("package.json")
    deps = {}
    if package.exists():
        data = json.loads(package.read_text(encoding="utf-8"))
        deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    report("info", f"Playwright: {'found' if '@playwright/test' in deps else 'not in package.json'}")
    report("info", f"RN Testing Library: {'found' if '@testing-library/react-native' in deps else 'not in package.json'}")
    report("info", f"Maestro flows: {'found' if Path('.maestro').is_dir() else 'no .maestro folder'}")


def check_tokens(report: Report) -> None:
    print("\nToken reporting")
    script = state_dir() / "upstream" / "token-usage" / "scripts" / "token_usage.py"
    good = script.exists() and version([sys.executable, "-I", str(script), "report", "--help"])
    report("ok" if good else "fail", f"token-usage: {'runs locally' if good else 'not working'}")
    pin = load_lock()["npm"]["ccusage"]
    found = version(["npx", "--yes", f"ccusage@{pin}", "--version"]) if shutil.which("npx") else ""
    report("ok" if found else "warn", f"ccusage: {found or 'npx could not run it'} (pin {pin})")


def check_mcp(report: Report) -> None:
    print("\nMCP")
    found = find("graphify-mcp")
    report("info", f"graphify-mcp: {'available' if found else 'not installed'}. The toolkit configures no MCP servers.")


def doctor(_args) -> int:
    report = Report()
    manifest = Manifest()
    print(f"Toolkit: {state_dir()} ({'installed' if manifest.path.exists() else 'not installed'})")
    on_path = shutil.which("pros") and shutil.which("graphify")
    report("ok" if on_path else "warn", "tools on PATH" if on_path else
           f"add {Path.home() / '.local' / 'bin'} to PATH so agents can find pros, graphify, specify and maestro")
    check_agents(report, manifest)
    check_skills(report)
    check_tools(report)
    check_tokens(report)
    check_mcp(report)
    print(f"\n{report.failed} failed checks." if report.failed else "\nAll required checks passed.")
    return 1 if report.failed else 0
