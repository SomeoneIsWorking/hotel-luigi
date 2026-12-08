---
id: 0009
title: Native PC shaders for the heaviest game shaders
status: planned
created: 2026-12-08
---

The user (2026-12-08, Fedora, relayed by the fedora coordinator): "I think we can try converting shaders to PC for
example", then: "Or since not all Switch games are this demanding to emulate so yeah only the heaviest shaders or
whatever". They count a port as "no emulator" only when it has native game rendering and performance; today the
runtime translates the game's Maxwell shaders to GLSL while it runs (`runtime/mx_translate.c`).

## Design

1. The per-frame baseline first ([0008](0008-smoothness-while-playing.md)), so every gain is shown against it.
2. Find the shaders that cost the most GPU time (`HL_VK_PASSTIME`, per pass and pipeline), and those that line up
   with stutters in the baseline (translation or pipeline creation at a slow present).
3. Only those get hand-written native shaders that do the same work more cheaply, each proven against the translated
   one on the same frames (pictures and GPU time), reported with the per-frame numbers against the baseline.

Converting every shader ahead of time is dropped (the user's correction above).
