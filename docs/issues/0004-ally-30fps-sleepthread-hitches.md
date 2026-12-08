---
id: 0004
title: 50-72 ms hitches every ~16 s at 30 fps on the Ally, main thread in SleepThread
status: open
symptom: from the player's save in Sewer C at frame_rate=30, 9 frames over 50 ms in 148 s of walking
state_items: [S006]
tags: [performance, ally, stutter]
created: 2026-12-08
updated: 2026-12-08
---

Observed (2026-12-08, Ally, no other GPU program, `perf --scenario save --name ally-save-30`): 9 of 4478 frames took
50-72 ms. `HL_HITCH` puts each on the game's main thread blocked in `nn::os::SleepThread` called from guest
0x71007a4360 (13-42 ms of the frame), with 0 page faults and the system idle. Expected: no frame over 50 ms
(Switch 30 fps).

Open: whether the console shows the same wait (the game's own pacing) or the runtime's sleep/clock model makes it
longer. That code is upstream's (Zexyen/Hotel-Luigi); a finding goes to them as an issue, not a patch here.
