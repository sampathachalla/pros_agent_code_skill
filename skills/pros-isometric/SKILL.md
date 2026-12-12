---
name: pros-isometric
description: Manual command. Run only when the user explicitly types it. Creates isometric illustrations, diagrams, maps, and interactive 2.5D environments.
argument-hint: "<isometric scene or system to create>"
disable-model-invocation: true
---

# Create an isometric experience

Request: $ARGUMENTS

1. Inspect the brand, content, and existing illustration language. Decide whether CSS/SVG, canvas, or 3D rendering best fits the scene complexity.
2. Establish one projection, grid, scale, light direction, shadow angle, and elevation system. Apply them consistently to every object.
3. Build reusable primitives for floors, walls, platforms, connectors, and markers only when the scene contains repeated geometry.
4. Use depth ordering and occlusion deliberately. Keep labels readable, avoid collisions, and provide focus/selected states that do not rely only on color.
5. For interactive maps or diagrams, expose the same structure and actions through semantic HTML and keyboard navigation.
6. Simplify density and labels on small screens; do not merely scale the full desktop world down.
7. Keep animation restrained and transform-based. Honor reduced motion with stable transitions or immediate state changes.
8. Report the projection rules, primitive system, responsive strategy, accessibility behavior, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
