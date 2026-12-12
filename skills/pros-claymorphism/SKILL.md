---
name: pros-claymorphism
description: Manual command. Run only when the user explicitly types it. Designs soft 3D clay-style interfaces with rounded forms, depth, and tactile shadows.
argument-hint: "<component, illustration, or page to style>"
disable-model-invocation: true
---

# Design with claymorphism

Request: $ARGUMENTS

1. Inspect the brand palette, component system, and UI purpose. Use clay styling selectively for emphasis rather than flattening the entire hierarchy.
2. Define a consistent material recipe: surface colors, corner radii, light direction, highlight, ambient shadow, contact shadow, and elevation levels.
3. Use layered CSS gradients and shadows for interface surfaces; reserve raster or 3D assets for genuinely sculptural forms.
4. Preserve clear states for default, hover, focus, pressed, selected, and disabled. Interaction affordances must not depend on shadow alone.
5. Maintain text contrast, visible focus rings, comfortable target sizes, and semantic controls. Avoid low-contrast pastel-on-pastel content.
6. Reduce shadow complexity and decorative objects on small or constrained screens. Avoid filters that cause excessive repainting.
7. Keep animation tactile and brief, using transforms and shadow changes sparingly. Respect reduced motion.
8. Report the material tokens, component states, accessibility choices, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
