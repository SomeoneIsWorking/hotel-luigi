# How the game's menus work

What the lifted code and a running copy show about the game's 2D screens; the port's own pages build on it.

- A screen is a scene from the game's files: groups, pictures and texts, each with keys (place, size, colour, picture or text
  hash at a time; `games/lm3/runtime/ui_scene.h` has the layout). It is read once and stays in memory. A page takes its parts from the keys when
  it opens (`0x7f8fb0`, one key a call), so a key changed before that shows, and one changed while the page is open does not.
- A menu is a class in the game's code, one function to enter each page and one to run it. It finds parts by the hash of
  their name and changes them:

| Function | Does |
|---|---|
| `0x803fc0` | finds a text part: scene, list of name hashes, handle to fill |
| `0x8041b0` | gives a found text part another text, by the text's hash |
| `0x7f7cf0` | plays a named animation of the scene |

- `0xa9510` enters a menu page: three such texts, their hashes taken from a table by the kind of menu. `0xa7c80` and `0xb5840`
  fill Settings > Controls.
- Every page exists in two looks: blue plates until Luigi has the Virtual Boo, the red screen after.
- Texts are a table of hash and place in one block of UTF-16.

## Rows of the port's own

- **The Settings pages share a base class** (`0xa7440` opens it). Four classes derive from it and replace the same functions:
  fill row n (`0xa9510`, table offset 256 from the class's first function), and the ones after it for its values, sounds and closing. A page of the port
  is another set of these functions; the table of one is at `0x710169bb78`.
- **A page holds three rows**, found by name and number; the file has no fourth.
- **A row can say anything.** A text part's data has the UTF-16 string at +88, the hash of a table text at +156 and the kind at +160
  (1 = that string, 3 = a string object several parts share). Tried in the running game: "R Stick Aim", three parts, was
  pointed at "Upscaling", and the page showed it in the game's own letters and glow when opened again.

## Parts while a page is open

- A part (24 bytes) has its kind in the low four bits of +0 (2 picture, 4 text, 5 group, 7 nested scene) and 0x40 for
  visible, the first child at +2 and the next sibling at +3 (times 24), its node at +8 and its current key at +16.
- After a change the node's +24 takes 1 (place and size), 0x10 (opacity) or 0x20 (shown or hidden), and +28 of it and every parent takes 0x80. Without
  that the change waits for the next opening.
- A key has its place at +16, its size at +40 and, of a picture, opacity at +64 and colour at +72; of a text, colour at +128, box at
  +144 and alignment at +162 (0x14 left, 0x15 centre, 0x16 right). A node has its scale on the screen at +56 and +76, its place there at +104 (of a text the corner of its box, not the point it is aligned to); the
  screen is 1600 x 900 with 0 in the middle.
- A row cannot be copied within reason: the file loader builds its parts, nodes, drawing and animations together.
- **Keys belong to the scene and outlive the page.** What the port changes is put back when its page closes, or the game's own
  page opens with it. A part has a key for chosen and one for not, each with its own text.
- Texts of kind 3 are readers of a string object (first reader at +16 of it, the next at +96 of the key). A part links
  itself when its scene loads; a part without a node must not be linked, or the next change of the string crashes.

## The port's pages: PC Settings

`games/lm3/runtime/port_pages.c` says what the pages hold; `settings_pages.c` shows them on the game's own Controls page.

- **The list** (base `0x1629e0`, four classes) has a third entry, a value row that the game gives E. Gadd's hints once they are
  given. It is always there now and opens the pages; the hints are a row of Game. The red look's
  entry has its name twice, one text over the other (plate +640 and +712).
- **The page** (singleton at `0x19d0c30`): `0xa4a20` enters, `0xa4be0` runs, `0xa4ef0` moves, `0xa5480` refreshes, `0xa49d0`
  closes. While the port's rows are on it, the port answers for them; the enter runs the game's refresh once first, which
  finds which pad's scene is on the page.
- A press on a row reaches the page as event 4 (`0xa5160`); the port's press runs after the game's.
- LB and RB turn the pages with the tabs the game uses for Luigi and Gooigi. The pad's picture is beside the tabs, its lines
  beside the title, the rows' rules after the first row.
- A page of more than three rows is a list: the chosen row is the game's first, the five around it are the labels of the pad's picture.
- In the look of blue plates the third entry had nothing behind it but the game; the line above it, stretched, is its plate.
- Three rows a page: options are grouped by topic, and one a player would not touch has no row.
- The options and their values are in `runtime/pcmenu.c` (`pcmenu_rows.h`); it writes the ini files.

## The co-op dialog

- `0xa38a0` opens it (object at `0x19d0c00`, its two texts at +352 and +424), `0xa19c0` runs it each frame (state at +1112: 1 opening,
  4 closing, 0 closed), `0xa1df0` takes a press (4) with the plate's name; the Co-op plate's is at +1564.
- Its answer opens the system's controller screen (`0x690ab0`, on a thread of its own). `coop_dialog.c` asks for the second
  controller before that, so the system's screen has nothing to ask there. With enough controllers it shows nothing anywhere.

## The Guide

- The game starts the console's web browser on a document of its package (`web_ShowOfflineHtmlPage`):
  `htmlcontents.htdocs/html/<language>/index.html?ctrl=<n>&flags=<10 bits>`, or `tower.html` from the ScareScraper. The bits, lowest first, are
  what the player has met: the owner, King Boo, the vacuum, the Dark-Light, E. Gadd, the plunger, Gooigi, the ScareScraper, the shop, the TV.
- `hlbuild guide` unpacks the document to `targets/guide`, with the update's changes (six of its videos); setup does it. It is a
  game file: never in git or a release.
- `webdoc.c` lays out and paints the pages (the HTML and CSS they use, WOFF, WebP) and `guide.c` does what their scripts do.
  Its picture covers the held game (`pcmenu_cover_*`). Only what moved is painted again; large shapes are
  shared between six threads.
- Buttons on the pages come from `prompts_picture`, so they follow the style in use. The pictures of buttons being pressed are
  files on the console (`PRESS` lists them) and are drawn anew.
- On the FAQ page the text has a wider margin than on the console, where E. Gadd covers parts of it.
- A press is kept until the page takes it: the pad has a thread of its own, since a video's start can take longer than a press.

## The port's own screens

- Two moments have no screen of the game: the first start, when shaders are prepared before the game has loaded anything, and too few
  controllers, which can happen anywhere. `port_screens.c` shows pages of the port's own (`screens/`) with the Guide's painter, style
  sheets, pictures and fonts. Without the Guide's document they are plain, in the port's font.
- `controllers_screen` answers the game's call for the system's controller screen (`nnhid.c`): a frame for each
  player with a controller or a keyboard in it, B gives up.
- To see the first start again: `HL_VK_CACHE=<empty folder>`.

To look at it: `LM3_DEBUG=1` starts in the level list and `LM3_DEBUG_CMD` takes `level <n>` (once a run; a second one crashes).
