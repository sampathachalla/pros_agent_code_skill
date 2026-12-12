---
name: pros-2d-animation
description: Manual command. Run only when the user explicitly types it. Designs and implements SVG, Lottie, and Rive animations with accessible fallbacks.
argument-hint: "<animation or interaction to create>"
disable-model-invocation: true
---

# Build 2D animation

Request: $ARGUMENTS

1. Inspect the stack and existing animation assets. Choose the lightest suitable medium: CSS/SVG for simple shapes, Lottie for exported timeline animation, or Rive for interactive state-driven animation.
2. Define states, triggers, duration, easing, loop behavior, and completion behavior before coding. Motion should explain state or reinforce hierarchy.
3. Optimize SVG paths and groups; animate transforms and opacity where possible. Avoid expensive filters, path morphs, and layout-triggering properties without a measured need.
4. For Lottie or Rive, load the runtime only where used, lazy-load offscreen assets, and preserve the source asset workflow. Do not add a dependency without asking.
5. Pause decorative loops when offscreen or when the page is hidden. Avoid autoplay audio and unbounded animation work.
6. Honor `prefers-reduced-motion` with a representative still or immediate end state. Keep controls keyboard accessible and announce meaningful state changes.
7. Clean up observers, animation frames, and runtime instances when components unmount.
8. Report the chosen format, state model, trigger behavior, fallback, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
