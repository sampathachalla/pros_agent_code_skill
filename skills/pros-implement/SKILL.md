---
name: pros-implement
description: Manual command. Run only when the user explicitly types it. Implements a task with the smallest change.
argument-hint: "<task>"
disable-model-invocation: true
---

# Implement with minimal changes

Task: $ARGUMENTS

1. Read the code the change touches and trace the real flow. Respect any existing approved plan.
2. Use the first option that works: no code needed, existing project code, standard library, platform feature, installed dependency, then new code.
3. Change only what the task requires. Keep the project's style and avoid unrelated refactoring. Add no new dependency without asking.
4. Keep validation, error handling, security and accessibility.
5. When building incrementally or writing tests, consult `~/.pros-toolkit/upstream/mattpocock-engineering/skills/engineering/tdd/SKILL.md` or `improve-codebase-architecture/SKILL.md` if present.
6. **Conditional frontend guidance**: Only when `react` or `next` is in `package.json`, check for client/server waterfalls, unnecessary re-renders, bundle bloat (`use client` boundaries), and semantic accessibility. Never force Next.js/Vercel patterns on non-React projects.
7. Report the files changed and any follow-ups you noticed but left alone.

Don't run tests. Say "tests not run" and suggest the right pros-test command.
