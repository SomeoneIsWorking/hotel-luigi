---
id: 0020
title: The Xbox controller drawn on the Controls page looked bad
status: resolved
symptom: Settings > Controls showed a cartoon-like pad with a jagged pale rim, unlike the game's own drawings
state_items: [S020]
tags: [prompts, art]
created: 2026-12-22
updated: 2026-12-22
---

Reported 2026-12-22 (Fedora) from a frame of the first Xbox version of the page: the pad looks terrible.

Causes:

- The drawing (`gamepad_front` in `port-assets`) was a small cartoon icon enlarged: thick outlines, shading, no bumpers.
  The game draws its pads as flat greys with thin even lines, dark buttons and small letters.
- `prompts.c` packed each 4x4 block as a straight line between two colours. Where a dark outline lies between a clear
  edge and the fill there are three, so the outline broke into dashes.

Fix: the pad redrawn in the game's style with its buttons where the page's lines end; the blocks may now give
transparency its own weights (`astc_la_edge`, `astc_rgba_edge`), and `astc_best` keeps the encoding closest to the drawing.

Seen in the running game: Settings > Controls and the co-op dialog.
