# Usage Guide

The toolkit has two interfaces:

- `pros ...` is the terminal CLI for installation, project setup, skill management, validation, and maintenance.
- `/pros-*` or `$pros-*` invokes an installed skill inside a coding-agent conversation.

## Install V3 from GitHub

```bash
git clone --branch feat/v3-toolkit https://github.com/sampathachalla/pros_agent_code_skill.git
cd pros_agent_code_skill
./scripts/install.sh
pros doctor
```

Repository branch: [GitHub — `feat/v3-toolkit`](https://github.com/sampathachalla/pros_agent_code_skill/tree/feat/v3-toolkit).

## Example workflows

**Build a feature:** `/pros-plan add password reset`, approve the plan, then `/pros-implement`, `/pros-review`, and `/pros-test-web` when you're ready.

**Fix a bug:** describe the bug. `karpathy-guidelines` activates on its own, or use `/pros-implement`.

**Spec-driven work:** `/pros-plan write a spec for offline sync`. Spec Kit writes into the repo, so the agent asks before running `specify init`.

**Explore a large repo:** `/pros-graph how does auth reach the database?` The first run asks before building `graphify-out/`. Add that folder to `.gitignore`.

**Design:** `/pros-design` picks Hallmark for web and `mobile-design` for React Native.

**Specialized visual design:** invoke `/pros-scrollytelling`, `/pros-cinematic-design`, `/pros-2d-animation`, `/pros-3d-animation`, `/pros-parallax`, `/pros-product-visualization`, `/pros-isometric`, `/pros-claymorphism`, `/pros-kinetic-typography`, or `/pros-motion-design` with a concrete page, scene, component, or interaction request.

See [Visual and Motion Skill Guide](VISUAL-MOTION-SKILLS.md) for command selection, combinations, and accessibility/performance requirements.

## Command syntax by agent

| Agent | Example |
|---|---|
| Claude Code | `/pros-plan add password reset` |
| Codex | `$pros-plan add password reset` |
| Cursor | `/pros-plan add password reset` |
| Antigravity | `/pros-plan add password reset` |
| Gemini CLI | `/pros-plan add password reset` |

Start a new agent session after installation if newly installed commands are not visible.

## Configure one agent

```sh
pros install --agents codex,cursor
```

Agents are normally detected from their binary, config folder or app.

## Add or remove skills

**Your own skill:** add `skills/<name>/SKILL.md`, then run `pros install`. The folder name must match the `name` field. Add `disable-model-invocation: true` to make it manual.

**A pinned upstream skill:** add an entry to `toolkit.lock.json` with an empty `tree_sha256`, run `python3 pros.py verify-pins`, copy the printed hash in, then run `pros install`. Read the skill first.

**Remove a skill:** delete its folder or lock entry, then run `pros install`.

## Update

```sh
pros update
```

This pulls the repo and reinstalls. Upstream versions change only when a commit changes `toolkit.lock.json`.

## Run tests manually

Tests never run by themselves. Use the commands below, which call the project's own Playwright, Maestro or Jest setup. Playwright and React Native Testing Library are dev dependencies in each project, so the toolkit doesn't install them.

| Command | Needs |
|---|---|
| `/pros-test-web` | `@playwright/test` and `playwright.config.*` |
| `/pros-test-mobile` | Maestro, flows in `.maestro/`, a running device |
| `/pros-test-components` | `@testing-library/react-native` |

Expect an approval prompt in Claude Code and Codex. That prompt is the enforcement working.

## Monitor token usage

```sh
pros tokens                       # Claude Code, last 7 days
pros tokens --agent codex --since 30d
pros tokens --session             # latest session only
```

The report shows input, output and cache tokens, estimated cost, session totals, activity and skill attribution, and expensive workflows. Token counts come from local logs. Costs are API-price estimates, not your subscription bill.

Run it in a terminal to avoid spending tokens. `/pros-tokens` adds the report to the conversation.

## Uninstall

```sh
pros uninstall --dry-run
pros uninstall
```

Then delete your clone. `uv` and `npm` caches stay behind and can be cleared with their own tools. Repositories initialized with `pros init` retain project configuration until you run `pros deinit` (or the compatible alias `pros init --remove`).
