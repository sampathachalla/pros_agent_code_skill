# Security Gate (`pros_toolkit/security_gate.py`)

## Pre-Install Verification Pipeline

1. **Staging**: `upstream.sync_item()` fetches pinned paths into a temporary staging directory with `git -c core.hooksPath=/dev/null`.
2. **Integrity**: Computes `tree_hash()` (SHA-256 over sorted relative paths and contents) and rejects symlinks or hash mismatches.
3. **Static Security Scan**:
   - Built-in deterministic scanner checks for symlinks (`SY01`), path traversal (`PT01`/`PT02`), hidden instruction overrides (`HI01`), zero-width/bidi obfuscation (`OB01`), credential harvesting/exfiltration (`EX01`), unapproved executables (`EX02`), unapproved hooks/MCP configs (`HK01`), and dependency source redirection (`SC10`).
   - When `NVIDIA/SkillSpector` (`skillspector`) is on `PATH` (or `--require-skillspector` is passed), runs `skillspector scan <dir> --no-llm --format json --output <report>`.
4. **Fail-Closed Policy**:
   - Rejects `Critical` and `High` findings by default.
   - Rejects incomplete scans, missing required scanners, and malformed JSON reports.
   - Semantic LLM scanning (`--semantic`) is disabled by default and requires explicit authorization.
5. **Revision-Bound Exceptions**: Stored in `~/.pros-toolkit/security-exceptions.json` with `(id, commit, rule_id, reason, approved_by)`. Updating `commit` invalidates the exception.
6. **Atomic Promotion**: Only passing staged directories are promoted to `~/.pros-toolkit/upstream/<id>`, preserving existing versions on failure.
