---
name: pros-3d-animation
description: Manual command. Run only when the user explicitly types it. Builds Three.js, React Three Fiber, and WebGL scenes and interactions for the web.
argument-hint: "<3D scene, object, or interaction to build>"
disable-model-invocation: true
---

# Build performant web 3D

Request: $ARGUMENTS

1. Inspect the framework, existing renderer, asset pipeline, and device targets. Reuse Three.js or React Three Fiber only if already present; ask before adding either.
2. Define the scene graph, camera, lighting, materials, animation states, and interaction model before implementation. Keep the scene as small as the experience permits.
3. Use compressed, web-ready assets and sensible texture sizes. Prefer instancing, shared geometries/materials, baked lighting, and level-of-detail strategies where appropriate.
4. Render on demand for mostly static scenes. Cap device pixel ratio, pause offscreen work, dispose GPU resources, and avoid per-frame allocations.
5. Use physically coherent lighting and restrained post-processing. Protect the subject silhouette and avoid effects that obscure product detail.
6. Make interactions work with pointer, touch, and keyboard where meaningful. Keep essential copy and actions in accessible HTML rather than the WebGL canvas.
7. Provide a reduced-motion path and a static image or simplified fallback for unsupported or low-power devices.
8. Report the scene structure, asset requirements, performance choices, fallbacks, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
