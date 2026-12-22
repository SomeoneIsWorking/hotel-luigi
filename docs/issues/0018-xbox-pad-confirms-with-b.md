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

Read in the code; not yet seen in the running game. Swapping it also moves the gameplay buttons, since the game uses one
mapping for both, so the choice is shown to the user with frames ([0017](../plans/0017-proper-menus-and-xbox-buttons.md)).
