---
name: pros-review
description: Manual command. Run only when the user explicitly types it. Reviews changed code with Ponytail.
argument-hint: "[base branch, commit or path]"
disable-model-invocation: true
---

# Review changes

Target: $ARGUMENTS

1. Read `~/.pros-toolkit/upstream/ponytail-review/SKILL.md` and follow its review method.
2. Work out the scope, in this order: the target above, staged and unstaged changes, or the last commit. Start from `git diff`, then read only the connected code you need. Don't load the whole repo.
3. If `react` or `next` is in `package.json` and frontend files changed, check for waterfall fetches, unnecessary re-renders, bundle bloat, and accessibility regressions.
4. Perform a focused security & regression-risk check on the diff (consult `~/.pros-toolkit/upstream/codex-security/plugins/codex-security/skills/assess-patch-risk/SKILL.md` or `security-diff-scan/SKILL.md` if installed). Keep security findings clearly separated from general quality findings, and delegate deep vulnerability investigation to `pros-security`.
5. Report potential bugs, security concerns, regression risks, and unnecessary changes, ranked by severity, with file and line.

Report only. Don't change code or run tests unless the user asks.
