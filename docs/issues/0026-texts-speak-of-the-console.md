---
id: 0026
title: Three of the game's texts speak of the console
status: resolved
symptom: the saving screen asks not to turn off the console; ScreamPark says it is played on a single console, and that five or more players need Joy-Con or Pro Controllers
state_items: [S020]
tags: [texts, prompts]
created: 2026-12-23
updated: 2026-12-23
---

Found 2026-12-23 while reading the game's texts for controller names (0017).

Cause: the texts are the console's own, in all 13 languages: 0x7f7d812a (saving), 0x876c213a (ScreamPark) and 0x5a7b4623 (its players).

Fix: `games/lm3/runtime/pc_texts.h` in the fork changes the words when a language's text table is read. `tests/pc_texts_test.c` checks it, also over
the 13 tables of the game's archive.

Shown on the Ally (fork `11c0d42`, 2026-12-23): a new game asks not to close the game while it saves; ScreamPark with six players says it needs a
controller for each. The "in one place" sentence (0x876c213a) was not met on a screen; it is covered by the test only.
