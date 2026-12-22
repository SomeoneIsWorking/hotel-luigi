---
id: 0018
title: An Xbox pad confirms with B and goes back with A
status: wontfix
symptom: On an Xbox pad the menus confirm with B and cancel with A, and the prompts show B for confirm.
state_items: [S020]
tags: [input, prompts]
created: 2026-12-22
updated: 2026-12-22
---

# An Xbox pad confirms with B and goes back with A

`layout = auto` in `controllers.ini` maps by position for every pad but a GameCube one (`runtime/nnpad_sdl.c`:
`eff_layout`), so the game's A is the right button, Xbox B. The prompts follow that mapping correctly.

Seen 2026-12-22: the title says "Press B to Start" and hint bars "A Back, B Select". Intended: asked
the same day, the user has the game keep the Switch's button positions, in menus and in play, on every pad. Each prompt
shows the button that sits in that position.

The game uses one mapping for menus and play. By printed letter instead, four actions would move: Strobulb B to A,
Action / Dark-Light Y to X, Suction Shot X to Y, Change Movement A to B ([0017](../plans/0017-proper-menus-and-xbox-buttons.md)).
