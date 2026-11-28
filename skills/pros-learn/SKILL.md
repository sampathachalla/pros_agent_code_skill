---
name: pros-learn
description: Manual command. Run only when the user explicitly types it. Captures recurring engineering lessons and proposes skill improvements locally.
argument-hint: "[retro | observe | propose <skill>]"
disable-model-invocation: true
---

# Continuous improvement and skill learning

Request: $ARGUMENTS

## Upstream References (Load Conditionally)

- `~/.pros-toolkit/upstream/task-observer/SKILL.md` (observation capture)
- `~/.pros-toolkit/upstream/gstack-ops/retro/SKILL.md` (engineering retrospective)
- `~/.pros-toolkit/skills/skill-creator/SKILL.md` (only after human approval to edit or create a skill)

## Safety & Privacy Constraints

- Store observations locally only (e.g. `~/.pros-toolkit/observations/`).
- Never capture full conversations, proprietary source code, credentials, or sensitive project data.
- Require explicit human approval before modifying any `SKILL.md` or rule file.
- Prevent recursive or uncontrolled self-modification.

## Workflow

1. Identify recurring mistakes, explicit user corrections, instruction ambiguity, or unnecessary token waste.
2. Draft a structured improvement proposal:
   - **Observed problem** & **Supporting evidence**
   - **Affected skill**
   - **Proposed instruction change**
   - **Expected benefit** & **Potential side effects**
   - **Validation strategy**
3. Wait for user approval before applying any change with `skill-creator`.
