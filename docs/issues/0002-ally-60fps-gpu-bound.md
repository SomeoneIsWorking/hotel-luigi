---
id: 0002
title: frame_rate=60 holds about 49 fps on the Ally
status: open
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
