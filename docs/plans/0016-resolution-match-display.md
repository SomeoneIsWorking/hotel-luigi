---
id: 0016
title: "Match Display" as a Resolution choice
status: done
created: 2026-12-09
---

The user (2026-12-09, Fedora): "Can you add \"Match Display\" output resolution?"

A `resolution_scale` choice that makes the picture the size it is shown at (the window's height; the monitor's in
borderless and fullscreen), so the upscaler outputs at the display's resolution and the preset draws below it.

## Done (fork `801860f`)

`resolution_scale = display` (`gfx_options.c` `scale_display`): `nvn_vk_draw.c` `rs_display_scale` is the picture's
height on screen (the window's; less when the picture keeps a wider shape) over the game's own, 0.25 .. 3.0; after
each present the render thread applies it again when the window changed size. The panel's row reads "Match display
(<height>p)" and the preset its draw height from it; the launcher offers it without a height (it cannot know the
game's window).

Shown on this PC (2026-12-09, the user's save, FSR 3.1 Quality): the hidden window's 3200x1800 (1280x720 at the
desktop's 2.5 scale; an unmapped window does not go borderless) gave "Match display (1800p)" and FSR from 2133x1200 to
3200x1800. Not shown: following a window resize while the game runs.
