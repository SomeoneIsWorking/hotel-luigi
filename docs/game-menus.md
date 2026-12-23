# The port's menus

What the port adds to the game's screens and where. How the game's own screens work is in the decomp:
[2D scenes](../decomp/docs/notes/scenes-2d.md), [Settings, the co-op dialog and the Guide](../decomp/docs/notes/settings-and-dialogs.md),
with the names in `decomp/config/`.

## Rules for a page of the port

- A page holds three rows and the file has no fourth; a row cannot be copied within reason, since the file loader builds its parts, nodes, drawing
  and animations together.
- What the port changes in a key is put back when its page closes, or the game's own page opens with it.

## The port's pages: PC Settings

`games/lm3/runtime/port_pages.c` says what the pages hold; `settings_pages.c` shows them on the game's own Controls page.

- **The list** (`SettingsList_*`) has a third entry, a value row that the game gives E. Gadd's hints once they are
  given. It is always there now and opens the pages; the hints are a row of Game. The red look's
  entry has its name twice, one text over the other (plate +640 and +712).
- **The page** is the game's Controls page (`ControlsPage_*`). While the port's rows are on it, the port answers for them; the enter runs the
  game's refresh once first, which finds which pad's scene is on the page. The port's press runs after the game's.
- LB and RB turn the pages with the tabs the game uses for Luigi and Gooigi. The pad's picture is beside the tabs, its lines
  beside the title, the rows' rules after the first row.
- A page of more than three rows is a list: the chosen row is the game's first, the five around it are the labels of the pad's picture.
- In the look of blue plates the third entry had nothing behind it but the game; the line above it, stretched, is its plate.
- Three rows a page: options are grouped by topic, and one a player would not touch has no row.
- The options and their values are in `runtime/pcmenu.c` (`pcmenu_rows.h`); it writes the ini files.

## The co-op dialog

- Its answer opens the system's controller screen. `coop_dialog.c` (over `CoopDialog_*`) asks for the second controller
  before that, so the system's screen has nothing to ask there. With enough controllers it shows nothing anywhere.

## The Guide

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
