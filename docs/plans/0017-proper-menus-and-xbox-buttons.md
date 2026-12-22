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
| Buttons in text (title, hint bar, dialog) | plain white letters and shapes drawn by `prompt_art.h`, not `port-assets` | seen |
| Buttons as pictures (over objects, button models, dialog buttons) | the letter is repainted on the game's own cap | code |
| Never replaced | sticks (a bare ring, or a Switch-style L), SL / SR, HOME, the four-dot pictures | seen: sticks on the map; the rest code |
| Settings > Controls | a picture of a Switch Pro Controller; "LB + R" with the R left as the Switch's; the right stick's press shown as "R"; a Switch pad in the gyro picture | seen |
| Co-op dialog | pictures of Joy-Con halves | seen |
| Choosing co-op, or Reconnect Controllers | the port's own green list ("Connect controllers", "L + R: join  A: done  B: back") in place of the Switch's pad screen, with Switch letters on any pad | code |
| Game text | names Joy-Con and Nintendo Switch Pro Controllers | in the running game's text table |
| Which button confirms on an Xbox pad | B, the right one ([0018](../issues/0018-xbox-pad-confirms-with-b.md)) | seen |
| Pause menu's Guide | opens nothing ([0019](../issues/0019-guide-opens-nothing.md)) | seen |

Not seen yet: prompts over objects in rooms, tutorials, Reconnect Controllers, the "Preparing shaders" screen.

The game has two styles. The title and file select use grey bevelled plates with a thin double line, the chosen one blue
with a white arrow. The pause menu is the red Virtual Boo screen; its Guide/Settings > Settings already has sub-page
plates, value rows (Hints from E. Gadd), a slider (brightness) and an "Apply changes?" dialog.

## Menu design (draft; judged on frames of the running game)

The way in is the game's own Settings page (pause menu, Guide/Settings > Settings), which gains the four pages below
beside its own; the green panel goes once everything in it has a place. A page holds only its rows. No row scrolls and no text names a file, a library or a key of an ini.

| Page | Rows |
|---|---|
| Picture | Fullscreen; Resolution (with Match display); Upscaling; Upscaling quality; Frame rate; Frame generation; HDR, only on an HDR display; Wide picture, only on a display wider than 16:9 |
| Sound | Volume; Surround, only when the output has the speakers |
| Controls | Button pictures; Invert camera left/right; Invert camera up/down; Stick dead zone; Mouse speed; Change buttons; Change keys |
| Game | Language; Show health and money |

- Resolution, Upscaling, Upscaling quality, Frame rate and Frame generation are rows the user asked for or shaped (0006,
  0013, 0014, 0015, 0016) and keep that behaviour: only what the GPU runs is offered, and the quality shows its height.
  Upscaling quality and Frame generation show only while Upscaling is on.
- Decided by the port instead of a row: window size (dragged), vertical sync, console mode (docked), shadow resolution,
  debanding (on), sharpness, picture fit (keeps its shape), frame generation's type and HUD handling, HDR format, white,
  peak and gamma, ray tracing (off) and the performance overlay. Their `graphics.ini` keys stay and are obeyed.
- On this PC no setting differs from the shipped default (checked 2026-12-22), so no row stays on that ground. The
  Ally's settings are to be checked before the rows go.
- Look: built from the Settings page's own pieces (plates, value rows, slider, dialog, hint bar, sounds, motion) through
  the game's code. If that code cannot be extended within reason, the reason goes to the user before any lookalike.
- Buttons: the `gamepad-xbox360` set of `port-assets`, sticks included, in text, hint bars and pictures.

## Progress

- 2026-12-22: audit from the code, then from a run of a copy of the install (`tools.hotel capture`).
- 2026-12-22: the Xbox family replaces the whole picture with `port-assets` art instead of a letter on a Switch cap: text,
  hint bars, button pictures, sticks, SL / SR, HOME, the four dots with one filled, and every controller picture. Seen: hint
  bars, dialogs, the map bar, the prompt over the duck in Sewer C, Settings > Controls, the co-op dialog. LT + RT and
  the round button model over things to use are seen too. Still to see: tutorials, the ring while pulling a ghost, the map's stick with
  its light cap.
- 2026-12-22: the controller picture was rejected by the user and redrawn in the game's own style ([0020](../issues/0020-controller-picture-looked-bad.md)).
  The lines of the Controls page end on the Xbox pad's own buttons.
- 2026-12-22: the game's own screens can take the port's pages: their parts are found, filled and animated by a few functions
  the port can call ([game-menus](../game-menus.md)). A row of its Settings page showed the port's own text in the running game.
  A page has three rows; longer pages need copies of a row, which the drawing code allows and which is the next thing to try.
- 0018 is intended: button positions stay the Switch's. Order: the prompts, then the Settings page, then 0019.

## Done when

Frames from the running game show the new menus and the Xbox buttons in every kind of place listed, and the
user accepts them.
