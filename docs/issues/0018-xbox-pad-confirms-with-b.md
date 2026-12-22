---
id: 0018
title: An Xbox pad confirms with B and goes back with A
status: open
symptom: On an Xbox pad the menus confirm with B and cancel with A, and the prompts show B for confirm.
state_items: [S020]
tags: [input, prompts]
created: 2026-12-22
updated: 2026-12-22
---

# An Xbox pad confirms with B and goes back with A

`layout = auto` in `controllers.ini` maps by position for every pad but a GameCube one (`runtime/nnpad_sdl.c`:
`eff_layout`), so the game's A is the right button, Xbox B. The prompts follow that mapping correctly.

Seen 2026-12-22: the title says "Press B to Start" and hint bars "A Back, B Select". Decided the same day: on an Xbox pad
A confirms and B goes back. The game uses one mapping for menus and play, so what moves in play is checked first ([0017](../plans/0017-proper-menus-and-xbox-buttons.md)).
