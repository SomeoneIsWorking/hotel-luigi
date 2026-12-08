---
id: 0012
title: Upscaler options list choices the device cannot run (DLSS, FSR 4)
status: resolved
symptom: the in-game upscaling options offer DLSS and FSR 4 on this PC (RX 6700 XT, Linux), which cannot run them
state_items: [S014]
tags: [settings, upscaler, ui]
created: 2026-12-08
updated: 2026-12-08
---

The user (2026-12-08, Fedora): "Upscaling options list items that are incompatible incompatible on the device like
DLSS and FSR4".

Expected: the list offers only the upscalers this device and platform can run (DLSS needs an NVIDIA GPU; FSR 4 needs
RDNA 4; both come as vendor runtimes), and says why a missing one is missing.

## Cause

The game's panel (`runtime/pcmenu.c`, `k_rows`) and the launcher (`launcher/src/app.cpp`, `setting_defs`) each kept a
fixed list of every upscaler value; nothing asked which ones the GPU and platform run. The backends refused later
(`nvn_vk_dlss.c` "this is not an NVIDIA GPU"; FSR 4 and XeSS are compiled for Windows only) and FSR 3.1 ran instead.

## Fix

Fork `d40acaf`: `runtime/upscaler_support.h` is the one rule (PCI vendor and platform: DLSS on NVIDIA under Windows or
Linux, FSR 4 on AMD under Windows, XeSS under Windows; frame generator DLSS on NVIDIA under Windows, FSR everywhere).
The panel's left/right stepping passes over values the GPU in use cannot run (`nvn_vk_gpu_vendor`); the launcher asks
Vulkan for the GPUs here (`launcher/src/gpu_vendors.cpp`), passes over the same values and hides the Get buttons of
vendors with no GPU here; the DLSS and FSR 4 backends refuse through the same rule. The panel's help text says the list
holds only what this GPU runs. Values the Windows vendor runtimes refuse on an older card of the right vendor (FSR 4
on AMD before the vendor's minimum) are still offered there: the AMD runtime decides.

Shown on this PC (RX 6700 XT, 2026-12-08): the panel's Upscaling row steps Off, FSR 3 Native AA ... FSR 3 Ultra
Performance and stops (`HL_PCMENU_SHOT` picture); Frame generation: type stays FSR; the launcher logs
"Vulkan GPU vendors: 0x1002 0x10005; upscalers offered: FSR 3.1".
