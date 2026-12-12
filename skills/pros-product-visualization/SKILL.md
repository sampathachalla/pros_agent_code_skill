---
name: pros-product-visualization
description: Manual command. Run only when the user explicitly types it. Builds interactive product rotations, exploded views, configurators, and model presentations.
argument-hint: "<product and visualization behavior>"
disable-model-invocation: true
---

# Build interactive product visualization

Request: $ARGUMENTS

1. Clarify the product story and choose the least complex representation that meets it: image sequence, layered 2D, video, or a real-time 3D model.
2. Inspect supplied assets, variants, annotations, and existing rendering dependencies. Ask before adding a new 3D or animation runtime.
3. Define rotation limits, exploded states, hotspots, configuration options, reset behavior, and loading/error states before implementation.
4. Preserve product accuracy: consistent proportions, materials, color variants, part relationships, and camera framing. Do not invent unsupported specifications.
5. Optimize delivery with compressed assets, progressive loading, responsive resolution, preloading only adjacent frames, and a useful poster image.
6. Support mouse, touch, and keyboard controls. Expose product names, options, annotations, price-impact information, and actions in semantic HTML.
7. Provide reduced-motion and non-WebGL fallbacks that retain core product understanding and purchasing actions.
8. Report the chosen rendering approach, asset contract, interactions, fallbacks, performance assumptions, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
