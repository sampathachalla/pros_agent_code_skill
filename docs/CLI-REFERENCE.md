# CLI Command Reference (`pros`)

All commands support `-h` / `--help`. Commands that modify configuration support `--dry-run` and `--yes`. Query/management commands support `--json`.

The `pros` CLI manages installation and configuration. It does not invoke chat skills; use `/pros-*` in Claude Code, Cursor, Antigravity, or Gemini CLI and `$pros-*` in Codex.

## Global Installation & Maintenance

- `pros install [--agents LIST] [--profile LIST] [--with-maestro] [--with-headroom] [--skip-tools] [--skip-upstream] [--require-skillspector] [--semantic] [--dry-run] [--yes]`
- `pros update [--profile LIST] [--item ID] [--require-skillspector] [--dry-run] [--yes]`
- `pros rollback (--list | --item ID | --all) [--require-skillspector] [--dry-run] [--yes]`
- `pros uninstall [--dry-run] [--yes]`
- `pros doctor`
- `pros validate [--require-skillspector] [--semantic]`
- `pros check-updates`
- `pros verify-pins`
- `pros tokens [--agent claude|codex|cursor|antigravity] [--since PERIOD] [--session]`

## Project Initialization

- `pros init [PATH] [--status] [--skip-speckit] [--remove] [--dry-run] [--yes] [--json]`
- `pros deinit [PATH] [--dry-run] [--yes] [--json]`

## Skill & Integration Management

- `pros list [--global] [--agent AGENT] [--json]`
- `pros status [--global] [--agent AGENT] [--json]`
- `pros enable (--all | SKILL...) [--global] [--agent AGENT] [--dry-run] [--yes] [--json]`
- `pros disable (--all | SKILL...) [--global] [--agent AGENT] [--dry-run] [--yes] [--json]`
- `pros reset [--dry-run] [--yes] [--json]`
- `pros integrations list [--json]`
- `pros integrations (enable | disable) (speckit|graphify|playwright|maestro|egm|headroom|task-observer) [--dry-run] [--yes] [--json]`

## Common examples

```bash
pros install --agents codex,cursor --yes
pros init . --skip-speckit --yes
pros list --global --agent codex
pros disable pros-3d-animation --global --agent cursor --yes
pros enable pros-3d-animation --global --agent cursor --yes
pros doctor
```

`pros doctor` is read-only and does not run project tests, browsers, or emulators.
