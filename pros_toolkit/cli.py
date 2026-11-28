"""Command-line interface."""
from __future__ import annotations

import argparse
from pathlib import Path
import tempfile
from typing import List, Optional

from . import __version__
from .core import load_lock
from .doctor import doctor
from .install import check_updates, install, rollback, uninstall, update, validate
from .integrations import INTEGRATIONS, cmd_integrations
from .manage import cmd_disable, cmd_enable, cmd_list, cmd_reset, cmd_status
from .project import deinit, init
from .tokens import RUNTIMES, tokens
from .upstream import fetch


def verify_pins(_args) -> int:
    """Maintainer helper: fetch every pin and compare it with the lock file."""
    bad = 0
    for item in load_lock()["upstream"]:
        with tempfile.TemporaryDirectory(prefix="pros-pin-") as tmp:
            actual = fetch(item, Path(tmp) / "item")
        same = actual == item["tree_sha256"]
        bad += not same
        print(f"[{'ok' if same else 'diff'}] {item['id']} {actual}")
    return 1 if bad else 0


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="pros", description="Shared skills and rules for coding agents.")
    root.add_argument("--version", action="version", version=__version__)
    commands = root.add_subparsers(dest="command", required=True)

    def add(name: str, handler, help_text: str, changes: bool = True, json_out: bool = False) -> argparse.ArgumentParser:
        command = commands.add_parser(name, help=help_text)
        command.set_defaults(handler=handler)
        if changes:
            command.add_argument("--dry-run", action="store_true", help="show changes and exit")
        if json_out:
            command.add_argument("--json", action="store_true", help="machine-readable JSON output")
        return command

    def add_yes(command: argparse.ArgumentParser) -> None:
        command.add_argument("--yes", action="store_true", help="apply without asking")

    def add_scope(command: argparse.ArgumentParser) -> None:
        command.add_argument("--global", dest="global_scope", action="store_true", help="apply globally instead of current project")
        command.add_argument("--agent", help="target one agent: claude, codex, cursor, antigravity, gemini")

    run = add("install", install, "install globally")
    add_yes(run)
    run.add_argument("--agents", help="comma list: claude,codex,cursor,antigravity,gemini (default: detected)")
    run.add_argument("--profile", default="all", help="comma list of profiles: core,frontend,security,context,learn,all")
    run.add_argument("--with-maestro", action="store_true", help="also install the pinned Maestro CLI")
    run.add_argument("--with-headroom", action="store_true", help="install optional headroom-ai in an isolated venv")
    run.add_argument("--skip-tools", action="store_true", help="skip graphify, specify and maestro")
    run.add_argument("--skip-upstream", action="store_true", help="skip pinned upstream skills")
    run.add_argument("--require-skillspector", action="store_true", help="fail if NVIDIA SkillSpector CLI is missing")
    run.add_argument("--semantic", action="store_true", help="enable optional SkillSpector LLM semantic scan")

    upd = add("update", update, "git pull, then reinstall")
    add_yes(upd)
    upd.add_argument("--profile", default="all", help="profiles to update")
    upd.add_argument("--item", help="update only one upstream item id")
    upd.add_argument("--require-skillspector", action="store_true")

    rb = add("rollback", rollback, "restore previous verified upstream resources")
    add_yes(rb)
    rb.add_argument("--list", action="store_true", help="list available rollback snapshots")
    rb.add_argument("--item", help="rollback a single upstream item id")
    rb.add_argument("--all", action="store_true", help="rollback all items with saved snapshots")
    rb.add_argument("--require-skillspector", action="store_true")

    add_yes(add("uninstall", uninstall, "reverse the global install"))
    add("doctor", doctor, "check the installation", changes=False)

    lst = add("list", cmd_list, "list skills and effective states", changes=False, json_out=True)
    add_scope(lst)

    st = add("status", cmd_status, "show skill status summary", changes=False, json_out=True)
    add_scope(st)

    en = add("enable", cmd_enable, "enable one, many, or all skills", json_out=True)
    add_yes(en)
    add_scope(en)
    en.add_argument("--all", action="store_true", help="enable all known skills")
    en.add_argument("skills", nargs="*", help="skill name(s)")

    dis = add("disable", cmd_disable, "disable one, many, or all skills", json_out=True)
    add_yes(dis)
    add_scope(dis)
    dis.add_argument("--all", action="store_true", help="disable all known skills")
    dis.add_argument("skills", nargs="*", help="skill name(s)")

    rst = add("reset", cmd_reset, "clear project skill overrides and restore inherited defaults", json_out=True)
    add_yes(rst)

    repo = add("init", init, "initialize Pros Toolkit for the current project", json_out=True)
    add_yes(repo)
    repo.add_argument("path", nargs="?", default=".")
    repo.add_argument("--status", action="store_true", help="inspect project initialization status")
    repo.add_argument("--skip-speckit", action="store_true", help="skip automatic Spec Kit initialization")
    repo.add_argument("--remove", action="store_true", help="alias for deinit")

    de = add("deinit", deinit, "remove toolkit-managed project config", json_out=True)
    add_yes(de)
    de.add_argument("path", nargs="?", default=".")

    integ = add("integrations", cmd_integrations, "manage project integrations", changes=False)
    isub = integ.add_subparsers(dest="int_action", required=True)
    il = isub.add_parser("list", help="list project integrations")
    il.add_argument("--json", action="store_true")
    for act in ("enable", "disable"):
        ip = isub.add_parser(act, help=f"{act} a project integration")
        ip.add_argument("name", choices=INTEGRATIONS)
        ip.add_argument("--yes", action="store_true")
        ip.add_argument("--dry-run", action="store_true")
        ip.add_argument("--json", action="store_true")

    val = add("validate", validate, "run security gate on installed upstream resources", changes=False)
    val.add_argument("--require-skillspector", action="store_true")
    val.add_argument("--semantic", action="store_true")
    add("check-updates", check_updates, "check remote upstream commits", changes=False)
    add("verify-pins", verify_pins, "maintainers: check lock hashes", changes=False)

    usage = add("tokens", tokens, "local token report", changes=False)
    usage.add_argument("--agent", choices=sorted(RUNTIMES), default="claude")
    usage.add_argument("--since", default="7d", help="period such as 7d")
    usage.add_argument("--session", action="store_true", help="latest session only")
    return root


def main(argv: Optional[List[str]] = None) -> int:
    args = parser().parse_args(argv)
    return args.handler(args)
