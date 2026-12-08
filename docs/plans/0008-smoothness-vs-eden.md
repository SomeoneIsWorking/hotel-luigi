---
id: 0008
title: Smoothness from present intervals, Hotel-Luigi against eden on the Ally
status: in-progress
created: 2026-12-08
---

The user (2026-12-08, Fedora, relayed by the fedora coordinator), about Luigi's Mansion 3 on eden: "the measurements
always misled us because you were saying it runs smooth 60fps which maybe it was but it was so stuttery that that
wasn't the experience at all". The rule is in perf-units (re-harness 88a704b): smoothness is judged from individual
present intervals (p50, p99, p99.9, max, and presents over 1.5x and 2x the target per minute); median fps and
per-second averages never stand alone.

The coordinator's ask: re-measure the Sewer C walk on the Ally that way, repeated for a run-to-run spread, then eden
the same way on the Ally (same save, same walk, 1080p, eden's 60 fps unlock), and report both.

## Design

- One instrument for both: MangoHud's per-frame log (time between the application's own presents), the same layer in
  both processes, so the two columns are comparable.
- Hotel-Luigi: `perf --scenario save` as before (hidden window, the game's own 60 Hz clock), MangoHud logging the walk.
- eden: the same save on a copy, the same menu presses and walk from a virtual gamepad (uinput, the game's own input
  path), docked at 1x (1920x1080), a 60 fps patch, in a nested compositor at 60 Hz that shows nothing on the panel.
- Each side run at least twice; the report gives p50, p99, p99.9, max and presents over 1.5x and 2x per minute, with
  the spread.

## Progress
The user (2026-12-08, Fedora, relayed): "especially like if you load my latest save and like try to do something like
walking or playing the game normally, if you stand still usually nothing happens". So: the newest save of the
player's (eden's save folders checked for anything newer than the imported one), measured while playing (walking,
turning the camera, the vacuum and the flash, going through doors), never standing still or on a menu, and the same
input route for Hotel-Luigi and eden (the uinput script pad for both).

- 2026-12-08: MangoHud present logging added to `perf --scenario save`; `eden-prepare` / `eden-perf` (eden's own
  copy of config and data, docked 1x, 60 FPS patch, headless gamescope at 60 Hz, screenshots every 10 s). First eden
  trial booted to the title with the update and patch query, but the script pad's presses did not arrive (the pad's
  own event node shows no events): being fixed.
