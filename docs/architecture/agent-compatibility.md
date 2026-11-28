# Cross-Agent Compatibility Matrix

| Capability | Claude Code | Codex | Cursor | Antigravity | Gemini CLI |
|---|---|---|---|---|---|
| Portable `SKILL.md` skills | Fully supported | Fully supported | Fully supported | Fully supported | Fully supported |
| Global rules (`CLAUDE.md` / `AGENTS.md` / `GEMINI.md` / `pros-toolkit.md`) | Fully supported | Fully supported | Adapter (`pros init` per repo) | Fully supported | Fully supported |
| Test-blocking permission rules | Enforced (`settings.json` `permissions.ask`) | Enforced (`execpolicy` `prefix_rule`) | Instructions only | Enforced in `agy` CLI; instructions only in IDE/App | Instructions only |
| Manual-only invocation (`disable-model-invocation: true`) | Enforced | Enforced (`agents/openai.yaml`) | Enforced (with known `.agents/skills` caveat) | Instructions only | Instructions only |
| Codex Security plugin adapter | Resource fallback | Native + Resource | Resource fallback | Resource fallback | Resource fallback |
| Headroom (`pros-context`) | Optional (`headroom wrap claude` / Python) | Optional (`headroom wrap codex`) | Optional (`headroom wrap cursor`) | Optional (in-process Python only) | Optional (in-process Python only) |
