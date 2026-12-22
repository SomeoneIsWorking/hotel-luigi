---
id: 0017
title: Luigi's Mansion 3 in-game menus and Xbox buttons made properly
status: in-progress
created: 2026-12-22
---

# Luigi's Mansion 3: in-game menus and Xbox buttons made properly

Asked for 2026-12-22 (Fedora): the port feels careless. What bothers the user is its overlay menus, the
lack of proper Xbox buttons, and little care taken overall. The same complaint covers Wind Waker HD, Tears
of the Kingdom, Luigi's Mansion 3 and Super Mario Sunshine.

## Design

- The port's options are part of the game: opened from its own menus, in its fonts, colours, frames, sounds
  and motion, settings grouped into submenus with their own pages. No debug-style overlay is left in what
  players see.
- Every place the game shows a button shows the Xbox one: HUD, dialog, menus, tutorials and pictures with a
  button painted in. The style changes while the game runs. Art comes from `port-assets`.
- The rest of the careless feel is found by playing the first hour as a player would and listing what looks
  or behaves unlike a finished game, each as its own issue.

## Where it is built

In the maintained fork (`upstream/`, GPL-3.0, branch `ally-perf`): the port's menu is `runtime/pcmenu.c` and
`runtime/nvn_vk_pcmenu.c`, the button art `games/lm3/runtime/prompts.c` and `runtime/prompt_art.h`, the pad mapping
`runtime/nnpad_sdl.c`.

## Audit

What the port adds or changes. "Seen" is a frame of the running game; "code" is read in the fork and still to be seen.

| Place | Now | From |
|---|---|---|
| Settings panel | a green monitor over the right half: its own fonts, colours and frames, none of the game's; opened by F1 or Start + Select only, named nowhere in the game's menus | seen |
| Its Graphics tab | one flat scrolling list of about 25 rows; help text names DLL files and the launcher | seen |
| Its sound | the game is held while it is open, so its sound stops and the panel makes none | code |
| First start | a "Preparing shaders" screen in the same green | code |
| Performance overlay, debug level list | drawn by the runtime; off unless switched on | code |
| Buttons in text (title, hint bar, dialog) | white one-colour shapes drawn by `prompt_art.h`, not `port-assets`; the keyboard set seen, the Xbox set not yet | seen / code |
| Buttons as pictures (over objects, button models, dialog buttons) | the letter is repainted on the game's own cap | code |
| Never replaced | sticks, SL / SR, HOME, the four-dot pictures | code |
| Which button confirms on an Xbox pad | B, the right one ([0018](../issues/0018-xbox-pad-confirms-with-b.md)) | code |
| Pause menu's Guide | opens nothing ([0019](../issues/0019-guide-opens-nothing.md)) | code |

The game's own style, from its frames: grey bevelled plates with a thin double line, the chosen one blue with a white
arrow at its left, the picture behind blurred, white hint text on a dark bar at the bottom.

## Menu design (draft; judged on frames of the running game)

The way in is an entry in the game's own menus, title and pause, beside its Options. It opens a list of four pages plus
Quit; a page holds only its rows. No row scrolls and no text names a file, a library or a key of an ini.

| Page | Rows |
|---|---|
| Picture | Fullscreen; Resolution (with Match display); Upscaling; Upscaling quality; Frame rate; Frame generation; HDR, only on an HDR display; Wide picture, only on a display wider than 16:9 |
| Sound | Volume; Surround, only when the output has the speakers |
| Controls | Button pictures; Confirm button; Invert camera left/right; Invert camera up/down; Stick dead zone; Mouse speed; Change buttons; Change keys |
| Game | Language; Show health and money |

- Resolution, Upscaling, Upscaling quality, Frame rate and Frame generation are rows the user asked for or shaped (0006,
  0013, 0014, 0015, 0016) and keep that behaviour: only what the GPU runs is offered, and the quality shows its height.
  Upscaling quality and Frame generation show only while Upscaling is on.
- Decided by the port instead of a row: window size (dragged), vertical sync, console mode (docked), shadow resolution,
  debanding (on), sharpness, picture fit (keeps its shape), frame generation's type and HUD handling, HDR format, white,
  peak and gamma, ray tracing (off) and the performance overlay. Their `graphics.ini` keys stay and are obeyed.
- On this PC no setting differs from the shipped default (checked 2026-12-22), so no row stays on that ground. The
  Ally's settings are to be checked before the rows go.
- Look: the game's grey plates, blue for the chosen one with its white arrow, the blurred picture behind, its fonts, its
  hint bar with the buttons, its sounds and its slide and fade. The game's own drawing and sounds are used where they
  can be called; how its options screen is built is the next thing to find out.
- Buttons: the `gamepad-xbox360` set of `port-assets`, sticks included, in text, hint bars and pictures.

## Progress

- 2026-12-22: audit from the code and earlier runs. Frames of the pause menu, the options, dialog and the Xbox set are
  still to be taken.

## Done when

Frames from the running game show the new menus and the Xbox buttons in every kind of place listed, and the
user accepts them.
