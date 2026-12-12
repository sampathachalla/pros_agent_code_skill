---
name: pros-scrollytelling
description: Manual command. Run only when the user explicitly types it. Designs and implements scroll-driven stories, pinned sections, and progress-linked scenes.
argument-hint: "<story, page, or section to build>"
disable-model-invocation: true
---

# Build scroll-driven storytelling

Request: $ARGUMENTS

1. Inspect the existing stack, layout system, and motion utilities. Reuse them before adding code or dependencies.
2. Turn the narrative into a small sequence of scenes with a clear beginning, progression, and conclusion. Keep the document readable when JavaScript is unavailable.
3. Use native sticky positioning and `IntersectionObserver` for ordinary pinned scenes. Use scroll-linked animation APIs or an existing project library only when they materially improve the result.
4. Map scroll progress to a few meaningful visual properties. Avoid binding every element to raw scroll events or triggering layout work on every frame.
5. Keep copy, controls, and reading order in semantic DOM. Do not hide essential information inside canvas or animation-only layers.
6. Respect `prefers-reduced-motion` with a stable, fully understandable presentation. Ensure keyboard and touch users can reach all content.
7. Test the design mentally across short and tall viewports, browser zoom, dynamic mobile bars, and content growth. Avoid fragile fixed heights.
8. Report the scene structure, files changed, performance tradeoffs, and the reduced-motion behavior.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
