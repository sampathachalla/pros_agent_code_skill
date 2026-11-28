# Context Optimization (`pros-context` & Headroom)

## Separation of Concerns

- `pros-tokens`: Reads local session logs (`token-usage` + `ccusage`) to report usage and estimated cost.
- `pros-context`: Optimizes large tool outputs, logs, and repeated file reads before model calls.
- `pros-egm`: Handles large architectural spec drafting and multi-agent design review.

## Optional Headroom Runtime

- `headroom-ai` (`https://github.com/headroomlabs-ai/headroom`) is strictly **opt-in** (`context` profile).
- Use `HEADROOM_OFFLINE=1` in CI/sandboxes to prevent update checks or beacon traffic.
- `pros-context` never modifies model endpoints, provider credentials, or routes traffic through `headroom proxy` / `headroom wrap` automatically.
- If `headroom-ai` is not installed, all Pros skills continue operating normally.
