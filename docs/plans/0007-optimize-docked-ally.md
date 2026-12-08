---
id: 0007
title: Make the game cheaper in docked mode on the Ally
status: planned
created: 2026-12-08
---

The user (2026-12-08, Fedora): "No I mean, can you optimize the game? I'd rather use docked mode".

Docked (`console_mode = docked`, scenes at 1920x1080) at `frame_rate = 60` from the player's save holds 43 fps on
the Ally (`docs/performance.md`), with the game using ~3 cores and the GPU busy. Changes go into the fork
(`upstream/`, see [0006](0006-native-fsr-frame-generation.md)).

## Design

1. Count where a docked frame's cost goes on the Ally, once, with every counter the question needs: per-thread
   instructions and time of the main guest thread and the render thread (upstream `HL_LPROF`, `HL_HITCH`), and the
   GPU's passes per frame (`HL_VK_GPUTIME`, `HL_VK_PASSTIME`, the `nvn_vk_perf:` split), from the save.
2. Take the largest owner first; remove needless work there (not settings, not lower quality), each change counted
   against the run-to-run spread.
