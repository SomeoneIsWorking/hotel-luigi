---
id: 0002
title: frame_rate=60 holds about 49 fps on the Ally
status: resolved
symptom: lobby at frame_rate=60 on the Ally runs 49 fps median, worst second 34 fps
state_items: [S007]
tags: [performance, ally]
created: 2026-12-08
updated: 2026-12-08
---

Observed (2026-12-08, Ally, quiet host, `tools.hotel perf --name ally-60fps frame_rate=60`): lobby frame time p50
20.47 ms, worst second 30.18 ms; GPU busy 79 % median, 99 % peak; game CPU ~3.8 cores. Expected: 16.7 ms.

From the player's save in Sewer C, walking (2026-12-08, `perf --scenario save --name ally-save-60 frame_rate=60`):
43 fps median, frame time p50 23.83 ms, 2 frames over 50 ms in 148 s; game CPU ~3 cores.

Not investigated. Next: the same run with `resolution_scale=0.75` and with `profile = low` to see whether it is GPU
fill (frame time follows resolution) or the CPU side of the renderer.

## Cause (2026-12-08)

The 43 fps walk was host contention, not the game. Re-measured with the same build and settings on a quiet Ally
(`perf --scenario save --name prof-docked60 --seconds 240 frame_rate=60`, docked 1920x1080, profilers on):
60 fps median, frame time per second p50 16.67 ms, p99 17.56 ms, worst second 22.14 ms (49 fps), 50 frames over 25 ms
in 150 s, none over 50 ms. GPU time is 13 ms per frame. The earlier run had host load1 6.4 median (10.6 max) against
3.5 now. (HL_HITCH's "not on a CPU" counts, 2567 against 74, are not evidence: that label was a stub on Linux,
see [0010](0010-main-thread-off-cpu-hitches.md); the load difference is the remaining evidence.)

The lobby at 60 (49 fps) is not re-measured; it ran in the same window and is suspect for the same reason. One run each,
so no run-to-run spread yet.
