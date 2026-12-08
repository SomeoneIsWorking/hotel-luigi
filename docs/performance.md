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

## First run

The first start on a machine (or after a driver or game-data change) compiles 5337 shader stages before the title:
99 s on the Ally, 221 s on Fedora (RX 6700 XT, under other agents' build load). Later starts read the pipeline cache.
