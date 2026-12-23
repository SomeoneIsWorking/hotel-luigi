---
id: 0025
title: The port's game addresses come from the decomp's symbol map
status: planned
created: 2026-12-23
---

# The port's game addresses come from the decomp's symbol map

The last step of the decomp split ([0024](0024-decomp-repository.md)): no address of the game written by hand where the map has it.

## Design

- The port's code is in the fork, which has to build alone and merge upstream's changes. So the map is not read during the build: a tool here writes a
  header of constants into the fork from `decomp/config/`, the way `tools.hotel` writes the button art, and names the decomp's revision in it.
- The tool uses the shared generator other ports get, once there is one; none is written here for this game alone.
- Only the fork's own files take the constants. Upstream's files keep their addresses, or every merge would conflict.

## Order

1. `settings_pages.c`: 30 addresses, and the field offsets at its top.
2. `coop_dialog.c`, `ui_scene.h`, `controls_page.c`.
3. The parts of `game_shim_eh.c` that are the fork's.

Until then a new address goes into the map first, then into the code.
