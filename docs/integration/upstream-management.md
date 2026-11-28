# Upstream Management & Profiles

## Lockfile Schema (`toolkit.lock.json` v2)

Each upstream entry records:
- `id`, `install` (`skill` | `resource`), `type` (`skill` | `reference` | `script`)
- `profile` (`core` | `frontend` | `security` | `context` | `learn`)
- `license`, `dependents`, `agents`
- `repo`, `commit` (immutable SHA), `paths`, `strip`, `tree_sha256`
- `security`: `{"scan": "static", "allow_executables": [...]}`

## CLI Commands

- `pros install --profile core,security`: Install selected profiles.
- `pros list`: List installed skills, active agents, and upstream resources.
- `pros check-updates`: Query remote HEADs via `git ls-remote` without modifying state.
- `pros update --item <id>`: Re-stage, verify hash, security-scan, and atomically update one item.
- `pros validate`: Re-run the security gate on installed upstream resources.
- `pros uninstall`: Reverse managed links, rules, and `~/.pros-toolkit`.
