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
- **More rows are copies of a row.** `0x7fb450` works out the places of a tree of parts, and `0x95a4f0` then draws a plain list of
  drawable parts (scene + 16), each with its own matrix and colour. A copy of a row's parts in that list draws like the row
  itself. A copy needs its own text parts, as a text's letters are kept per part. Read in the code, not tried yet.
- **A row can say anything.** A text part's data has the UTF-16 string at +88, the hash of a table text at +156 and the kind at +160
  (1 = that string, 3 = a string object several parts share). Tried in the running game: "R Stick Aim", three parts, was
  pointed at "Upscaling", and the page showed it in the game's own letters and glow when opened again.

To look at it: `LM3_DEBUG=1` starts in the level list and `LM3_DEBUG_CMD` takes `level <n>` (once a run; a second one crashes).
