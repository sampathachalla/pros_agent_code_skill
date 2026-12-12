# Skill Responsibilities Map

The map assigns one primary owner to each workflow. Specialized visual commands can support `pros-design`, but they should not duplicate general implementation, test execution, review, or security work.

| Skill | Primary Responsibility | Supporting Upstream Resources | Mode |
|---|---|---|---|
| `pros-setup` | Detect repo stack, existing configs, and recommend setup | `claude-setup` | Manual |
| `pros-plan` | Feature planning, requirements clarification, domain modeling, Spec Kit routing | `specify-cli`, `mattpocock-engineering` | Manual |
| `pros-design` | Web & mobile UI design + design critique/refinement | `hallmark`, `mobile-design`, `impeccable-critique` | Manual |
| `pros-scrollytelling` | Scroll-driven narrative structure and pinned scenes | Native CSS/IntersectionObserver, project motion stack | Manual |
| `pros-cinematic-design` | Cinematic composition, lighting, pacing, and reveals | Project design and media stack | Manual |
| `pros-2d-animation` | SVG, Lottie, and Rive animation | Project animation stack | Manual |
| `pros-3d-animation` | Three.js, React Three Fiber, and WebGL scenes | Project 3D stack | Manual |
| `pros-parallax` | Multilayer scroll depth effects | Native CSS, project motion stack | Manual |
| `pros-product-visualization` | Product rotation, exploded views, and interactive models | Project media or 3D stack | Manual |
| `pros-isometric` | Isometric illustration, diagrams, and 2.5D environments | SVG/canvas/project 3D stack | Manual |
| `pros-claymorphism` | Soft 3D UI surfaces and tactile component styling | Project design tokens | Manual |
| `pros-kinetic-typography` | Animated text and expressive typography | Project type and motion stack | Manual |
| `pros-motion-design` | Motion systems, transitions, and micro-interactions | Project motion stack | Manual |
| `pros-implement` | Minimal incremental implementation + conditional React/Next.js checks | `karpathy-guidelines`, `mattpocock-engineering` | Manual |
| `pros-debug` | Systematic root-cause debugging & minimal regression fixes | `mattpocock-engineering` (`diagnosing-bugs`), `gstack-ops` (`careful`) | Manual |
| `pros-test-web` | Playwright web testing & browser QA checks | `gstack-ops` (`qa-only`) | Manual |
| `pros-test-mobile` | Maestro mobile flow execution | `Maestro` | Manual |
| `pros-test-components` | Component tests (React Native / React) | `mattpocock-engineering` (`tdd`) | Manual |
| `pros-review` | Diff-based code review, patch risk & conditional frontend perf review | `ponytail-review`, `codex-security` | Manual |
| `pros-audit` | Full-repo quality, architecture & tech-debt audit | `ponytail-audit` | Manual |
| `pros-security` | Threat modeling, security audits, vulnerability verification | `cloudflare-security-audit`, `codex-security` | Manual |
| `pros-release` | Release readiness, changelog, deployment & rollback planning | `gstack-ops` (`ship`) | Manual |
| `pros-graph` | Codebase relationship mapping | `graphifyy` | Auto + Manual |
| `pros-tokens` | Local session token usage & cost reporting | `token-usage`, `ccusage` | Manual |
| `pros-context` | Context engineering & optional Headroom compression | `headroom-skill` | Manual |
| `pros-egm` | Large architectural spec drafting & multi-agent design review | `elephant-goldfish-model` | Manual |
| `pros-learn` | Local observation capture & skill improvement proposals | `task-observer`, `gstack-ops` (`retro`), `skill-creator` | Manual |
| `mobile-design` | React Native / Expo UI design guidance | — | Auto |
