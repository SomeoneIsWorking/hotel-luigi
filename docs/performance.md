# Performance on the Ally

Build: upstream v0.2.27 (`707f9dd`), built on the Ally in `my-distrobox` (clang 23.1.6). ROG Ally Z1 Extreme
(Radeon 780M, RADV, Mesa 26.2.8), Bazzite Desktop mode. Measured 2026-12-08 14:00-14:09 in a quiet window (the other
agents' Ally work paused; load1 2.6 at 30 fps, 4.8 at 60 fps).

## How

`uv run --frozen python -m tools.hotel perf --name <run> [frame_rate=60]` (see `setup.md`, Measurement): upstream's
scripted run from the title screen through the file select and the opening cutscene into the hotel lobby, 300 s,
hidden window, default `graphics.ini` (1280x720 window, `resolution_scale = 1.0`, Vulkan). The pipeline cache was
warm (first-run preparation done in an earlier run). The fixed stretch is the lobby, seconds 215-294 (79 s, Luigi
standing in the lobby as the script holds no movement), checked on the run's screenshots. Pacing comes from the game's
own `frame-time:` line each second; CPU is the game process's CPU time per second; GPU is the amdgpu
`gpu_busy_percent` sampled each second; instructions are `perf stat -e instructions:u` over the whole run.

## Results

| `frame_rate` | Lobby fps (median / min second) | Frame time p50 / p99 / worst second | Game CPU, % of one core (median / max) | GPU busy % (median / max) | instructions:u per presented frame (whole run) |
|---|---|---|---|---|---|
| 30 (default) | 30 / 28 | 33.40 / 36.19 / 36.19 ms | 187 / 339 | 47 / 58 | 149.6 M |
| 60 | 49 / 34 | 20.47 / 30.18 / 30.18 ms | 381 / 390 | 79 / 99 | 136.3 M |

- At 30 fps the Ally holds the target with headroom: GPU about half busy, under two cores of CPU.
- At 60 fps it does not hold the target: 49 fps median with seconds down to 34, GPU near saturation (79 % median,
  peaks 99 %) and CPU at ~3.8 cores. `resolution_scale` below 1.0 or `profile = low` are the settings to try there.
- Whole-run worst seconds (boot, loading screens) were 112.8 ms (30) and 168.5 ms (60).

Limits: one run per setting (no run-to-run spread yet); the lobby stretch has no walking, ghosts or room changes; the
hidden window is paced by the game's own 60 Hz clock, not a compositor vsync, so it is the game's frame delivery, not a
camera on the panel. The runtime's vblank-based display histogram (`HL_PACESTAT`) does not print without a vblank
source, so there is no per-frame on-screen histogram.

## From the player's save, walking (stutter test)

The user's save (GAME 1, 10 h 59 min, Sewer C) imported with `import-save`, loaded on a copy, then Luigi walks a
square on the left stick for 148 s (`perf --scenario save`); every frame over 1.5x the target frame time is logged
with its cause (`HL_HITCH`). Measured 14:39-14:50 with no other GPU program alive (see the OOM note below); the walk
stays mostly inside Sewer C (walls stop the square), so it is one room.

| `frame_rate` | fps per second (median / min) | Frame time per second p50 / p99 / worst | Frames over 1.5x target | Frames over 50 ms (worst) | Game CPU % of one core (median) | Game memory: RSS / GPU (max) |
|---|---|---|---|---|---|---|
| 30 | 30 / 28 | 33.40 / 35.72 / 36.20 ms | 9 of 4478 (over 50 ms) | 9 (71.6 ms) | 220 | 3.4 GB / 1.8 GB |
| 60 | 43 / 34 | 23.83 / 29.34 / 29.60 ms | 2520 of 7038 (over 25 ms) | 2 (82.8 ms) | 306 | 3.5 GB / 1.8 GB |

- 30 fps is steady; its 9 hitches (one every ~16 s, 50-72 ms) are all the game's main thread inside its own
  `nn::os::SleepThread` (guest call site 0x71007a4360), not the host (0 page faults, not preempted)
  ([0004](issues/0004-ally-30fps-sleepthread-hitches.md)).
- 60 fps does not hold 60 in this room: frames alternate between one and two refreshes (43 fps median), but there
  are almost no real stutters (2 frames over 50 ms in 148 s). See [0002](issues/0002-ally-60fps-gpu-bound.md).
- GPU busy % reads 89 at 30 fps and 68 at 60 fps here: the GPU clocks down when it has slack, so busy % is not
  comparable between the two and is not a load measure.

### Re-measured on a quiet Ally (docked 60, profilers on)

Same build and settings, 16:38 (`perf --scenario save --name prof-docked60 --seconds 240 frame_rate=60
HL_LPROF=120,60,lprof.txt HL_VK_GPUTIME=1 HL_VK_PASSTIME=1`), host load1 3.5 median against 6.4 in the run above:

| fps per second (median / min) | Frame time per second p50 / p99 / worst | Frames over 25 ms | Over 50 ms | Game CPU (median) | GPU time per frame |
|---|---|---|---|---|---|
| 60 / 49 | 16.67 / 17.56 / 22.14 ms | 50 of 9051 | 0 | 236 % | 13.0 ms |

The 43 fps above is put down to host load (load1 6.4 against 3.5; [0002](issues/0002-ally-60fps-gpu-bound.md)); HL_HITCH's
"off the CPU" counts were a stub on Linux and are not evidence ([0010](issues/0010-main-thread-off-cpu-hitches.md)). Where the frame goes (`hlbuild lprof`, 60 s; GPU passes):

- GPU 13.0 ms: the 1920x1080 scene passes 4.6 + 1.5 + 1.4 ms, a full-screen 3-target pass 0.76 ms, the rest small.
- Main guest thread 98.7 % busy; 20 % of it in a job-counter spin-wait (`f_71007a9b90`, guest 0x71007a9d4c), 12 % in
  game logic (`f_710073ab20`).
- Workers 36-40 % busy each; render thread 26 % (draw preparation 3 ms per frame); audio (`AK::EventManager`) 11 %.

## Playing from the save, every present (Ally)

Docked 1920x1080, `frame_rate = 60`, build `707f9dd`, 2026-12-08 17:13-17:25, two runs back to back
(`perf --scenario save --name play60-a|play60-b --seconds 270 frame_rate=60`): after the menu presses Luigi plays for
179 s (`perf.PLAY`: the room on the left stick with the Poltergust on and off, the flash tapped and charged, the burst;
the camera is not turned, HL_SCRIPT has no right-stick key). Intervals are the runtime's own: every present over 25 ms
(1.5x) is logged by HL_HITCH, so everything over 25 ms is exact and anything under reads "< 25".

| Run | Host load1 (median) | Presents | p50 | p99 | p99.9 | Max | Over 1.5x (25 ms) per min | Over 2x (33.3 ms) per min | Over 50 ms |
|---|---|---|---|---|---|---|---|---|---|
| play60-a | 5.0 | 10569 in 179 s | < 25 ms | 26.7 ms | 32.0 ms | 467.3 ms | 160.6 | 3.4 | 6 |
| play60-b | 3.8 | 10786 in 179 s | < 25 ms | < 25 ms | 27.9 ms | 608.0 ms | 11.4 | 2.0 | 4 |

- Run-to-run spread is large: frames over 1.5x differ 14x between the runs, and run a had more host load. One run
  per condition does not settle a change; compare against both.
- The two worst presents (467 and 608 ms) are the same moment in both runs: the script got Luigi killed (health 49 to
  20, then the loading screen and back at 99), so they are the game-over reload, not play.
- The other presents over 50 ms are the main guest thread in lifted code or an NVN call (HL_HITCH's "not on a CPU"
  and "blocked" were stubs on Linux in this build, [0010](issues/0010-main-thread-off-cpu-hitches.md)); no pipeline was created during play (0 and 1 "not made ahead"), so shader
  or pipeline creation does not line up with the stutters ([0010](issues/0010-main-thread-off-cpu-hitches.md)).
- The camera is never turned and the route depends on the room; the doors were not reached.

Memory: the game takes ~3.5 GB RSS plus ~1.8 GB of GPU memory; the Ally has 11.6 GB for the OS. With another
project's stopped (SIGSTOP) emulator runs holding ~8 GB of GPU memory, a first attempt thrashed (shader workers stuck
in disk reads, 51 s stalls) and the kernel OOM-killed plasmashell and another app; that run is void.

