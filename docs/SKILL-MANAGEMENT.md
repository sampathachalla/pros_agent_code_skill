# Skill Management, Precedence & Integrations

## Configuration Files

- **Global preferences**: `~/.pros-toolkit/config.json` (`disabled_skills`, `agent_disabled`, `integrations`)
- **Project configuration**: `.pros/project.json` (`schema_version`, `stack`, `disabled_skills`, `enabled_skills`, `agent_disabled`, `integrations`) — contains no machine-specific paths or credentials.

## Effective State Precedence (Highest to Lowest)

1. **Mandatory security restrictions** (`security-blocked`)
2. **Global disable restrictions** (`~/.pros-toolkit/config.json` `disabled_skills`)
3. **Agent-specific global restrictions** (`agent_disabled[agent]`)
4. **Project-specific preferences** (`.pros/project.json` `disabled_skills` / `enabled_skills`)
5. **Agent-specific project preferences** (`.pros/project.json` `agent_disabled[agent]`)
6. **Default enabled state** (`enabled` / `inherited` if installed, else `unavailable`)

A project cannot override a `security-blocked` or globally `disabled` skill. Run `pros reset` to clear project overrides and restore inherited defaults.

## Discovery & Enforcement

- **Global `pros enable` / `pros disable --global`**: Modifies actual skill symlinks in the target agent's global skill folder (`~/.claude/skills`, `~/.agents/skills`, `~/.gemini/config/skills`, `~/.gemini/skills`) without deleting `~/.pros-toolkit/skills` or upstream caches. Note: Codex and Cursor share `~/.agents/skills`.
- **Project `pros enable` / `pros disable`**: Updates `.pros/project.json` only (advisory for agents that discover skills globally) and never modifies global symlinks or other repositories.

After installing or changing global skill links, start a new agent session. Antigravity CLI users can also run `/skills reload`.

## Manual and automatic skills

- The 26 manual `pros-*` skills contain `disable-model-invocation: true` and are intended to run only when named by the user.
- `pros-graph` supports explicit invocation and may activate automatically for large-repository relationship exploration.
- `mobile-design` activates automatically for React Native or Expo UI work.
- Codex receives `agents/openai.yaml` for manual skills. Claude Code honors the skill frontmatter. Cursor, Antigravity, and Gemini behavior depends on each agent's current skill-discovery implementation; the manual-only description remains an additional guardrail.

The ten V3 visual/motion skills are ordinary local toolkit skills. They require no new upstream lock entries and are managed with the same `pros enable`, `pros disable`, and `pros list` commands as other skills.

## Integrations

`pros integrations list|enable|disable` manages `speckit`, `graphify`, `playwright`, `maestro`, `egm`, `headroom`, and `task-observer`. Disabling `speckit`, `graphify`, or `egm` preserves existing `.specify/` specs, `graphify-out/` graphs, and EGM memory.
