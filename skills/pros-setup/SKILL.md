---
name: pros-setup
description: Manual command. Run only when the user explicitly types it. Inspects a repository stack and recommends agent-independent Pros skills and setup.
argument-hint: "[preview | apply]"
disable-model-invocation: true
---

# Repository and agent setup

Mode: $ARGUMENTS

Consult `~/.pros-toolkit/upstream/claude-setup/skills/claude-automation-recommender/SKILL.md` if installed, adapting recommendations into an agent-independent workflow (do not require Claude Code).

Global `pros-*` skills are already available across projects; never reinstall global skills per repository.

## Workflow

1. **Inspect (read-only)**:
   - Languages, frameworks, and package managers (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.).
   - Existing test tools (Playwright, Jest, Vitest, Pytest, Maestro).
   - Existing initialization state:
     - `.cursor/rules/pros-toolkit.mdc` (Cursor rules)
     - `.specify/` (Spec Kit)
     - `graphify-out/graph.json` and `.gitignore` entry `graphify-out/` (Graphify)
     - `.claude/`, `.codex/`, `.gemini/` project configs
2. **Preview (recommend only missing & needed items)**:
   - Detected project stack and already-initialized components (skip these).
   - Only missing configurations that fit the repo size/stack (do not initialize Graphify on small repos or Spec Kit unless spec-driven development is desired).
   - Recommended Pros skills and optional profiles (`frontend`, `security`, `context`, `learn`).
   - Unsupported capabilities on the active agent.
   - Exact files that would be created or modified.
3. **Apply idempotently (only with explicit approval)**:
   - Use `pros init` for Cursor rules (no-op if already up to date).
   - Check `git check-ignore graphify-out` before appending `graphify-out/` to `.gitignore` so lines are never duplicated.
   - Never overwrite existing project configurations silently.
