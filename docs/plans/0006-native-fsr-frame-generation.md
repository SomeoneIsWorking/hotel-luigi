---
id: 0006
title: AMD FSR 3.1 frame generation on Linux, natively from AMD's MIT GLSL
status: in-progress
created: 2026-12-08
---

The user (2026-12-08, Fedora): "I'd rather use docked mode and I think you can add AMD framegen to it".

## Where it goes

Fork `SomeoneIsWorking/hotel-luigi-recomp` (of Zexyen/Hotel-Luigi), pinned in `upstream/`. Upstream's
`runtime/nvn_vk_fg.c` already owns frame generation for every platform: the HUD-less copy of each frame (`fg_draw`),
the pacing (the generated picture goes to the window, the real frame half a game frame later), the display-rate check,
and `HL_FG_SHOT` / `HL_FG_HUDSHOT` test pictures. Only the generator is platform-specific: on Windows `fga_prepare` /
`fga_run` call AMD's prebuilt DLLs; elsewhere they are stubs ("AMD ships its frame generation DLLs for Windows only").

## Design

A native generator for `frame_generator = fsr` where AMD's DLLs are not available: AMD's FidelityFX SDK v1.1.4 (MIT)
optical-flow and frame-interpolation passes, as Vulkan GLSL, compiled and dispatched the way upstream's
`nvn_vk_fsr.c` already runs AMD's FSR 3.1 upscaler GLSL (third_party/fsr3, our glslang shim, its images and
pipelines). The host side follows AMD's `ffx_opticalflow.cpp` and `ffx_frameinterpolation.cpp` for constants,
resources and pass order:

- optical flow on the HUD-less frame: prepare luma, luminance pyramid, scene-change histogram and divergence, then per
  pyramid level compute / filter / scale (v5 advanced);
- frame interpolation: setup, reconstruct and dilate (game depth and motion vectors from `fsr_run`), reconstruct the
  previous depth, game and optical-flow vector fields, disocclusion mask, interpolation, inpainting pyramid and
  inpainting; the real frame's HUD over the result.

Inputs exist only when `fsr_run` runs, so it needs an upscaler mode: docked with `upscaler = fsr3` (FSR 3.1 as
anti-aliasing at 1920x1080). Upstream's motion vectors are the camera's only (characters and effects moving on their
own get the camera's motion): the optical flow is what covers those, and they are where artifacts are expected.

Target on the Ally: docked, `frame_rate = 30` (held steadily today), generated to 60 pictures a second on its 120 Hz
panel.

## Phases

1. Vendor AMD's GLSL and headers for the two effects into `runtime/third_party/` with AMD's licence.
2. The generator module; `fga_prepare` / `fga_run` reach it off Windows.
3. Proof: `HL_FG_SHOT` pictures lie between their two real frames (Fedora, then the Ally); the on-screen rate doubles.
4. Ally measurement from the player's save: the generator's GPU time per picture and the pacing.

## Dropped (2026-12-08)

The user (2026-12-08, Fedora): "Frame generation is also take it or leave it if it runs 60 fine here", after naming
this PC the primary target. It does run 60 here (`docs/performance.md`, Playing from the save on this PC), so it is
left. The written generator (built and linked, never run in the game) is kept unpinned on the fork's branch
`fsr-framegen` (`4ccbcb0`, AMD's GLSL vendored in `8006ea4`); the pinned branch `ally-perf` no longer carries it.

## Asked for again (2026-12-08)

The user (2026-12-08, Fedora), with the upscaler-list report: "also add framegen support please". The plan is back
in progress from the parked generator on the fork's `fsr-framegen` branch (`4ccbcb0`): rebase it on the pinned
`ally-perf`, then prove it in the game on this PC.

## Progress

- Phases 1 and 2: on the pinned `ally-perf` (`4fd539c`, `9130d28`, `8a4c511`, rebased from `fsr-framegen`).
- Phase 3 on this PC (2026-12-08, `perf --scenario save --name pc-fg60 frame_rate=60 upscaler=fsr3
  frame_generation=on vsync=off HL_FG_SHOT=6500`): AMD's passes build (17 compute pipelines, 1.1 s), 3600 generated
  pictures, 3599 shown ahead of their frame; `fg_gen_6501` lies between `fg_real_6500` and `fg_real_6501` (Luigi, the
  duck and the paper boat each part way; RMSE to the two real frames 0.0083 and 0.0068 against 0.0142 between them).
  Host load1 11.8 from other agents' builds, so that run's pacing is not a measurement.
- This PC's display is 60 Hz: with vsync on, frame generation at `frame_rate = 60` is refused (it needs twice the
  rate); `frame_rate = 30` with frame generation gives 60 on screen.
- Left: the Ally (phase 3's second machine, phase 4); a run there was stopped by the user on 2026-12-08.
