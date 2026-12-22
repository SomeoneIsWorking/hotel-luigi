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

To look at it: `LM3_DEBUG=1` starts in the level list and `LM3_DEBUG_CMD` takes `level <n>` (once a run; a second one crashes).
