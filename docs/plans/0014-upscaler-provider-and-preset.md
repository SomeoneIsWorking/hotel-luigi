---
id: 0014
title: Upscaler provider and preset as two settings
status: done
created: 2026-12-08
---

The user (2026-12-08, Fedora): "We should also separate Upscale provider and preset options".

Today one `upscaler` row holds every provider and preset together (`fsr3_quality`, `dlss_balanced`, ...). The plan:
one row for the provider (Off, FSR 3, DLSS, FSR 4, XeSS; only those this GPU runs, `runtime/upscaler_support.h`) and
one for the preset (Native AA, Quality, Balanced, Performance, Ultra Performance), in the game's panel, the launcher
and graphics.ini.

## Done (fork `4e4e3ca`)

`runtime/gfx_options.c` reads `upscaler = off | fsr3 | dlss | fsr4 | xess` and `upscaler_preset = native | quality |
balanced | performance | ultra_performance` (env `HL_UPSCALER`, `HL_UPSCALER_PRESET`) and makes the backends' mode
(`GfxOptions.upscaler`, 0 .. 20) from them; the PC menu (`pcmenu.c`) and the launcher (`setting_defs`) have one row
each, and the provider row still offers only what this GPU runs. The old combined values (`fsr3_quality`, `dlaa`, ...)
read as off; both installs had `upscaler = off`.

Shown on this PC (2026-12-08, the user's save, panel opened mid-play): Upscaling steps Off -> FSR 3.1 and stops; the
preset steps Native AA -> Ultra Performance; after the panel closes FSR 3.1 runs from 640x360 to 1920x1080 (1/3
across). The presets have no 900p floor (`nvn_vk_fsr.c` `fsr_ratio`); the old help text that said so is corrected.
