# Pros Agent Code Skill Toolkit (V2)

### What is Pros Toolkit?

One global setup for coding agents. Install once per machine and **Claude Code**, **Codex**, **Cursor**, **Antigravity**, and **Gemini CLI** share 18 `pros-*` workflows, 4 standalone upstream skills, coding/security/testing rules, and a SkillSpector security gate across every repository.

### Quick Start

**Step 1: Install once per machine**

```sh
git clone https://github.com/sampathachalla/pros_agent_code_skill.git
cd pros_agent_code_skill
./scripts/install.sh
```

Windows (PowerShell, untested): `.\scripts\install.ps1`

**Step 2: Initialize once per project** (sets up `.pros/project.json`, Cursor rules, and Spec Kit for all installed agents; pass `--skip-speckit` to opt out)

```sh
cd my-project
pros init
```

**Step 3: Open your coding agent** and invoke `/pros-<skill>` (or `$pros-<skill>` in Codex).

### Skill Cheat Sheet

**18 Custom Pros Skills** (`skills/`):

| Skill | Purpose | Skill | Purpose |
|---|---|---|---|
| `pros-setup` | Inspect stack & recommend setup | `pros-audit` | Whole-repo quality audit |
| `pros-plan` | Feature planning & Spec Kit routing | `pros-security` | Threat model & security audit |
| `pros-design` | Web (`hallmark`) & mobile (`mobile-design`) UI | `pros-release` | Release readiness & rollback |
| `pros-implement` | Minimal incremental implementation | `pros-graph` | Graphify code relationship queries |
| `pros-debug` | Systematic root-cause debugging | `pros-tokens` | Local token usage & cost report |
| `pros-test-web` | Playwright tests & browser QA | `pros-context` | Context engineering & opt-in Headroom |
| `pros-test-mobile` | Maestro mobile flows | `pros-egm` | Elephant-Goldfish Model spec review |
| `pros-test-components` | React / RN component tests | `pros-learn` | Local observations & skill proposals |
| `pros-review` | Diff review & patch-risk check | `mobile-design` | Auto React Native / Expo UI guide |

**4 Standalone Upstream Skills** (installed globally): `karpathy-guidelines`, `hallmark`, `mcp-builder`, `skill-creator`.

**9 Project-Specific Spec Kit Commands** (after `specify init`): `/speckit-constitution`, `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-checklist`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-implement`, `/speckit-converge`.

### Manage Skills

```sh
# Enable or disable all skills (project-level by default; add --global for machine-wide)
pros enable --all --global
pros disable --all --global
pros enable pros-plan pros-implement
pros disable pros-design

# Agent-specific management (claude | codex | cursor | antigravity | gemini)
pros enable --all --global --agent codex
pros disable --all --global --agent claude
pros disable pros-design --agent cursor
pros status --agent gemini --json

# Project overrides, reset, integrations, and deinit
pros reset
pros integrations list
pros integrations enable graphify
pros deinit
```

### Maintenance

```sh
pros doctor                              # verify agents, skills, and tools
pros list --global                       # list global skill states
pros status --json                       # machine-readable project status
pros validate --require-skillspector     # re-run SkillSpector + static gate
pros check-updates                       # check remote upstream commits
pros update                              # pull and reinstall
pros rollback --list                     # list saved backup snapshots
pros rollback --item <id>                # restore previous verified upstream
pros tokens --agent claude --since 7d    # local token usage report
pros uninstall                           # reverse global install
```

### Documentation

- [CLI Command Reference](docs/CLI-REFERENCE.md)
- [Skill Management, Precedence & Integrations](docs/SKILL-MANAGEMENT.md)
- [Agent Compatibility Matrix](docs/architecture/agent-compatibility.md)
- [Skill Responsibilities](docs/architecture/skill-responsibilities.md) & [Orchestration](docs/architecture/skill-orchestration.md)
- [Security Gate](docs/integration/security-gate.md) & [Security Triage Report](docs/analysis/upstream-security-triage.md)
- [Upstream Capability Matrix](docs/analysis/upstream-capability-matrix.md) & [Upstream Management](docs/integration/upstream-management.md)
- [Optional Runtimes: Context Optimization](docs/integration/context-optimization.md) & [Continuous Improvement](docs/integration/continuous-improvement.md)
- [Usage](docs/usage.md) | [Compatibility](docs/compatibility.md) | [Troubleshooting](docs/troubleshooting.md)
