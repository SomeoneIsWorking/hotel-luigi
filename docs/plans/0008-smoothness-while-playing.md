---
id: 0008
title: Smoothness from present intervals while playing, on the Ally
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

The user (2026-12-08, Fedora, relayed): "especially like if you load my latest save and like try to do something like
walking or playing the game normally, if you stand still usually nothing happens". So: the newest save of the
player's (eden's save folders checked for anything newer than the imported one), measured while playing (walking,
turning the camera, the vacuum and the flash, going through doors), never standing still or on a menu, and the same
input route for Hotel-Luigi and eden (the uinput script pad for both).

## Design

- The user's newest save: eden's save on Fedora (2026-08-16), already the imported one; the Ally's eden save is older.
- `perf --scenario save`: hidden window, the game's own 60 Hz clock, docked 1920x1080, `frame_rate = 60`; after the
  menu presses Luigi plays from second 90 (`perf.PLAY`: the room on the left stick with the Poltergust on and off,
  the flash tapped and charged, the burst), never standing; HL_SCRIPT is the input (a script pad cannot reach a game
  on the Ally: Painted Wall grabs every pad by the user's design).
- Present intervals from the runtime's own log (`frametimes`: the per-second frame counts and HL_HITCH's every present
  over 1.5x): p50, p99, p99.9, max and presents over 1.5x and 2x the target per minute; at least two runs, with their
  spread.
- The camera (right stick) has no script key in upstream's HL_SCRIPT, so it is not turned.

## Progress

- 2026-12-08: the play script replaces the square walk. MangoHud was tried as the present log and wrote no file in
  the hidden window's runs, so the runtime's own log is the instrument.
- 2026-12-08: baseline measured, two runs (`docs/performance.md`, Playing from the save): p99.9 32.0 / 27.9 ms, over
  2x 3.4 / 2.0 per minute; the slow presents are mostly the main thread off the CPU ([0010](../issues/0010-main-thread-off-cpu-hitches.md)).
  Open: the camera is not turned and the doors were not reached; the script gets Luigi killed once.
- 2026-12-08: the eden side is dropped (the user, answering whether to run both visibly through Painted Wall: "you
  don't need to do eden vs Hotel-Luigi comparison"); the eden harness was removed before it landed.
