---
name: pros-motion-design
description: Manual command. Run only when the user explicitly types it. Defines and implements transitions, micro-interactions, and coherent animation choreography.
argument-hint: "<flow, component, or motion system to design>"
disable-model-invocation: true
---

# Design a coherent motion system

Request: $ARGUMENTS

1. Inspect the product flow, design tokens, and existing animation tools. Reuse the project's motion approach and avoid adding a library without approval.
2. Classify each motion by purpose: feedback, orientation, hierarchy, continuity, or delight. Remove motion with no clear purpose.
3. Define a small token set for durations, easing, distance, stagger, and spring behavior. Match perceived duration to element size and user intent.
4. Choreograph entry, state change, navigation, loading, success, and exit so attention moves in a clear order. User-triggered feedback should begin immediately.
5. Prefer transforms and opacity, avoid layout thrashing, cancel obsolete animations, and clean up timers/listeners on teardown.
6. Preserve input responsiveness and do not delay navigation or critical actions for decorative animation.
7. Honor `prefers-reduced-motion` with shorter fades or immediate state changes while preserving feedback and orientation.
8. Report the motion principles, token values, choreography, accessibility behavior, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
