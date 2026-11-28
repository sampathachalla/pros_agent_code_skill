---
name: pros-design
description: Manual command. Run only when the user explicitly types it. Applies the right UI design guidance for web or mobile.
argument-hint: "<what to design>"
disable-model-invocation: true
---

# Design UI

Request: $ARGUMENTS

Check the project type:

- **React Native or Expo** (`react-native` or `expo` in `package.json`): use the `mobile-design` skill.
- **Web**: use the `hallmark` skill as the primary design foundation. It starts on an existing design only if the user names Hallmark or asks for a redesign.
- **Both**: ask which one this request is for.

## Design Critique & Refinement (Impeccable)

After drafting or when reviewing an existing UI, load `~/.pros-toolkit/upstream/impeccable-critique/plugin/skills/impeccable/reference/critique.md` (and `audit.md`, `harden.md`, `layout.md` as needed) to check typography, spacing, visual consistency, responsive layout, accessibility, and generic AI patterns. Respect the project's existing design system and never load contradictory generation rules alongside Hallmark.

Use Hallmark's static lint only. Don't run `sloplint --render`, take screenshots or open a browser unless the user asks.
