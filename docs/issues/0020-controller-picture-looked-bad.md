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

The lines of Skip and Pause Menu ended at the pad's top edge, where the Switch pad has - and +. Fix: `controls_page.c` ends
them on View and Menu for the Xbox pictures. Every line was then checked on both looks of the page: LT, RT, D-pad, sticks and
the face buttons (one line for all four, ending at the right one as in the game) meet their buttons. A style changed while
the page is open moves the lines when it is opened again.

The stick without a letter (the map's Cursor Movement) looked like an empty ring on the dark bar; it has a light cap now
(`port-assets` 2684d02).
