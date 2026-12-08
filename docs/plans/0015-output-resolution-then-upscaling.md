---
id: 0015
title: Resolution is the output; the preset shows what it draws at
status: done
created: 2026-12-09
---

The user (2026-12-09, Fedora): "normally, I prefer to set output resolution then upscaling instead of selecting render
+ upscaling because like idk what 1080p + quality will upscale to".

The game already works that way: `resolution_scale` (the "Internal resolution" row) is what the upscaler outputs, and
the preset draws the scene smaller (`fsr_ratio`: 1/1.5, 1/1.7, 1/2, 1/3 across) and upscales to it. The design: the row
is named and described as the resolution (the output), and the preset row shows the height it draws at, as
"Quality (720p)", in the game's panel and the launcher.

## Done (fork, 2026-12-09)

The row is "Resolution" (help: with Upscaling on, what the upscaler outputs); the preset shows the height it draws at
from `hl_preset_ratio` (`runtime/upscaler_support.h`, which `nvn_vk_fsr.c` `fsr_ratio` now reads too), in the panel and
the launcher. Shown on this PC: Resolution 1.0x (1080p) with FSR 3.1 reads "Quality (720p)", "Performance (540p)".
