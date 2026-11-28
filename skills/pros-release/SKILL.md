---
name: pros-release
description: Manual command. Run only when the user explicitly types it. Release preparation, readiness checks, changelog, and rollback planning.
argument-hint: "[version or target]"
disable-model-invocation: true
---

# Release readiness and delivery

Target: $ARGUMENTS

Consult `~/.pros-toolkit/upstream/gstack-ops/ship/SKILL.md` if installed, while keeping Pros safety gates primary.

## Safety Gate (Strict)

Never automatically:
- Push commits or tags
- Merge pull requests
- Create public releases or publish packages
- Deploy to production or run destructive migrations

Require explicit user authorization before any consequential operation.

## Checklist

1. **Git & Workspace**: Check `git status`, current branch, and commits since last tag.
2. **Tests & Build**: Verify build status and summarize test results (delegate execution to `pros-test-*` only if the user asks to run tests; otherwise report "not run").
3. **Security & Dependencies**: Check for uncommitted secrets, lockfile integrity, and delegate security checks to `pros-security` if security-sensitive files changed.
4. **Versioning & Changelog**: Recommend semantic version bump and draft release notes from actual commits.
5. **Deployment & Rollback Plan**: List prerequisites, migration checks, rollback steps, and post-deploy verification checks.
