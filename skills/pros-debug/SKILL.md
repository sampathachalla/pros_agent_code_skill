---
name: pros-debug
description: Manual command. Run only when the user explicitly types it. Systematic debugging and root cause analysis without speculative fixes.
argument-hint: "<issue, error, or failing behavior>"
disable-model-invocation: true
---

# Systematic debugging

Issue: $ARGUMENTS

## Upstream References (Load Conditionally)

- Consult `~/.pros-toolkit/upstream/mattpocock-engineering/skills/engineering/diagnosing-bugs/SKILL.md` and `~/.pros-toolkit/upstream/gstack-ops/careful/SKILL.md` if installed.

## Workflow

1. **Understand the problem**: State expected vs. actual behavior clearly.
2. **Reproduce**: Confirm a minimal reproduction (or state why reproduction is blocked).
3. **Collect evidence**: Gather relevant logs, stack traces, and recent `git log -n 10` / `git diff` changes.
4. **Hypothesize**: Form testable hypotheses ranked by likelihood; avoid guessing.
5. **Isolate root cause**: Trace data/control flow to the exact failing invariant.
6. **Propose minimal fix**: Present the root cause, minimal fix, and regression test plan before editing (unless authorized to fix immediately).
7. **Implement & verify**: Apply only the authorized minimal fix, add a regression test, and verify the original issue is resolved (run targeted tests only when authorized).

## Failure Handling

If the issue cannot be reproduced or logs are missing, report exact gaps and limitations instead of claiming it is fixed.