## First run

The first start on a machine (or after a driver or game-data change) compiles 5337 shader stages before the title:
99 s on the Ally, 221 s on Fedora (RX 6700 XT, under other agents' build load). Later starts read the pipeline cache.

## Playing from the save on this PC (primary target)

RX 6700 XT, same build `707f9dd`, docked 1920x1080, `frame_rate = 60`, the same play script, 2026-12-08 17:40-17:52:

| Run | Host load1 (median) | Presents | p50 | p99 | p99.9 | Max | Over 1.5x per min | Over 2x per min | Over 50 ms |
|---|---|---|---|---|---|---|---|---|---|
| pc-play60-a | 3.9 | 10744 in 178 s | < 25 ms | < 25 ms | 26.0 ms | 311.2 ms | 7.4 | 1.7 | 4 |
| pc-play60-b | 3.8 | 10814 in 179 s | < 25 ms | < 25 ms | 25.7 ms | 313.0 ms | 7.0 | 1.0 | 2 |

- The two runs agree (unlike the Ally's). The max is the game-over reload (the script gets Luigi killed); the other
  presents over 2x fall at the same play times in both runs (about 97 s, 201-207 s and 227 s), in the main thread's
  job-system code ([0010](issues/0010-main-thread-off-cpu-hitches.md)).
- GPU busy 63 % median; game CPU ~2 cores.
