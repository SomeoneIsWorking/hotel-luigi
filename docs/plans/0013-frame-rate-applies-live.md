---
id: 0013
title: Frame rate changes apply in the running game, without a restart
status: planned
created: 2026-12-08
---

The user (2026-12-08, Fedora), about the in-game panel's Frame rate row: "It says FPS change needs game restart but I
think you can change that".

Today the row is `A_RESTART` in `runtime/pcmenu.c` ("Applies at the next start"): the new `frame_rate` is written to
graphics.ini and read once at start. The plan: find every reader of the frame rate (the pacing clock, the game's tick
scaling, frame generation's half-frame) and make it follow the setting while the game runs, then mark the row as
applying live.
