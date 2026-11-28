---
name: pros-test-components
description: Manual command. Run only when the user explicitly types it. Runs React Native component tests with Testing Library.
argument-hint: "[test file or pattern]"
disable-model-invocation: true
---

# Run component tests

Tests: $ARGUMENTS

1. Detect the project's component test setup (`@testing-library/react-native` or `@testing-library/react` in `package.json`, plus existing test runner such as Jest or Vitest). If none is configured, say so and stop. Don't install anything.
2. Run only the relevant component tests through the project's script (e.g. `npx jest $ARGUMENTS` or `npx vitest run $ARGUMENTS`). Use the narrowest scope that covers the request.
3. When writing or reviewing component tests, verify component behavior, user interactions, loading/error states, state transitions, accessibility, and regressions (consult `~/.pros-toolkit/upstream/mattpocock-engineering/skills/engineering/tdd/SKILL.md` if helpful).
4. Report the exact command, exit code, and passed, failed and skipped counts. Show only the first useful lines of each failure.

Don't fix failures unless asked. If it didn't run, say "not run" and why.
