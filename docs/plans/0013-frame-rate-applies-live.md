---
id: 0013
title: Frame rate changes apply in the running game, without a restart
status: done
created: 2026-12-08
---

The user (2026-12-08, Fedora), about the in-game panel's Frame rate row: "It says FPS change needs game restart but I
think you can change that".

Today the row is `A_RESTART` in `runtime/pcmenu.c` ("Applies at the next start"): the new `frame_rate` is written to
graphics.ini and read once at start. The plan: find every reader of the frame rate (the pacing clock, the game's tick
scaling, frame generation's half-frame) and make it follow the setting while the game runs, then mark the row as
applying live.

## Done (fork `514640f`)

- `games/lm3/runtime/lm3_imports.c` `lm3_frame_rate_apply`: main's frame time (main+0x13c94dc) and limiter wait
  (main+0x13c8e64) from `frame_rate`, at the start and on every change; 30 puts the game's own values back. The game
  reads both every frame (`f_71007a3e70`).
- `game_shim_eh.c` `h_frame_timer`: on or off from that constant each frame (was decided once).
- `display.c` `display_frame_rate_apply`: the game's present interval from its own request and the new pacing rate;
  the vsync thread restarts its clock and takes the display lock again. `gfx_pace_rate` follows `frame_rate` as it is
  now (the start-only `RECOMPS_UNCAP` variables are gone).
- `pcmenu.c`: the Frame rate row is `A_RATE` and applies at once.

Shown on this PC (2026-12-08, the user's save, `HL_PCMENU_OPEN=100`, Frame rate stepped 30 -> 40 -> 60 mid-play):
the log's `frame-time:` lines go from 30 frames a second to 60-61 with no restart, the constants go 33.3 -> 25 ->
16.7 ms and 350 -> 0 ms, the same values a start at 60 sets. Not shown: a step back down (60 -> 30) and a timed check
of game speed after the change (the walk in the shots was stopped by walls).
