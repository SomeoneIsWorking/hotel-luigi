---
id: 0015
title: Resolution is the output; the preset shows what it draws at
status: in-progress
created: 2026-12-09
---

The user (2026-12-09, Fedora): "normally, I prefer to set output resolution then upscaling instead of selecting render
+ upscaling because like idk what 1080p + quality will upscale to".

The game already works that way: `resolution_scale` (the "Internal resolution" row) is what the upscaler outputs, and
the preset draws the scene smaller (`fsr_ratio`: 1/1.5, 1/1.7, 1/2, 1/3 across) and upscales to it. The design: the row
is named and described as the resolution (the output), and the preset row shows the height it draws at, as
"Quality (720p)", in the game's panel and the launcher.
