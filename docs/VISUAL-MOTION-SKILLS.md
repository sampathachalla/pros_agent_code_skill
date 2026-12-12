# Visual and Motion Skill Guide

V3 adds ten manual commands for focused visual, motion, and interactive work. They complement `pros-design`: use `pros-design` when the design direction is still broad, and use one of these commands when the intended medium or effect is already clear.

## Choose the right command

| Command | Choose it when | Typical output |
|---|---|---|
| `pros-scrollytelling` | The narrative advances as the page scrolls | Scene plan, pinned sections, progress-linked transitions, static fallback |
| `pros-cinematic-design` | A page needs dramatic composition, lighting, pacing, or a reveal | Visual thesis, reveal sequence, responsive art direction |
| `pros-2d-animation` | The work uses SVG, Lottie, or Rive | Animation states, triggers, optimized asset/runtime integration |
| `pros-3d-animation` | The experience needs Three.js, React Three Fiber, or WebGL | Scene graph, camera, lighting, interactions, GPU cleanup and fallback |
| `pros-parallax` | Layered movement should create restrained depth | Layer map, travel values, mobile composition, reduced-motion state |
| `pros-product-visualization` | Users need to rotate, inspect, explode, or configure a product | Rendering approach, asset contract, controls, annotations, poster fallback |
| `pros-isometric` | The design is an isometric diagram, map, or 2.5D environment | Projection rules, depth ordering, primitives, responsive labels |
| `pros-claymorphism` | Components or illustrations need soft, tactile 3D styling | Material tokens, elevation states, accessible component treatment |
| `pros-kinetic-typography` | Text itself carries the motion and emphasis | Reading sequence, segmentation, timing, semantic text fallback |
| `pros-motion-design` | A flow needs consistent transitions and micro-interactions | Motion principles, duration/easing tokens, choreography and reduced-motion rules |

## Invocation

Claude Code, Cursor, Antigravity, and Gemini CLI use slash commands:

```text
/pros-cinematic-design create a dark launch page for a premium camera
/pros-2d-animation animate the onboarding progress indicator with Rive
/pros-isometric build an interactive infrastructure diagram
```

Codex uses dollar-prefixed skill names:

```text
$pros-product-visualization create a 360-degree shoe viewer from an image sequence
$pros-motion-design define the motion system for this dashboard
```

## Recommended workflow

1. Start with `pros-design` only when the visual direction is undecided.
2. Invoke one primary specialized command with a concrete subject, user goal, and constraints.
3. Use a second specialized command only when it owns a distinct concern. For example, `pros-product-visualization` may define the viewer while `pros-motion-design` defines surrounding UI transitions.
4. Implement with the smallest compatible approach. Existing CSS, SVG, media, and installed libraries take priority over new dependencies.
5. Run `pros-test-web`, `pros-test-mobile`, or `pros-test-components` only when explicitly requested.
6. Finish with `pros-review`; use `pros-security` as well if the implementation introduces uploads, remote assets, user-generated content, or other trust boundaries.

## Shared quality requirements

Every visual and motion skill requires:

- a semantic, understandable experience without animation or WebGL;
- `prefers-reduced-motion` handling;
- keyboard and touch access where the interaction is meaningful;
- responsive behavior designed for narrow viewports rather than merely scaled down;
- bounded animation work, offscreen pausing where appropriate, and teardown of observers, frames, and GPU resources;
- no new dependency without user approval;
- no browser launch, screenshot, emulator, or test run unless explicitly requested.

## Combining commands

Use the smallest combination that clearly separates responsibilities:

| Goal | Suggested commands |
|---|---|
| Scroll-based launch story with a dramatic hero | `pros-scrollytelling` + `pros-cinematic-design` |
| Interactive 3D product reveal | `pros-product-visualization` + `pros-3d-animation` |
| Animated editorial feature | `pros-scrollytelling` + `pros-kinetic-typography` |
| Isometric system map with subtle depth | `pros-isometric` + `pros-parallax` |
| Tactile UI with consistent feedback | `pros-claymorphism` + `pros-motion-design` |

Do not combine commands merely to make a result more elaborate. One command is preferable when it covers the requested outcome.
