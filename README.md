# Pros Agent Code Skill Toolkit (V3)

Install one toolkit and give **Claude Code**, **Codex**, **Cursor**, **Antigravity**, and **Gemini CLI** the same engineering workflows, project rules, and verified upstream resources. V3 includes 28 toolkit-owned skills—27 `pros-*` commands plus the auto-activating `mobile-design` guidance—and installs four standalone upstream skills for a total of 32.

The toolkit is designed around three constraints:

- Skills are portable `SKILL.md` packages shared across supported agents.
- Coding, security, and test-execution rules remain consistent between projects.
- Downloaded upstream resources are pinned and checked before installation.

## Table of Contents

1. [Quick Start](#1-quick-start)
2. [Custom Pros Skills (28)](#2-custom-pros-skills--28)
3. [Standalone Upstream Skills (4)](#3-standalone-upstream-skills--4)
4. [Project-Specific Spec Kit Commands (9)](#4-project-specific-spec-kit-commands--9)
5. [Toolkit CLI Commands (17)](#5-toolkit-cli-commands--17)
6. [Integration Reference (7)](#6-integration-reference)
7. [Common Management Examples](#7-common-management-examples)
8. [Invocation and Design Workflows](#8-invocation-and-design-workflows)
9. [Security, Compatibility & Documentation](#9-security-compatibility--documentation)

---

## 1. Quick Start

```bash
# Clone the V3 branch
git clone --branch feat/v3-toolkit https://github.com/sampathachalla/pros_agent_code_skill.git
cd pros_agent_code_skill

# Install once per machine (macOS / Linux)
./scripts/install.sh

# Once per project
cd my-project
pros init

# Verify the installation without running project tests
pros doctor
```

Browse the source directly at [GitHub — `feat/v3-toolkit`](https://github.com/sampathachalla/pros_agent_code_skill/tree/feat/v3-toolkit).

Windows (PowerShell, untested): `.\scripts\install.ps1`

`pros init` detects your repository stack, creates `.pros/project.json` and `.cursor/rules/pros-toolkit.mdc`, and **automatically initializes Spec Kit** for your installed coding agents—making both global skills and the 9 project-specific Spec Kit commands available immediately. Pass `pros init --skip-speckit` to opt out.

---

## 2. Custom Pros Skills — 28

Invoke commands in your coding agent's chat. Use `/pros-plan ...` in Claude Code, Cursor, Antigravity, and Gemini CLI, or `$pros-plan ...` in Codex. `mobile-design` activates automatically for React Native/Expo UI work; `pros-graph` may activate for large-repository exploration. The other 26 skills run only when explicitly invoked.

| Skill | Purpose |
|---|---|
| `pros-plan` | Plan a feature without changing code; clarifies requirements, domain types, and routes to Spec Kit when requested. |
| `pros-implement` | Implement a task with the smallest change, following Karpathy Guidelines and conditional React/Next.js checks. |
| `pros-review` | Review changed code (`git diff`) with Ponytail, patch-risk checks, and conditional frontend performance review. |
| `pros-audit` | Audit a whole repository with Ponytail for architecture, quality, and technical debt (delegates deep security to `pros-security`). |
| `pros-design` | Apply `hallmark` + `impeccable` critique on web UI or `mobile-design` on React Native/Expo. |
| `pros-graph` | Inspect codebase relationships with Graphify (auto-activates for large repo exploration). |
| `pros-test-web` | Run the project's Playwright tests and browser QA checks on explicit request. |
| `pros-test-mobile` | Run the project's Maestro mobile flows on explicit request. |
| `pros-test-components` | Run React / React Native Testing Library component tests (Jest or Vitest). |
| `pros-tokens` | Report local session token usage and estimated costs (`token-usage` + `ccusage`). |
| `pros-egm` | Route large architectural specs and fresh-subagent reviews to Google's Elephant-Goldfish Model (EGM) plugin. |
| `pros-security` | Perform read-only security audits, threat modeling, diff scans, and fix verification. |
| `pros-debug` | Run systematic root-cause debugging and minimal regression fixes without speculative changes. |
| `pros-release` | Run release readiness checks, changelog drafting, and rollback planning (requires explicit approval before push/publish). |
| `pros-learn` | Capture recurring engineering lessons and user corrections locally, and propose skill improvements via `skill-creator`. |
| `pros-setup` | Inspect a repository stack and recommend missing project configurations using `pros init` and `pros integrations`. |
| `pros-context` | Optimize large tool outputs/logs and guide opt-in Headroom compression. |
| `mobile-design` | Auto-activating design guidance for React Native and Expo screens. |
| `pros-scrollytelling` | Build scroll-driven stories, pinned sections, and progress-linked scenes. |
| `pros-cinematic-design` | Create cinematic layouts, atmospheric lighting, and product reveals. |
| `pros-2d-animation` | Build accessible SVG, Lottie, and Rive animations. |
| `pros-3d-animation` | Build performant Three.js, React Three Fiber, and WebGL experiences. |
| `pros-parallax` | Create restrained multilayer scrolling and depth effects. |
| `pros-product-visualization` | Build product rotations, exploded views, and interactive models. |
| `pros-isometric` | Create isometric illustrations, diagrams, and 2.5D environments. |
| `pros-claymorphism` | Design soft 3D surfaces, rounded forms, and tactile shadows. |
| `pros-kinetic-typography` | Create animated text sequences while preserving readability. |
| `pros-motion-design` | Define transitions, micro-interactions, and animation choreography. |

The ten V3 visual and motion commands share three guardrails: reuse the project's existing stack before adding dependencies, preserve semantic and accessible fallbacks, and do not launch browsers or run tests unless the user asks. See the [Visual & Motion Skill Guide](docs/VISUAL-MOTION-SKILLS.md) for selection guidance and examples.

---

## 3. Standalone Upstream Skills — 4

Installed globally into agent skill folders (`install: "skill"` in `toolkit.lock.json`):

| Skill | Purpose | Upstream Repository |
|---|---|---|
| `karpathy-guidelines` | Apply disciplined coding practices, simplicity, and focused changes. | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) |
| `hallmark` | Improve frontend web design quality and visual polish. | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) |
| `mcp-builder` | Build Model Context Protocol (MCP) servers and integrations. | [anthropics/skills](https://github.com/anthropics/skills) |
| `skill-creator` | Create, improve, and evaluate coding-agent skills. | [anthropics/skills](https://github.com/anthropics/skills) |

---

## 4. Project-Specific Spec Kit Commands — 9

Automatically initialized per repository by `pros init` (via `specify-cli`). Command invocation syntax varies by agent (e.g., `/speckit-plan` or `$speckit-plan` in Codex; `/speckit.plan` in Gemini CLI).

| Command | Purpose |
|---|---|
| `speckit-constitution` | Establish project principles and development rules. |
| `speckit-specify` | Define feature requirements and expected behavior. |
| `speckit-clarify` | Optional: resolve ambiguous or incomplete requirements. |
| `speckit-plan` | Create a technical implementation plan. |
| `speckit-checklist` | Optional: generate requirements-quality checklists. |
| `speckit-tasks` | Break implementation plans into actionable tasks. |
| `speckit-analyze` | Optional: check consistency across specifications, plans, and tasks. |
| `speckit-implement` | Execute implementation tasks. |
| `speckit-converge` | Reconcile specifications and implementation until converged. |

Recommended workflow: `speckit-constitution` (once) → `speckit-specify` → `speckit-plan` → `speckit-tasks` → `speckit-implement` → `speckit-converge` (`clarify`, `checklist`, and `analyze` are optional).

---

## 5. Toolkit CLI Commands — 17

Run these in your terminal (`pros <command> --help` for options):

| Command | Scope | Purpose |
|---|---|---|
| `pros install` | Global | Install or refresh the global toolkit across detected or selected agents. |
| `pros init` | Project | Initialize `.pros/project.json`, Cursor rules, and Spec Kit in the current repo. |
| `pros deinit` | Project | Remove toolkit-managed project config while preserving code, specs, and user rules. |
| `pros list` | Global / Project | List skills and their effective states (`--global`, `--agent`, `--json`). |
| `pros status` | Global / Project | Display skill counts, project init status, and overrides (`--global`, `--agent`, `--json`). |
| `pros enable` | Global / Project | Enable individual, multiple, or `--all` skills (`--global`, `--agent`). |
| `pros disable` | Global / Project | Disable individual, multiple, or `--all` skills (`--global`, `--agent`). |
| `pros reset` | Project | Clear project-level enable/disable overrides and restore inherited defaults. |
| `pros integrations` | Project | `list`, `enable`, or `disable` project integrations. |
| `pros doctor` | Global | Diagnose agents, skill links, upstream verification stamps, and tool versions. |
| `pros validate` | Global | Re-run the built-in static gate and NVIDIA SkillSpector on upstream resources. |
| `pros update` | Global | Pull the latest toolkit and reinstall (`--item <id>` for one upstream resource). |
| `pros check-updates` | Global | Check remote upstream commits without modifying local files. |
| `pros verify-pins` | Maintainer | Fetch every upstream pin and compare against `toolkit.lock.json`. |
| `pros rollback` | Global | Restore previous verified upstream snapshots (`--list`, `--item <id>`, `--all`). |
| `pros tokens` | Global | Report local session token usage and estimated costs (`--agent`, `--since`, `--session`). |
| `pros uninstall` | Global | Reverse the global install and restore exact previous config bytes. |

---

## 6. Integration Reference

| Integration | Mode | Purpose |
|---|---|---|
| **Spec Kit** | Auto-initialized by `pros init` | Specification-driven development (`/speckit-*`). |
| **Graphify** | Manual (`graphify update .`) | Codebase relationship and architecture analysis (`pros-graph`). |
| **Playwright** | Auto-detected from `package.json` | Browser and web application testing (`pros-test-web`). |
| **Maestro** | Optional (`--with-maestro`) | Mobile application testing (`pros-test-mobile`). |
| **EGM** | Optional external plugin | Large spec drafting and fresh-subagent design review (`pros-egm`). |
| **Headroom** | Optional (`--with-headroom`, disabled by default) | Context compression (`pros-context`); never proxies traffic automatically. |
| **Task Observer** | Manual, local-only | Workflow observation and skill improvement proposals (`pros-learn`). |

---

## 7. Common Management Examples

```bash
# List skills and project status
pros list
pros status

# Enable or disable all project skills
pros enable --all
pros disable --all

# Enable or disable all global skills
pros enable --all --global
pros disable --all --global

# Manage an individual skill
pros enable pros-design
pros disable pros-design

# Manage skills for a specific agent (claude | codex | cursor | antigravity | gemini)
pros disable pros-design --agent cursor

# Manage integrations
pros integrations list
pros integrations enable speckit
pros integrations disable speckit

# Initialize without Spec Kit
pros init --skip-speckit

# Validate and maintain
pros doctor
pros validate --require-skillspector
pros check-updates
pros update
```

> **Note:** Global `enable`/`disable` updates actual skill symlinks (Codex and Cursor share `~/.agents/skills`). Project-level `enable`/`disable` updates `.pros/project.json` and is **advisory** where an agent only discovers skills globally.

---

## 8. Invocation and Design Workflows

```text
# Claude Code, Cursor, Antigravity, Gemini CLI
/pros-scrollytelling build a pinned three-scene product story
/pros-motion-design define transitions for the checkout flow

# Codex
$pros-3d-animation build an accessible product viewer
$pros-kinetic-typography animate the launch headline
```

Use `pros-design` for general web/mobile design direction. Use a specialized visual command when the medium is already known—for example, `pros-parallax` for depth layers or `pros-product-visualization` for rotations and exploded views. A specialized command can be followed by `pros-implement`, then an explicitly requested `pros-test-*` command and `pros-review`.

---

## 9. Security, Compatibility & Documentation

- All 15 upstream resources are pinned by commit SHA and `tree_sha256` in [toolkit.lock.json](toolkit.lock.json) and validated by [security_gate.py](pros_toolkit/security_gate.py) + NVIDIA SkillSpector (`--no-llm`).
- [CLI Command Reference](docs/CLI-REFERENCE.md) | [Skill Management & Precedence](docs/SKILL-MANAGEMENT.md)
- [Visual & Motion Skill Guide](docs/VISUAL-MOTION-SKILLS.md) | [Skill Orchestration](docs/architecture/skill-orchestration.md)
- [Agent Compatibility Matrix](docs/architecture/agent-compatibility.md) | [Skill Responsibilities](docs/architecture/skill-responsibilities.md)
- [Security Gate](docs/integration/security-gate.md) | [Security Triage Report](docs/analysis/upstream-security-triage.md)
- [Upstream Capability Matrix](docs/analysis/upstream-capability-matrix.md) | [Upstream Management](docs/integration/upstream-management.md)
- [Context Optimization](docs/integration/context-optimization.md) | [Continuous Improvement](docs/integration/continuous-improvement.md)
- [Usage](docs/usage.md) | [Compatibility](docs/compatibility.md) | [Troubleshooting](docs/troubleshooting.md)

## License

MIT for this repository's own files. Upstream projects are downloaded during install, keep their own licenses, and are not redistributed here.
