---
name: pros-egm
description: Manual command. Run only when the user explicitly types it. Routes design and spec work to Google's Elephant-Goldfish Model (EGM) plugin.
argument-hint: "<idea, or path to a design doc>"
disable-model-invocation: true
---

# Design and review with EGM

Request: $ARGUMENTS

EGM is a separate plugin: https://github.com/google/elephant-goldfish-model. The elephant (you, with project context) drafts a spec. Goldfish reviewers check it in fresh subagents that don't see this conversation. Use it for large or risky designs, not small fixes.

1. Check that the EGM plugin is installed for this agent. In Claude Code, run `claude plugin list`. In Codex, run `codex plugin list`. In Antigravity, run `agy plugin list`.
2. If it's missing, show the install commands and stop. Don't install it without approval.
   - Claude Code: `claude plugin marketplace add google/elephant-goldfish-model`, then `claude plugin install egm@egm`.
   - Codex: `codex plugin marketplace add google/elephant-goldfish-model`, then `codex plugin add egm@egm`.
   - Antigravity: `agy plugin install https://github.com/google/elephant-goldfish-model`.
   - Cursor: EGM support is experimental. Point the user to the repo's `docs/cursor.md`.
   Tell the user to start a new session after installing.
3. If it's installed, pick the EGM command that fits the request:
   - A new idea that needs options explored: `egm-brainstorm`.
   - An idea ready for a spec: `egm-draft`.
   - An existing design doc, README or PR plan: `egm-review <path>`.
   - Docs that may no longer match the code: `egm-drift-report <folder>`.
4. Tell the user the exact command to type, with their request filled in. In Claude Code and Antigravity, use the `/egm:` prefix, for example `/egm:egm-review docs/designs/webhooks.md`. In Codex, pick the skill from the skill picker. EGM's commands must be started directly so its isolated reviewers load, so don't try to run them yourself.

Make no code changes. If the agent can't create fresh subagents, EGM's review won't run. Say so, and suggest `/pros-plan` instead.
