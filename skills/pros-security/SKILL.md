---
name: pros-security
description: Manual command. Run only when the user explicitly types it. Application and infrastructure security auditing, threat modeling, and fix verification.
argument-hint: "[quick | diff | full | verify <path-or-finding>]"
disable-model-invocation: true
---

# Security analysis and verification

Target: $ARGUMENTS

Default mode is **read-only analysis**. Do not modify code, run destructive tests, or probe external systems without explicit user authorization.

## Upstream Engines (Load Conditionally)

- **Primary**: Read `~/.pros-toolkit/upstream/cloudflare-security-audit/skills/security-audit/SKILL.md` when installed for threat modeling, auth/authz, API, injection, secrets, dependency, and infrastructure checks.
- **Secondary (adapter)**: When assessing diffs, patch risk, or verifying a fix, consult `~/.pros-toolkit/upstream/codex-security/plugins/codex-security/skills/assess-patch-risk/SKILL.md`, `security-diff-scan/SKILL.md`, or `verify-fix/SKILL.md` if installed.
- Deduplicate overlapping findings by file, location, and vulnerability class.

## Modes

1. **Quick / Changed-code review** (`quick` or `diff`): Inspect `git diff` and connected trust boundaries.
2. **Full repository audit** (`full`): Map entry points (use `pros-graph` if `graphify-out/graph.json` exists), threat model, and audit auth, APIs, input validation, secrets, dependencies, and config.
3. **Targeted investigation / Fix verification** (`verify`): Verify exploitability or confirm a security patch resolves the root cause and includes regression tests.

## Output Format

For each finding, report:
- **Finding ID** (e.g. `SEC-01`)
- **Severity** (`Critical` | `High` | `Medium` | `Low`) and **Confidence**
- **Location** (`file:line`)
- **Evidence** and **Potential Impact**
- **Recommended Remediation** and **Required Regression Tests**
- **Verification Status** (`unverified` | `verified` | `fixed`)
