"""Tests for global/project/agent skill management, precedence, init/deinit, integrations, and JSON CLI."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class V2ManagementAndInit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "home"
        self.repo = Path(self.tmp.name) / "repo"
        self.other_repo = Path(self.tmp.name) / "other_repo"
        self.home.mkdir()
        self.repo.mkdir()
        self.other_repo.mkdir()
        (self.home / ".claude").mkdir()
        (self.home / ".codex").mkdir()
        (self.home / ".cursor").mkdir()
        (self.home / ".gemini" / "antigravity-cli").mkdir(parents=True)
        (self.repo / "package.json").write_text(json.dumps({
            "name": "app",
            "workspaces": ["packages/*"],
            "dependencies": {"react": "18.0.0"},
            "devDependencies": {"@playwright/test": "1.40.0"},
        }))
        self.env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home)}
        self.env.pop("CLAUDE_CONFIG_DIR", None)
        self.env.pop("CODEX_HOME", None)

        res = self._pros("install", "--agents", "claude,codex,cursor,antigravity,gemini", "--yes", "--skip-tools", "--skip-upstream", cwd=self.home)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def tearDown(self):
        self.tmp.cleanup()

    def _pros(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(ROOT / "pros.py"), *args],
            env=self.env,
            cwd=str(cwd or self.repo),
            capture_output=True,
            text=True,
        )

    def test_global_enable_disable_and_discovery_links(self):
        # Disable pros-design globally -> symlink removed from all agent folders, source preserved
        d = self._pros("disable", "pros-design", "--global", "--json")
        self.assertEqual(d.returncode, 0, d.stdout + d.stderr)
        self.assertFalse((self.home / ".claude" / "skills" / "pros-design").exists())
        self.assertTrue((self.home / ".pros-toolkit" / "skills" / "pros-design" / "SKILL.md").is_file())

        # Re-enable globally -> symlink restored without reinstalling
        e = self._pros("enable", "pros-design", "--global", "--json")
        self.assertEqual(e.returncode, 0, e.stdout + e.stderr)
        self.assertTrue((self.home / ".claude" / "skills" / "pros-design" / "SKILL.md").is_file())

    def test_global_all_and_agent_specific_disable(self):
        res = self._pros("disable", "--all", "--global", "--agent", "claude", "--json")
        self.assertEqual(res.returncode, 0)
        self.assertFalse((self.home / ".claude" / "skills" / "pros-plan").exists())
        # Gemini still has its link
        self.assertTrue((self.home / ".gemini" / "skills" / "pros-plan" / "SKILL.md").is_file())

        res2 = self._pros("enable", "--all", "--global", "--agent", "claude", "--json")
        self.assertEqual(res2.returncode, 0)
        self.assertTrue((self.home / ".claude" / "skills" / "pros-plan" / "SKILL.md").is_file())

        # Shared .agents/skills note for codex/cursor
        cur = self._pros("disable", "pros-design", "--global", "--agent", "cursor", "--json")
        self.assertEqual(cur.returncode, 0)
        self.assertIn("share", " ".join(json.loads(cur.stdout)["notes"]))

    def test_multiple_skills_and_invalid_skill_rejected(self):
        ok = self._pros("disable", "pros-plan", "pros-debug", "--json")
        self.assertEqual(ok.returncode, 0)
        bad = self._pros("disable", "nonexistent-skill")
        self.assertNotEqual(bad.returncode, 0)

    def test_precedence_and_project_isolation(self):
        # Global disable cannot be bypassed by project enable
        self.assertEqual(self._pros("disable", "pros-design", "--global").returncode, 0)
        blocked = self._pros("enable", "pros-design", "--json")
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("globally disabled", json.loads(blocked.stdout)["error"])

        # Project disable in repo does not affect other_repo or global links
        self.assertEqual(self._pros("disable", "pros-audit").returncode, 0)
        self.assertTrue((self.home / ".claude" / "skills" / "pros-audit" / "SKILL.md").is_file())
        st_other = json.loads(self._pros("status", "--json", cwd=self.other_repo).stdout)
        other_audit = [s for s in st_other["skills"] if s["skill"] == "pros-audit"][0]
        self.assertEqual(other_audit["state"], "enabled")

        # Reset restores inherited defaults
        self.assertEqual(self._pros("reset", "--json").returncode, 0)
        st_repo = json.loads(self._pros("status", "--json").stdout)
        repo_audit = [s for s in st_repo["skills"] if s["skill"] == "pros-audit"][0]
        self.assertEqual(repo_audit["state"], "enabled")

    def test_security_blocked_skill_cannot_be_enabled(self):
        scans = self.home / ".pros-toolkit" / "scans"
        scans.mkdir(parents=True, exist_ok=True)
        (scans / "hallmark.json").write_text(json.dumps({"item_id": "hallmark", "passed": False}))
        res = self._pros("enable", "hallmark", "--global", "--json")
        self.assertEqual(res.returncode, 1)
        self.assertIn("security-blocked", json.loads(res.stdout)["error"])

    def test_init_idempotent_preserves_existing_and_deinit(self):
        # Dry run changes nothing
        dry = self._pros("init", "--dry-run", "--json")
        self.assertEqual(dry.returncode, 0)
        self.assertFalse((self.repo / ".pros" / "project.json").exists())

        # Init detects stack & monorepo, writes config & cursor rule
        init1 = self._pros("init", "--yes", "--skip-speckit", "--json")
        self.assertEqual(init1.returncode, 0)
        self.assertTrue(json.loads(init1.stdout)["changed"])
        cfg = json.loads((self.repo / ".pros" / "project.json").read_text())
        self.assertTrue(cfg["stack"]["monorepo"])
        self.assertIn("react", cfg["stack"]["frameworks"])

        # Repeated init is idempotent
        init2 = self._pros("init", "--yes", "--skip-speckit", "--json")
        self.assertFalse(json.loads(init2.stdout)["changed"])

        # Preserve user spec & source on deinit
        (self.repo / ".specify").mkdir()
        (self.repo / ".specify" / "spec.md").write_text("# My Spec\n")
        de = self._pros("deinit", "--yes", "--json")
        self.assertEqual(de.returncode, 0)
        self.assertFalse((self.repo / ".pros" / "project.json").exists())
        self.assertFalse((self.repo / ".cursor" / "rules" / "pros-toolkit.mdc").exists())
        self.assertTrue((self.repo / ".specify" / "spec.md").is_file())

    def test_integrations_list_enable_disable_preserves_data(self):
        listed = json.loads(self._pros("integrations", "list", "--json").stdout)
        names = {i["name"]: i for i in listed["integrations"]}
        self.assertEqual(names["maestro"]["state"], "not-applicable")
        self.assertEqual(names["playwright"]["state"], "inherited")

        # Not-applicable integration rejected
        bad = self._pros("integrations", "enable", "maestro", "--json")
        self.assertEqual(bad.returncode, 1)

        # Disabling speckit preserves .specify/
        (self.repo / ".specify").mkdir()
        (self.repo / ".specify" / "keep.md").write_text("keep")
        dis = self._pros("integrations", "disable", "speckit", "--json")
        self.assertEqual(dis.returncode, 0)
        self.assertTrue((self.repo / ".specify" / "keep.md").is_file())


if __name__ == "__main__":
    unittest.main()
