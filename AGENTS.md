# hotel-luigi

Luigi's Mansion 3 (Switch 1.4.0) from the static recompilation Hotel Luigi: this repo pins a maintained fork, builds and
installs it, measures it and keeps its records. General rules: the workspace `AGENTS.md`.

## Layout

- `upstream/`: submodule, the fork `SomeoneIsWorking/hotel-luigi-recomp` (GPL-3.0), branch `main`. All port code is
  a commit there, pinned here; none of it is copied into this MIT repo. Never start an agent session inside it: it
  carries third-party `.claude/` and `.mcp.json` settings.
  - `runtime/pcmenu.c`, `nvn_vk_pcmenu.c`: the options and what is drawn over the game. `runtime/nnpad_sdl.c`: pads.
  - In `games/lm3/runtime/`: `port_screens.c` the first start and too few controllers, `guide.c` and `webdoc.c` the Guide,
    `prompts.c` button art (with `runtime/prompt_art.h`), `game_shim_eh.c` host versions of game functions.
- `decomp/`: submodule, [luigis-mansion-3-decomp](https://github.com/SomeoneIsWorking/luigis-mansion-3-decomp) (MIT): names, structures and notes of the
  game. A finding about the game goes there first, then the pin moves here.
- `tools/hotel/`: the maintainer tool. `docs/setup.md`: machines, paths, commands. `docs/performance.md`: measurements.
- `scratch/`: run output. No game file, frame dump or lifted code is ever committed.

## Commands

On Fedora every command needs `HOTEL_ROM_ROOT=<games drive>/ROM HOTEL_GAMES_ROOT=<games drive>/Games`.

- `uv run --frozen python -m tools.hotel --help`: build, install, import-save, perf, capture.
- `tools.hotel capture start | press | frame | stop`: play a hidden, silent copy of the install and save its frames.
- Build: `tools.hotel build --host local` (after a runtime change `--from link`).

## Facts

- The build tree's `build/gen_eh/` is the whole game lifted to C: read guest functions there (`f_71xxxxxxxx`).
- `LM3_DEBUG=1` with `LM3_DEBUG_CMD=<file>`: the game's level menu, and commands to peek at the running game.
- The install's `config/`, `mods/` and `build/userdata/` are the player's; tools work on copies.
