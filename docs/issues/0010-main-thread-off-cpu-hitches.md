---
id: 0010
title: Slow presents with the main guest thread runnable but off the CPU
status: investigating
symptom: while playing docked at 60 on the Ally, most presents over 25 ms and most over 50 ms are the main guest thread not running
state_items: [S007, S011]
tags: [performance, ally, stutter]
created: 2026-12-08
updated: 2026-12-08
---

Observed (2026-12-08, Ally, `perf --scenario save --name play60-a|play60-b --seconds 270 frame_rate=60`, see
`docs/performance.md`, Playing from the save): HL_HITCH attributes 486 of 568 slow presents (run a) and 82 of 106
(run b) mostly to "main: lifted code (not on a CPU: preempted or page fault)" with 0 page faults. Expected: a runnable
main thread on an 8-core host with the game using ~2.5 cores is not descheduled for tens of ms.

Run a had host load1 5.0 against 3.8 in run b and 14x the slow presents, so host load is a suspect, but the game's
own threads (workers, the render thread, audio, shader workers) competing with the main thread are not ruled out.
Not investigated. Next: one run with per-thread scheduling data for the main thread (run-queue wait from
/proc/<tid>/schedstat at each slow present, and which threads ran on its core).

## The attribution was not real on Linux (2026-12-08)

On Linux upstream's `QueryThreadCycleTime`, `GetSystemTimes`, `GetProcessTimes` and `GetProcessMemoryInfo` were
stubs returning 0 (`runtime/plat.h`), so `hitch.c` labelled every sample "not on a CPU" or "(blocked)" and printed
"system CPU 0%" and "0 page faults" whatever happened. The counts above say only that the main thread was in lifted
code. Fixed in the fork (`1221dbc`: per-thread CPU time from `/proc/self/task/<tid>/schedstat`, system times from
`/proc/stat`, process times and faults from `getrusage`); the first run with it (`pc-play60-c`, this PC) shows real
values, but this PC was 97-100 % busy with other work then, so its slow frames were real preemption and the run is
not a baseline.

On this PC with the old build (`pc-play60-a`, `pc-play60-b`) the slow presents fell at the same play times in both
runs (about 97 s, 201-207 s, 225-227 s), in the main thread's job-system functions (`f_71007aa270`, `f_71007aa1b0`,
`f_71007a91e0`): a property of the game's work at those moments, not of host load. Next: a run on a quiet PC with
the fixed attribution.
