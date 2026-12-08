---
id: 0007
title: Make the game cheaper in docked mode on the Ally
status: in-progress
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

## Progress

1. Profiled 2026-12-08 (`prof-docked60`, Ally, quiet, docked 60 from the save; `docs/performance.md`). The frame is
   held at 60; the 43 fps baseline above was host contention ([0002](../issues/0002-ally-60fps-gpu-bound.md)).
   - GPU: 13.0 ms per frame of 16.7. The 1920x1080 scene passes are 59 % of it (4.6, 1.5 and 1.4 ms).
   - Main guest thread: 98.7 % busy. 20 % of its samples are innermost in `f_71007a9b90`, whose tail
     (guest 0x71007a9d4c-0x71007a9d54) spins on a load-acquire of a job counter until the workers finish: needless
     work that burns a core of the APU's shared power budget.
   - Workers 1 and 2: 36-40 % busy each; render thread 26 %, 3 ms per frame preparing draws.
2. Next: the job-wait spin, as a general lifter rule (a loop that only re-reads one location waits instead of
   spinning), counted in instructions:u and CPU against a repeat run.

The user (2026-12-08, Fedora), on the per-present baseline: "If it runs fine, no stutters and such then you can leave
it". The frame rate holds docked at 60; what keeps it from "fine" is the stutter of
[0010](../issues/0010-main-thread-off-cpu-hitches.md) (2-3 presents over 2x per minute, a few over 50 ms). So 0010
comes first; the spin-wait and GPU work here, and [0009](0009-native-heavy-shaders.md), wait on its result and are
dropped if play shows no stutters once it is fixed.
