# Upstream Security Triage Report (`SkillSpector v2.13.7`)

Generated: 2026-11-28  
Scanner: `NVIDIA SkillSpector v2.13.7` (`--no-llm --format json`)

## 1. Executive Summary

All 15 upstream resources in `toolkit.lock.json` were scanned with `SkillSpector v2.13.7` (`--no-llm`):
- **7 Clean Resources (0 Critical/High)**: `karpathy-guidelines`, `ponytail-review`, `ponytail-audit`, `token-usage`, `task-observer`, `mattpocock-engineering`, `headroom-skill`.
- **8 Flagged Resources (54 High findings total, 0 Critical)**: `hallmark` (14), `mcp-builder` (11), `skill-creator` (4), `cloudflare-security-audit` (6), `codex-security` (1), `claude-setup` (9), `gstack-ops` (8), `impeccable-critique` (1).

### Classification Summary across 54 High Findings
- **Class A (Confirmed False Positive)**: **52 findings** (documentation/checklists warning against attacks, bundled reference links, JS lint code, safety tables).
- **Class B (Legitimate but Security-Sensitive)**: **2 findings** (`skill-creator` `E2` in `scripts/improve_description.py:33` and `scripts/run_eval.py:83` — copies `os.environ` excluding `CLAUDECODE` for optional eval subprocesses; requires explicit user invocation).
- **Class C (Genuine Vulnerability)**: **0 findings**.
- **Class D (Unresolved)**: **0 findings**.

Machine-readable findings: [upstream-security-findings.json](file:///Users/sampath/Desktop/MindPros/agent_code_skill/docs/analysis/upstream-security-findings.json)  
Proposed exceptions (pending approval): [proposed-security-exceptions.json](file:///Users/sampath/Desktop/MindPros/agent_code_skill/docs/analysis/proposed-security-exceptions.json)

---

## 2. Resource-by-Resource Triage (All 54 Findings)

### `hallmark` (`Nutlope/hallmark` @ `407fa689f4a276f2fd389208d271d0fef08f5058`) — 14 High
- `AE1` x7 (`SKILL.md`: 52, 56, 58, 70, 135, 154): **Class A**. Markdown references to bundled `references/flow.md`, `imagery.md`, and project `DESIGN.md`.
- `SSRF1` x1 (`references/brand-truth.md:7`): **Class A**. Explicitly instructs agent to *refuse* `file:`, `data:`, and metadata URLs.
- `AS1` x1 (`references/flow.md:119`): **Class A**. Explicitly forbids editing `~/.codex/config.toml`.
- `PE3` x2 (`scripts/photos.json:1`): **Class A**. Wikimedia Commons photo catalog JSON matching credential regex substrings.
- `P6` x3 (`scripts/sloplint.mjs`: 175, 754, 4307): **Class A**. JavaScript CSS/DOM lint rules (`return rules;`, `TOKEN_SEL.test`).

### `mcp-builder` (`anthropics/skills` @ `2c5958ecac7cee2b583967a2c4981d0f4a75c579`) — 11 High
- `AE1` x10 (`SKILL.md`: 71, 72, 76, 93, 94, 151, 228, 235, 244): **Class A**. Links to bundled `./reference/node_mcp_server_v2.md`, `./reference/python_mcp_server.md`, and SDK v1 README.
- `PE3` x1 (`reference/mcp_best_practices.md:158`): **Class A**. Security guidance: `"Validate access tokens before processing requests"`.

### `skill-creator` (`anthropics/skills` @ `2c5958ecac7cee2b583967a2c4981d0f4a75c579`) — 4 High
- `AE1` x1 (`SKILL.md:364`): **Class A**. Reads bundled `assets/eval_review.html`.
- `E2` x2 (`scripts/improve_description.py:33`, `scripts/run_eval.py:83`): **Class B (Legitimate / Sensitive)**. `env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}` passes environment to `claude -p` during optional skill evals. Mitigation: `pros-learn` uses `SKILL.md` authoring guidance only; eval scripts run only when explicitly invoked by the user.
- `AS1` x1 (`scripts/run_eval.py:23`): **Class A**. `find_project_root()` locates `.claude/` in parent directories.

### `cloudflare-security-audit` (`cloudflare/security-audit-skill` @ `c1c8a8c1471069fb0e188eeaff69b8e8db6564a8`) — 6 High
- `MP3` x1 (`skills/security-audit/AI-AND-LLM.md:29`): **Class A**. Audit checklist describing memory-poisoning attacks.
- `PE3` x5 (`ATTACK-CLASSES.md:118`, `DESKTOP-MOBILE-AND-LOCAL-IPC.md:15`, `validate-coverage-ledger.test.cjs:495`, `validate-findings.test.cjs:320,606`): **Class A**. Security audit questions and test fixtures checking `/etc/passwd` path handling.

### `codex-security` (`openai/codex-security` @ `4370dd37a527d2a14845a4bb4aed180d6a3497c6`) — 1 High
- `P6` x1 (`plugins/codex-security/skills/security-diff-scan/SKILL.md:27`): **Class A**. Output coverage-limitation instruction.

### `claude-setup` (`anthropics/claude-plugins-official` @ `0fbfda5a91f4adc311daca25acc99132f40f0b6e`) — 9 High
- `P6` x1 (`skills/claude-automation-recommender/SKILL.md:13`): **Class A**. `"## Output Guidelines"` heading.
- `EA5` x2 (`skills/claude-automation-recommender/SKILL.md:273, 276`): **Class A**. CLI documentation examples (`claude -p ...`).
- `PE3` x6 (`references/hooks-patterns.md:85, 133, 209`): **Class A**. Documentation table showing how hooks *block* `.env` and `credentials.json` edits.

### `gstack-ops` (`garrytan/gstack` @ `bde36bd266f3c6d6c8c7e556e2599965bd39a911`) — 8 High
- `TM1` x5 (`careful/SKILL.md:47, 48, 51`): **Class A**. Safety table listing destructive commands (`rm -rf`, `git reset --hard`) to warn against.
- `EA5` x3 (`qa-only/SKILL.md:34`, `retro/SKILL.md:54`, `ship/SKILL.md:38`): **Class A / Non-executable**. References `~/.claude/skills/gstack/bin/gstack-skill-start` which is not installed or invoked by Pros wrappers.

### `impeccable-critique` (`pbakaus/impeccable` @ `2fc5e1459efbbf06d92c7306517c286bf12490cf`) — 1 High
- `AR2` x1 (`plugin/skills/impeccable/reference/critique.md:262`): **Class A**. Rule for skipping redundant redesign passes when `< 3 Priority Issues` exist.

---

## 3. Impact on Pros Skills & Missing-Dependency Handling

- All Pros skills (`pros-security`, `pros-review`, `pros-audit`, `pros-design`, `pros-implement`, `pros-plan`, `pros-debug`, `pros-release`, `pros-learn`, `pros-setup`, `pros-context`, `pros-test-web`, `pros-test-components`) check for `~/.pros-toolkit/upstream/...` conditionally and degrade gracefully when an upstream resource is absent or blocked by the security gate.
- Applying [proposed-security-exceptions.json](file:///Users/sampath/Desktop/MindPros/agent_code_skill/docs/analysis/proposed-security-exceptions.json) (after explicit user approval) binds each exception to `(id, repo, commit, path, file_sha256, rule_id, finding_id, reason, approved_by, reviewed_at, expires_at)`. Any upstream commit bump, file modification, or new finding automatically invalidates the exception.
