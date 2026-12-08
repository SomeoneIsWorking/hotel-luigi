---
id: 0005
title: Increase performance; FSR 3.1 frame generation and super resolution
status: dropped
created: 2026-12-08
---

The user (2026-12-08, Fedora): "Can we increase performance? Also does it have FSR3.1 framegen and super resolution?"

The user (2026-12-08, Fedora), after the settings comparison was proposed: "No I mean, can you optimize the game? I'd
rather use docked mode and I think you can add AMD framegen to it".

So: keep `console_mode = docked`; make the game itself cheaper (code, not settings), and add AMD FSR 3.1 frame
generation on Linux. The settings comparison below is dropped.

## What upstream has (v0.2.27, `config/graphics.ini`, `runtime/nvn_vk_fsr.c`, `runtime/nvn_vk_fg.c`)

- FSR 3.1 super resolution: yes on Linux. `upscaler = fsr3` with `upscaler_preset = native` (anti-aliasing at native size) or `quality |
  fsr3_balanced | fsr3_performance | fsr3_ultra_performance` (draws at 1/1.5 .. 1/3 across and upscales; only when the
  output is 900p or more). Built from AMD's MIT GLSL in-tree; nothing to download.
- FSR 3.1 frame generation: Windows only. It loads AMD's FidelityFX API DLLs (`amd_fidelityfx_framegeneration_vk.dll`);
  AMD ships no Linux build, and the code is under `#ifdef _WIN32`. DLSS frame generation is Windows too.

## Design

All runs so far used `console_mode = docked` (scenes at 1920x1080). At `frame_rate = 60`, from the player's save
(`perf --scenario save`), measure each against the docked baseline (43 fps median):

1. `console_mode = handheld` (scenes at 1280x720);
2. `upscaler = fsr3`, `upscaler_preset = quality` (docked, drawn at 1280x720, FSR 3.1 to 1080p);
3. `resolution_scale = 0.75` (1440x810).

Each new setting translates shaders on its first start, so each gets one unmeasured warm-up run first. The best one
becomes the Ally install's `config/graphics.ini` default if the user wants it.

Progress (2026-12-08): the first batch in the Ally slot failed on a run name with a space (the tool now refuses
such names); the rerun was stopped by Claude Code when Fedora ran critically low on memory, before any warm-up
finished. No measurements yet; rerun the three warm-ups and measured runs in a new Ally slot.

Dropped 2026-12-08: the user wants the game made cheaper in docked mode and AMD frame generation added, not a
settings comparison. That work is [0006](0006-native-fsr-frame-generation.md) and [0007](0007-optimize-docked-ally.md).
