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

## Integrations

`pros integrations list|enable|disable` manages `speckit`, `graphify`, `playwright`, `maestro`, `egm`, `headroom`, and `task-observer`. Disabling `speckit`, `graphify`, or `egm` preserves existing `.specify/` specs, `graphify-out/` graphs, and EGM memory.
