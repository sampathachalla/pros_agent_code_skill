---
name: pros-context
description: Manual command. Run only when the user explicitly types it. Context engineering and optional Headroom compression for large tool outputs.
argument-hint: "[status | compress-guide | stats]"
disable-model-invocation: true
---

# Context engineering and token optimization

Request: $ARGUMENTS

## Responsibility Separation

- `pros-tokens`: Measures historical token usage and estimated cost (`pros tokens`).
- `pros-context`: Optimizes context passed to the model (large logs, tool outputs, repeated file reads).
- `pros-egm`: Manages architectural spec drafting and multi-agent design review.

## Optional Headroom Integration

Consult `~/.pros-toolkit/upstream/headroom-skill/skills/headroom/SKILL.md` if installed.

- **Opt-in only**: If `headroom-ai` is not installed or incompatible with the current agent, continue normal operation without it.
- **Offline safety**: Recommend `HEADROOM_OFFLINE=1` in CI/sandboxes.
- **No silent proxying**: Never automatically alter model endpoints, provider auth, or route traffic through `headroom proxy` / `headroom wrap` without explicit user configuration and authorization.
- **Preservation guarantee**: Never compress or discard security findings, test failures, stack traces, code patches, or exact identifiers in a way that changes their meaning.
