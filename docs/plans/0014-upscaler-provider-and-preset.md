---
id: 0014
title: Upscaler provider and preset as two settings
status: planned
created: 2026-12-08
---

The user (2026-12-08, Fedora): "We should also separate Upscale provider and preset options".

Today one `upscaler` row holds every provider and preset together (`fsr3_quality`, `dlss_balanced`, ...). The plan:
one row for the provider (Off, FSR 3, DLSS, FSR 4, XeSS; only those this GPU runs, `runtime/upscaler_support.h`) and
one for the preset (Native AA, Quality, Balanced, Performance, Ultra Performance), in the game's panel, the launcher
and graphics.ini.
