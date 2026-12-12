---
name: pros-parallax
description: Manual command. Run only when the user explicitly types it. Creates multilayer scrolling, depth cues, and restrained parallax effects.
argument-hint: "<section or scene to add depth to>"
disable-model-invocation: true
---

# Build layered parallax

Request: $ARGUMENTS

1. Inspect the current layout and motion system. Identify foreground, subject, midground, and background layers with a clear depth purpose.
2. Use small differences in travel, scale, blur, and occlusion to imply depth. Keep primary copy and controls stable enough to read and operate.
3. Prefer CSS transforms, sticky positioning, and existing motion utilities. Do not attach unthrottled scroll handlers or animate layout properties.
4. Clamp movement to prevent exposed edges and excessive travel. Recompose or reduce layers on narrow screens instead of preserving desktop offsets.
5. Apply parallax only to decorative or reinforcing content. Never make essential information dependent on a moving layer.
6. Disable or greatly reduce the effect for `prefers-reduced-motion`; provide a visually complete static composition.
7. Pause calculations when the scene is offscreen and clean up observers/listeners on teardown.
8. Report the layer map, depth values, mobile behavior, reduced-motion fallback, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
