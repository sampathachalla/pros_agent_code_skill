---
name: pros-kinetic-typography
description: Manual command. Run only when the user explicitly types it. Creates animated headlines, text sequences, and expressive typography while preserving readability.
argument-hint: "<message or text sequence to animate>"
disable-model-invocation: true
---

# Build kinetic typography

Request: $ARGUMENTS

1. Inspect the type system, font licensing, content hierarchy, and existing motion utilities. Preserve the exact message in accessible DOM text.
2. Define the reading sequence, emphasis, cadence, and trigger. Use line, word, or character segmentation only as finely as the concept requires.
3. Animate transforms, opacity, variable-font axes, masks, or color with deliberate timing. Avoid effects that make words unreadable while they are needed.
4. Keep the accessible name intact when splitting visual text. Hide duplicate animation fragments from assistive technology and retain semantic headings.
5. Prevent layout shift by reserving space and loading fonts responsibly. Reflow the composition for narrow screens and translated or longer copy.
6. Avoid endless text motion, rapid flashing, and autoplay sequences that block access to content.
7. Honor `prefers-reduced-motion` with the final, fully readable typographic state.
8. Report the typographic concept, segmentation, timing, responsive behavior, fallback, and files changed.

Do not launch a browser or run tests unless the user explicitly asks. Say "tests not run" when code changes are made.
