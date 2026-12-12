# Troubleshooting

Start with `pros doctor`. It doesn't run tests or open a browser.

| Problem | Fix |
|---|---|
| `pros`, `graphify` or `maestro` not found | Add `~/.local/bin` to `PATH`: `echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc`, then restart your agent. Test prompts rely on the plain command name, so this matters for enforcement too. |
| A command doesn't appear in an agent | Start a new session. In `agy`, run `/skills reload`. Then run `pros doctor`. |
| A V3 visual command is missing | Confirm you are on a V3 checkout, run `pros install --yes`, then verify it with `pros list --global` and `pros doctor`. |
| Codex does not recognize `/pros-*` | Codex uses `$pros-*`; for example, `$pros-motion-design define the transitions`. |
| A visual skill asks to add Three.js, Rive, or another package | This is intentionally approval-gated. Confirm the dependency only if the project does not already provide a suitable implementation path. |
| Motion is disabled or simplified | Check the OS/browser reduced-motion setting. V3 visual skills intentionally provide a stable reduced-motion presentation. |
| `kept your existing ...` | A skill with that name already exists. Rename or remove yours, then run `pros install`. |
| `Not a terminal, nothing changed` | Review with `--dry-run`, then rerun with `--yes`. |
| `Stopped before changing anything` | A config file is malformed or has broken markers. Fix it and rerun. |
| `hash mismatch` | Upstream content didn't match the lock file, so nothing was changed. Don't work around this: check the pin first. |
| `uv not found` | Install [uv](https://docs.astral.sh/uv/), then run `pros install`. |
| `... is yours, left in place` | You already had that tool at another version. The toolkit won't change it. |
| Graphify answers are large | Ask narrower questions, or use `--budget`. |
| `pros tokens` shows nothing | That agent has no local sessions yet, or try `--agent`. |
| Every `npm test` prompts | Expected: tests need approval. Remove that rule from your agent's config to change it. |
| Hallmark says `render tier not run` | Expected: browser checks are off unless you install `puppeteer-core`. |

## Installation verification

`pros doctor` should report 27 commands for each installed agent and 32 total skills: 27 `pros-*` commands, `mobile-design`, and four standalone upstream skills. A lower count usually means the installed toolkit was built from an older checkout or the agent session has not reloaded skill discovery.
