---
name: pros-setup
description: Manual command. Run only when the user explicitly types it. Inspects a repository stack and recommends agent-independent Pros skills and setup.
argument-hint: "[preview | apply]"
disable-model-invocation: true
---

# Repository and agent setup

Mode: $ARGUMENTS

Consult `~/.pros-toolkit/upstream/claude-setup/skills/claude-automation-recommender/SKILL.md` if installed, adapting recommendations into an agent-independent workflow (do not require Claude Code).

Reuse the CLI directly instead of duplicating onboarding logic:

1. **Inspect (read-only)**:
   - Run `pros init --status --json` and `pros integrations list --json` to detect the repo root, stack, monorepo layout, and already-initialized components.
   - Global `pros-*` skills are already installed per machine; never reinstall them per project.
2. **Preview missing items only**:
   - Report detected stack, already-initialized components (skip these), and only missing configurations that fit the repository.
   - Never initialize Graphify on small repos or Spec Kit unless spec-driven development is requested.
3. **Apply idempotently (with explicit approval)**:
   - Run `pros init --yes` for `.pros/project.json` and `.cursor/rules/pros-toolkit.mdc`.
   - Enable only needed integrations via `pros integrations enable <name> --yes`.
   - Enable/disable project skills via `pros enable <skill>` / `pros disable <skill>`.
