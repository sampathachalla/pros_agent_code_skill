# Current Toolkit Analysis (Baseline)

Generated: 2026-11-28
Repository: `/Users/sampath/Desktop/MindPros/agent_code_skill` (`https://github.com/sampathachalla/pros_agent_code_skill`)

## 1. Architecture Overview

`pros_agent_code_skill` is a cross-agent distribution and orchestration toolkit written in Python 3 (`pros.py` -> `pros_toolkit/`). It installs shared skills, global rules, and test-blocking permission adapters into `~/.pros-toolkit` and links them into supported coding agents:

- **Claude Code** (`~/.claude/skills`, `CLAUDE.md` managed block, `settings.json` `permissions.ask`)
- **Codex** (`~/.agents/skills`, `AGENTS.md` managed block, `rules/pros-toolkit.rules` `prefix_rule` execpolicy)
- **Cursor** (`~/.agents/skills`, per-repo `.cursor/rules/pros-toolkit.mdc` via `pros init`)
- **Antigravity** (`~/.gemini/config/skills`, `~/.gemini/config/rules/pros-toolkit.md`, `~/.gemini/antigravity-cli/settings.json` `permissions.ask` when `agy` is present)

### Core Modules
- `pros.py` / `pros_toolkit/cli.py`: CLI entry point (`install`, `update`, `uninstall`, `doctor`, `verify-pins`, `init`, `tokens`).
- `pros_toolkit/core.py`: `Manifest` state (`~/.pros-toolkit/manifest.json`), atomic file writes, backup/restore (`revert_file`), managed comment blocks (`<!-- pros-toolkit:start/end -->`), and `permissions.ask` JSON merging.
- `pros_toolkit/upstream.py`: Shallow sparse Git checkout (`git -c core.hooksPath=/dev/null`) into `~/.pros-toolkit/upstream/<id>`, deterministic `tree_hash` (SHA-256 over relative paths and file contents, rejecting symlinks), and `.verified` stamps.
- `pros_toolkit/install.py`: Builds `~/.pros-toolkit/skills` from `skills/` + upstream `"install": "skill"` items, generates `agents/openai.yaml` (`allow_implicit_invocation: false`) for manual skills, symlinks (or copies with `.pros-toolkit` marker) into agent skill dirs, installs `pros` launcher to `~/.local/bin/pros`, installs pinned PyPI tools (`graphifyy`, `specify-cli`) via `uv tool install`, and optionally installs pinned Maestro.
- `pros_toolkit/agents.py`: Agent detection, skill/rule paths, and `adapters/test-commands.json` translation to Claude/Antigravity/Codex ask rules.
- `pros_toolkit/tokens.py`: Local-only token reporting via upstream `token-usage` (`token_usage.py`) and pinned `ccusage` via `npx`.
- `pros_toolkit/doctor.py`: Health checks for agents, skills, upstream verification stamps, tools, token reporting, and MCP availability (`graphify-mcp`).
- `pros_toolkit/project.py`: `pros init` to write/remove `.cursor/rules/pros-toolkit.mdc`.

## 2. Existing Skills & Responsibilities

### Local Custom Skills (12)
1. `pros-plan` (manual): Feature planning without editing code; delegates to Spec Kit when a spec is requested.
2. `pros-implement` (manual): Implements tasks with the smallest change, following Karpathy Guidelines.
3. `pros-review` (manual): Reviews changed files using upstream `ponytail-review` resource.
4. `pros-audit` (manual): Audits whole repository using upstream `ponytail-audit` resource.
5. `pros-design` (manual): Applies `hallmark` on web or `mobile-design` on React Native/Expo.
6. `pros-graph` (auto + manual): Inspects codebase relationships using Graphify.
7. `pros-test-web` (manual): Runs Playwright tests.
8. `pros-test-mobile` (manual): Runs Maestro flows.
9. `pros-test-components` (manual): Runs React Native Testing Library tests.
10. `pros-tokens` (manual): Reports token usage via `pros tokens`.
11. `pros-egm` (manual): Routes large design/spec work to Google's Elephant-Goldfish Model (`elephant-goldfish-model`) plugin.
12. `mobile-design` (auto): Design guidance for React Native and Expo screens.

### Upstream Skills & Resources (`toolkit.lock.json`)
- **Skills** (`install: "skill"`, linked into agent skill dirs):
  - `karpathy-guidelines` (`multica-ai/andrej-karpathy-skills`)
  - `hallmark` (`Nutlope/hallmark`)
  - `mcp-builder` (`anthropics/skills`)
  - `skill-creator` (`anthropics/skills`)
- **Resources** (`install: "resource"`, kept in `~/.pros-toolkit/upstream/<id>`):
  - `ponytail-review`, `ponytail-audit` (`DietrichGebert/ponytail`)
  - `token-usage` (`Wicked-Sick-Ltd/token-usage`)
- **PyPI**: `graphifyy==0.9.103`, `specify-cli==1.3.2`
- **npm**: `ccusage==20.0.48`
- **Binary**: `Maestro==2.12.1` (optional `--with-maestro`)

## 3. Baseline Test Results

Executed `python3 -m unittest discover -s tests -v` on 2026-11-28:
- **18 tests ran in 1.349s — OK (all 18 passed)**.
- Suites covered: `test_toolkit.Ask`, `test_toolkit.Block`, `test_toolkit.Generated`, `test_toolkit.Sandbox`.

## 4. Known Gaps & Limitations (Baseline)

1. **No pre-install security gate**: `upstream.py` verifies `tree_sha256` and rejects symlinks, but performs no static security scan (e.g., SkillSpector) on upstream skill instructions, scripts, or dependencies.
2. **No installation profiles**: All upstream skills install together unless `--skip-upstream` is passed.
3. **No dedicated security, debugging, release, setup, learning, or context optimization skills**: Missing `pros-security`, `pros-debug`, `pros-release`, `pros-learn`, `pros-setup`, and `pros-context`.
4. **No update/rollback granularity**: `pros update` runs `git pull --ff-only` and full reinstall; no `check-updates`, selective update, or staged transactional rollback of `~/.pros-toolkit/skills` / `upstream`.
5. **Lockfile schema**: Minimal (`id`, `install`, `repo`, `commit`, `paths`, `strip`, `tree_sha256`); lacks license, profile, dependency type, dependent skills, and security scan metadata.
6. **Cross-agent gaps**: Cursor lacks global permission enforcement; Antigravity IDE/App lack `permissions.ask` enforcement (only `agy` CLI enforces it); Gemini CLI is not yet explicitly modeled in `agents.py`.
