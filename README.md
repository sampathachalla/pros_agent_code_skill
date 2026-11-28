# Pros Agent Code Skill Toolkit (V2)

One global setup for coding agents. Install it once and **Claude Code**, **Codex**, **Cursor**, **Antigravity**, and **Gemini CLI** share the same 18 `pros-*` skills, coding/security/testing rules, and verified upstream resources across every project.

**Contents:**
1. [Global Installation](#1-global-installation)
2. [Agent-Specific Installation & Compatibility](#2-agent-specific-installation--compatibility)
3. [Per-Project Initialization](#3-per-project-initialization)
4. [Per-Feature Workflows](#4-per-feature-workflows)
5. [Optional Runtime Dependencies](#5-optional-runtime-dependencies)
6. [Maintenance Commands](#6-maintenance-commands)

---

## 1. Global Installation

Install once per machine. Global skills work in every repository without reinstalling per project.

### Required vs. Optional Dependencies

| Dependency | Required? | Scope | Purpose |
|---|---|---|---|
| `python3` (3.9+, 3.12+ for SkillSpector) | **Required** | Global | Runs `pros` CLI and installers |
| `git` | **Required** | Global | Fetches pinned upstream resources |
| `uv` | Optional (recommended) | Global | Installs `graphifyy`, `specify-cli`, `skillspector`, and isolated `headroom-ai` |
| Node.js / `npx` | Optional | Global | Runs `ccusage` for daily token cost tables |
| `skillspector` (`v2.13.7`) | Optional (recommended) | Global | NVIDIA SkillSpector static security gate (`--no-llm`) |
| `maestro` (`2.12.1`) + Java | Optional | Global | Mobile UI testing (`pros install --with-maestro`) |
| `headroom-ai` (`0.45.0`) | Optional | Global (isolated venv) | Context compression (`pros install --with-headroom`) |

### Exact Global Installation Commands

**macOS & Linux:**
```sh
git clone https://github.com/sampathachalla/pros_agent_code_skill.git
cd pros_agent_code_skill
./scripts/install.sh --dry-run                 # preview every change
./scripts/install.sh                           # shows diff and asks confirmation
```

Install specific profiles or optional runtimes:
```sh
./scripts/install.sh --profile core,security   # profiles: core, frontend, security, context, learn, all
./scripts/install.sh --with-maestro            # include pinned Maestro CLI
./scripts/install.sh --with-headroom           # include opt-in isolated headroom-ai
```

If `pros` is not on your `PATH` after installing:
```sh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zprofile   # or ~/.bashrc on Linux
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/sampathachalla/pros_agent_code_skill.git
cd pros_agent_code_skill
.\scripts\install.ps1 --dry-run
.\scripts\install.ps1
```
*(Note: `install.ps1` is provided in `scripts/` but has not been tested on Windows in this release.)*

### Complete Skill & Upstream Inventory

#### Custom Pros Skills (18)
All 18 live in `skills/` and are linked globally to every detected agent:

| Skill | Mode | Responsibility |
|---|---|---|
| `pros-setup` | Manual | Inspects repo stack/init state and recommends missing setup |
| `pros-plan` | Manual | Plans features, clarifies requirements, domain modeling, routes to Spec Kit |
| `pros-design` | Manual | Web UI (`hallmark` + `impeccable`) or mobile UI (`mobile-design`) |
| `pros-implement` | Manual | Minimal incremental implementation + conditional React/Next.js checks |
| `pros-debug` | Manual | Systematic root-cause debugging and minimal regression fixes |
| `pros-test-web` | Manual | Runs Playwright tests and browser QA checks |
| `pros-test-mobile` | Manual | Runs Maestro mobile flows |
| `pros-test-components` | Manual | Runs React / React Native component tests (Jest / Vitest) |
| `pros-review` | Manual | Diff code review (`ponytail-review`) + patch-risk & frontend perf checks |
| `pros-audit` | Manual | Whole-repo architecture/quality/tech-debt audit (`ponytail-audit`) |
| `pros-security` | Manual | Threat modeling, security audit, and fix verification |
| `pros-release` | Manual | Release readiness, changelog, deployment & rollback checklist |
| `pros-graph` | Auto + Manual | Inspects codebase relationships with Graphify |
| `pros-tokens` | Manual | Local session token usage and cost report (`token-usage` + `ccusage`) |
| `pros-context` | Manual | Context engineering and opt-in Headroom compression guidance |
| `pros-egm` | Manual | Routes large architectural specs to Elephant-Goldfish Model (EGM) |
| `pros-learn` | Manual | Local-only engineering observations and skill improvement proposals |
| `mobile-design` | Auto | React Native and Expo UI design guidance |

#### Standalone Globally Installed Upstream Skills (4)
Linked directly into agent skill directories (`install: "skill"` in `toolkit.lock.json`):
1. `karpathy-guidelines` (`multica-ai/andrej-karpathy-skills`)
2. `hallmark` (`Nutlope/hallmark`)
3. `mcp-builder` (`anthropics/skills`)
4. `skill-creator` (`anthropics/skills`)

#### Complete List of Pinned Upstream Resources (15)
All 15 are pinned by commit SHA and `tree_sha256` in `toolkit.lock.json`:

| ID | Type | Profile | Install Scope | Source Repository |
|---|---|---|---|---|
| `karpathy-guidelines` | Skill | `core` | Global skill link | `multica-ai/andrej-karpathy-skills` |
| `hallmark` | Skill | `frontend` | Global skill link | `Nutlope/hallmark` |
| `mcp-builder` | Skill | `core` | Global skill link | `anthropics/skills` |
| `skill-creator` | Skill | `core` | Global skill link | `anthropics/skills` |
| `ponytail-review` | Reference | `core` | `~/.pros-toolkit/upstream/` | `DietrichGebert/ponytail` |
| `ponytail-audit` | Reference | `core` | `~/.pros-toolkit/upstream/` | `DietrichGebert/ponytail` |
| `token-usage` | Script | `core` | `~/.pros-toolkit/upstream/` | `Wicked-Sick-Ltd/token-usage` |
| `claude-setup` | Reference | `core` | `~/.pros-toolkit/upstream/` | `anthropics/claude-plugins-official` |
| `gstack-ops` | Reference | `core` | `~/.pros-toolkit/upstream/` | `garrytan/gstack` |
| `mattpocock-engineering` | Reference | `core` | `~/.pros-toolkit/upstream/` | `mattpocock/skills` |
| `impeccable-critique` | Reference | `frontend` | `~/.pros-toolkit/upstream/` | `pbakaus/impeccable` |
| `cloudflare-security-audit` | Reference | `security` | `~/.pros-toolkit/upstream/` | `cloudflare/security-audit-skill` |
| `codex-security` | Reference | `security` | `~/.pros-toolkit/upstream/` | `openai/codex-security` |
| `headroom-skill` | Reference | `context` | `~/.pros-toolkit/upstream/` | `headroomlabs-ai/headroom` |
| `task-observer` | Reference | `learn` | `~/.pros-toolkit/upstream/` | `SquidyInk/task-observer` |

---

## 2. Agent-Specific Installation & Compatibility

`pros install` auto-detects installed agents, or you can target specific ones with `--agents claude,codex,cursor,antigravity,gemini`.

| Agent | Global Skills Path | Global Rules Path | Test-Blocking Enforcement | Manual-Only Enforcement |
|---|---|---|---|---|
| **Claude Code** | `~/.claude/skills` | `~/.claude/CLAUDE.md` | Enforced (`permissions.ask`) | Enforced (`disable-model-invocation`) |
| **Codex** | `~/.agents/skills` | `~/.codex/AGENTS.md` | Enforced (`execpolicy` `prefix_rule`) | Enforced (`agents/openai.yaml`) |
| **Cursor** | `~/.agents/skills` | Per-repo (`pros init`) | Instructions only | Enforced (caveat in `.agents/skills`) |
| **Antigravity** | `~/.gemini/config/skills` | `~/.gemini/config/rules/pros-toolkit.md` | Enforced in `agy`; instructions only in App/IDE | Instructions only |
| **Gemini CLI** | `~/.gemini/skills` | `~/.gemini/GEMINI.md` | Instructions only | Instructions only |

See [docs/architecture/agent-compatibility.md](docs/architecture/agent-compatibility.md) and [docs/compatibility.md](docs/compatibility.md) for details.

---

## 3. Per-Project Initialization

Global `pros-*` skills work in every repository immediately. Only run per-project commands when a repository needs Cursor rules, Spec Kit, or Graphify. All initialization steps are idempotent.

### New Project Initialization
```sh
# 1. Add always-on Cursor rules (safe to rerun; no-op if unchanged)
pros init

# 2. Optional: Add Spec Kit (/speckit-* commands) for spec-driven development
specify init --here --force --non-interactive --integration claude --script sh
specify integration install codex
specify integration install cursor-agent
specify integration install agy --force

# 3. Optional: For large repos, build Graphify map and ignore output
graphify update .
git check-ignore graphify-out || printf '\ngraphify-out/\n' >> .gitignore
```

### Existing Project Onboarding
Run `/pros-setup preview` in your agent chat first. It inspects the repo read-only, detects what is already initialized, and recommends **only missing** configurations without duplicating files or `.gitignore` entries.

| Artifact | Commit to Git? | Notes |
|---|---|---|
| `.cursor/rules/pros-toolkit.mdc` | Yes | Created by `pros init` |
| `.specify/` | Yes | Created by `specify init` (manages its own `.gitignore`) |
| `.gitignore` (`graphify-out/`) | Yes | Verify with `git check-ignore graphify-out` |
| `graphify-out/` | No | Local generated graph |

---

## 4. Per-Feature Workflows

### Recommended Lifecycle
```
pros-setup -> pros-plan -> [pros-design] -> pros-implement -> pros-test-* -> pros-review -> [pros-security | pros-audit] -> pros-release
```
Small tasks only invoke the relevant skill (e.g., `/pros-debug` for a bug, `/pros-implement` for a small fix). Use `/name` in Claude/Cursor/Antigravity/Gemini or `$name` in Codex.

### Skill Invocation Examples
- `/pros-setup preview` — inspect repo stack and missing setup
- `/pros-plan add password reset` — plan feature without editing code
- `/pros-design a settings screen` — web (`hallmark` + `impeccable`) or mobile (`mobile-design`)
- `/pros-implement add the reset endpoint` — minimal implementation
- `/pros-debug login returns 500` — systematic root-cause debugging
- `/pros-test-web` / `/pros-test-mobile` / `/pros-test-components` — explicit test execution
- `/pros-review` — diff review + patch-risk & conditional React/Next.js perf checks
- `/pros-audit` — full-repo architecture & tech-debt audit
- `/pros-security diff` — security audit, threat modeling, or fix verification
- `/pros-release v2.0.0` — release readiness checklist (requires approval before push/publish)
- `/pros-graph how does auth reach db?` — query Graphify code relationships
- `/pros-tokens` — local token usage and cost report
- `/pros-context status` — context optimization guidance
- `/pros-egm review docs/designs/webhooks.md` — route large design docs to EGM
- `/pros-learn retro` — local observation & skill improvement proposal

### Spec Kit Commands (Requires `specify init`)
`/speckit-constitution`, `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-checklist`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-implement`, `/speckit-converge`.

---

## 5. Optional Runtime Dependencies

- **NVIDIA SkillSpector (`v2.13.7`)**: Static security scanner (`--no-llm --format json`). Install via `uv tool install --python 3.12 skillspector==2.13.7`. If absent, the built-in static gate runs; pass `--require-skillspector` to fail closed if missing.
- **Headroom (`headroom-ai==0.45.0`)**: Opt-in context compression (`pros install --with-headroom` installs into `~/.pros-toolkit/venv-headroom`). Disabled by default; never alters model endpoints or proxies traffic automatically. Use `HEADROOM_OFFLINE=1` in CI/sandboxes. See [docs/integration/context-optimization.md](docs/integration/context-optimization.md).
- **Elephant-Goldfish Model (EGM)**: Installed separately (`agy plugin install https://github.com/google/elephant-goldfish-model`) for `pros-egm`.
- **Maestro (`2.12.1`)**: Optional mobile UI test runner (`pros install --with-maestro`).

---

## 6. Maintenance Commands

Every command below is implemented in `pros_toolkit/cli.py`:

| Command | What it does |
|---|---|
| `pros doctor` | Checks agents, skills, upstream verification stamps, scan status, and tools |
| `pros list` | Lists installed skills, active agents, and upstream resources by profile |
| `pros validate` | Re-runs the static security gate on installed upstream resources (`--require-skillspector`, `--semantic`) |
| `pros check-updates` | Checks remote upstream commits via `git ls-remote` without modifying local files |
| `pros update` | Runs `git pull --ff-only` and reinstalls (`--profile ...`, `--item <id>`) |
| `pros rollback --list` | Lists saved upstream backup snapshots (retention controlled by `PROS_BACKUP_RETENTION`, default `3`) |
| `pros rollback --item <id> --dry-run` | Previews restoring the previous verified snapshot for one upstream item |
| `pros rollback --item <id>` | Atomically restores and validates the previous snapshot for one item |
| `pros rollback --all` | Restores all items with saved snapshots (asks confirmation unless `--yes`) |
| `pros tokens --agent claude --since 7d` | Local token usage & cost report (`--session` for latest session) |
| `pros uninstall --dry-run` / `pros uninstall` | Previews or reverses the global install, restoring exact previous config bytes |

---

## Documentation Index

- [Current toolkit analysis](docs/analysis/current-toolkit-analysis.md)
- [Upstream capability matrix](docs/analysis/upstream-capability-matrix.md)
- [Skill responsibilities](docs/architecture/skill-responsibilities.md)
- [Skill orchestration](docs/architecture/skill-orchestration.md)
- [Agent compatibility](docs/architecture/agent-compatibility.md)
- [Upstream management](docs/integration/upstream-management.md)
- [Security gate](docs/integration/security-gate.md)
- [Context optimization](docs/integration/context-optimization.md)
- [Continuous improvement](docs/integration/continuous-improvement.md)
- [Usage guide](docs/usage.md) | [Compatibility](docs/compatibility.md) | [Troubleshooting](docs/troubleshooting.md)

## License

MIT for this repository's own files. Upstream projects are downloaded during install, keep their own licenses, and are not redistributed here.
