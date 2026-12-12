# Skill Orchestration & Lifecycle

## Intended Development Lifecycle

```text
pros-setup -> pros-plan -> [pros-design | specialized visual skill]
           -> pros-implement -> pros-test-* -> pros-review
           -> [pros-security | pros-audit] -> pros-release
```

Supporting capabilities (invoked only when needed):
- `pros-scrollytelling`, `pros-cinematic-design`, `pros-2d-animation`, `pros-3d-animation`, `pros-parallax`, `pros-product-visualization`, `pros-isometric`, `pros-claymorphism`, `pros-kinetic-typography`, and `pros-motion-design`: Specialized visual and motion design commands used alongside `pros-design` or directly for a focused request.
- `pros-debug`: Bug investigation and root-cause analysis.
- `pros-graph`: Codebase relationship queries.
- `pros-context`: Optional context optimization (`Headroom`).
- `pros-egm`: Large-scale architectural spec & design review.
- `pros-tokens`: Local token usage and cost reporting.
- `pros-learn`: Authorized retrospective and skill improvement proposals.

## Non-Mandatory Pipeline Principle

Small tasks invoke only the relevant skill:
- Small CSS/UI tweak -> `pros-implement` (no `pros-plan` or `pros-security`).
- Bug report -> `pros-debug` before `pros-implement`.
- Security-sensitive change -> `pros-review` delegates deep checks to `pros-security`.
- Circular delegation is prohibited: `pros-audit` delegates security to `pros-security`, never the reverse.
- A specialized visual skill defines its own medium-specific implementation constraints; `pros-implement` should not replace them with a new library or architecture without approval.
- Multiple visual skills should be combined only when their responsibilities are distinct, such as product model interaction (`pros-product-visualization`) and surrounding UI choreography (`pros-motion-design`).
