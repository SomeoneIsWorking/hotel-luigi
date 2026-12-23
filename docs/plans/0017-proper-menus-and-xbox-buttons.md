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

In the maintained fork (`upstream/`, GPL-3.0, branch `main`): the port's menu is `runtime/pcmenu.c` and
`runtime/nvn_vk_pcmenu.c`, its own screens `games/lm3/runtime/port_screens.c`, the button art `games/lm3/runtime/prompts.c` and `runtime/prompt_art.h`, the pad mapping
`runtime/nnpad_sdl.c`.

## Audit

What the port added or changed when the work began. "Seen" is a frame of the running game; "code" is read in the fork and still to be seen.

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

The way in is the game's own Settings page (pause menu, Guide/Settings > Settings): its third entry, PC Settings, opens the
game's three-row pages with the port's rows, LB and RB between them. The green panel is gone (2026-12-23). No text names a file, a library or a key of an ini.

| Page | Rows |
|---|---|
| Display | Full Screen; Resolution (with Match Display); Frame Rate |
| Upscaling | Upscaling; Quality; Frame Generation |
| Controllers | Player 1; Player 2: which controller is whose, left and right hand the player another one; Invert Left/Right; Invert Up/Down; Stick Dead Zone; with a mouse only Mouse Speed |
| Buttons, or Keys with a keyboard | a list of every action and its button or key, six rows at a time; last All Buttons or All Keys (reset) |
| ScareScraper | Timer; Traps; Online Play; with Steam also Who Can Join and Join with a Code, or in a room Room Code and Invite Friends |
| Game | Volume; Health and Money; Hints from E. Gadd, once given; Quit to Desktop |

- Reset and Quit ask "Are You Sure?" in their own row; the second press within four seconds does it.

- Resolution, Upscaling, Upscaling quality, Frame rate and Frame generation are rows the user asked for or shaped (0006,
  0013, 0014, 0015, 0016) and keep that behaviour: only what the GPU runs is offered. Quality is said in words, without a height.
  Quality and Frame generation show only while Upscaling is on.
- Decided by the port instead of a row: HDR (on with an HDR display), wide picture, surround, language (the system's), button pictures, window size (dragged), vertical sync, console mode (docked), shadow resolution,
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
- 2026-12-22: the four pages work in the running game (blue look): values change and are kept in the ini files, and the game's
  Controls and Brightness pages are unchanged after them. Names and quality words follow the coordinator's review.
- 2026-12-22: Buttons/Keys and Game pages. On the Ally (hidden copy), both looks: every page, a button taken and
  kept in the ini, a key taken, the hints switch, Controls unchanged afterwards. What the rows do there: resolution 1.0 -> 1.2 made 41
  images again; 144 fps gave 67-90 instead of 60; volume 100% -> Muted took the peak from about 8000 to 0. In the red look
  the third entry's old name showed behind the new one (a second text over the first): fixed.
- 2026-12-22: Buttons and Keys are lists of six rows. On the Ally, both looks: the list scrolls and goes round, a key and a button
  change and their reset puts the file back as it was, Quit to Desktop closes the game, Controls is unchanged afterwards. The
  list's PC Settings row has a dark plate behind it in the look of blue plates. Still to see: the dead zone, which needs a real stick.
- 2026-12-22: the game's co-op dialog asks for the second controller itself ("Connect a second controller to play Co-op."), and its
  Co-op plate does nothing until there is one. On the Ally: a second player joined while it was open, the text changed back and
  co-op started.
- 2026-12-23: a Controllers page says which controller is Player 1's and Player 2's and gives them another. The port's list "press
  L + R", which came up whenever two pads were connected, is gone. The port's box "Connect controllers" is left where the game needs more
  controllers than there are outside that dialog: one lost during co-op, and the modes for more than two players.
- 2026-12-23: seven pages became five, since several held one row: the camera's rows are with the controllers, the volume is
  on Game. Upscaling stays a page: two more rows appear on it once it is on. On the Ally the second controller brings out
  Gooigi and moves him.
- 2026-12-23: the Guide opens ([0019](../issues/0019-guide-opens-nothing.md)): the game's own pages, with the Xbox buttons in them.
- 2026-12-23: the user accepted the Guide, but E. Gadd covered text on its FAQ page; the text now keeps clear of him.
- 2026-12-23: the shader screen of the first start and the box "Connect controllers" have the look of the Guide's pages. On the Ally:
  a first start from 0 to 97 % and into the game; a controller lost in co-op brought the screen up, its return went on with the
  game, B went on alone. The game has no screen for either moment ([game-menus](../game-menus.md)).
- 2026-12-23: the green panel is removed. Its options without a row are still read from the ini files.
- 2026-12-23: with that build (fork d6d1143) the five settings pages in both looks and the FAQ page were seen again on Fedora, and
  Fedora's install has it. The Ally went off the network before its turn; it still has bc1dd74.
- 2026-12-23: a ScareScraper page for the options that came with upstream's v0.4.3 ([0021](0021-release-as-own-version.md)); seen in both looks. A
  title says "(1/17)" only when some rows are out of sight. Online play itself was not tried.
- 2026-12-23: every button picture in the game's archives was looked up. One had been missed: the left stick held each of nine ways, with
  a Switch "L"; it is the Xbox stick now. Seen as the picture the game is given, not yet at its place in the game: not found
  in the first chapter (Case 01.03 to 01.10) nor on the way to a ghost in the gym. Seen there: the button over doors and over the dog's lesson.
- 0018 is intended: button positions stay the Switch's. Order: the prompts, then the Settings page, then 0019.

## Done when

Frames from the running game show the new menus and the Xbox buttons in every kind of place listed, and the
user accepts them.
