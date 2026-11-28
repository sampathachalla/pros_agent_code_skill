# CLI Command Reference (`pros`)

All commands support `-h` / `--help`. Commands that modify configuration support `--dry-run` and `--yes`. Query/management commands support `--json`.

## Global Installation & Maintenance

- `pros install [--agents LIST] [--profile LIST] [--with-maestro] [--with-headroom] [--skip-tools] [--skip-upstream] [--require-skillspector] [--semantic] [--dry-run] [--yes]`
- `pros update [--profile LIST] [--item ID] [--require-skillspector] [--dry-run] [--yes]`
- `pros rollback (--list | --item ID | --all) [--require-skillspector] [--dry-run] [--yes]`
- `pros uninstall [--dry-run] [--yes]`
- `pros doctor`
- `pros validate [--require-skillspector] [--semantic]`
- `pros check-updates`
- `pros verify-pins`
- `pros tokens [--agent claude|codex|cursor|antigravity] [--since 7d] [--session]`

## Project Initialization

- `pros init [PATH] [--status] [--dry-run] [--yes] [--json]`
- `pros deinit [PATH] [--dry-run] [--yes] [--json]`

## Skill & Integration Management

- `pros list [--global] [--agent AGENT] [--json]`
- `pros status [--global] [--agent AGENT] [--json]`
- `pros enable (--all | SKILL...) [--global] [--agent AGENT] [--dry-run] [--yes] [--json]`
- `pros disable (--all | SKILL...) [--global] [--agent AGENT] [--dry-run] [--yes] [--json]`
- `pros reset [--dry-run] [--yes] [--json]`
- `pros integrations list [--json]`
- `pros integrations (enable | disable) (speckit|graphify|playwright|maestro|egm|headroom|task-observer) [--dry-run] [--yes] [--json]`
