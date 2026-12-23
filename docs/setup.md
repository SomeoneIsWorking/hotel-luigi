# Setup: build, install, shortcuts, measurement

`tools/hotel` owns how the pinned upstream becomes a playable install on each machine.

## Upstream

`upstream/` is our fork [SomeoneIsWorking/hotel-luigi-recomp](https://github.com/SomeoneIsWorking/hotel-luigi-recomp) of [Zexyen/Hotel-Luigi](https://github.com/Zexyen/Hotel-Luigi) (GPL-3.0; remote `zexyen` in the submodule), a static recompilation of
Luigi's Mansion 3 1.4.0: `hlbuild` lifts the user's ARM64 `main` to C, compiles it and links it against a native
runtime (Vulkan 1.3, SDL3, FFmpeg). Our changes are commits on the fork, pinned by revision here; this repo copies none of its code.

Vetting before the first build (v0.2.27, `707f9dd`): all network use is the launcher's self-update (GitHub releases of
Zexyen/Hotel-Luigi, SHA-256 checked, off in a source build since it has no release version), `hlbuild runtimes`
(opt-in vendor upscaler downloads at pinned commits) and Discord presence (local socket). Keys are read in place and
never sent anywhere. Rust dependencies are 40 well-known crates locked by checksum; RmlUi is fetched at a pinned tag.
The only binaries are fonts, icons and two small test NSOs. Its `.claude/` and `.mcp.json` would enable a third-party
plugin and MCP server for an agent session opened inside `upstream/`; never start one there.

## Machines and paths

| | Build tree | Install | Dump | Keys |
|---|---|---|---|---|
| Ally (`ssh ally`) | `~/agents/hotel-luigi/upstream` (built in `my-distrobox`) | `~/Games/hotel-luigi` | `~/ROM/Switch/Luigi’s Mansion 3 [...]/` | `~/.local/share/eden/keys/prod.keys` |
| Fedora | `$HOTEL_GAMES_ROOT/hotel-luigi-build/upstream` (`build --host local`, when the Ally is off) | `$HOTEL_GAMES_ROOT/hotel-luigi` | `$HOTEL_ROM_ROOT/Switch/Luigi’s Mansion 3 [...]/` (this machine's ROM drive) | same |

Builds run on the Ally; Fedora's install is copied from the Ally's build tree (same Fedora release and libraries).
Fedora's games live on its games drive, not in `/home` (the user's word, 2026-12-11): every local command runs
with `HOTEL_ROM_ROOT=<drive>/ROM HOTEL_GAMES_ROOT=<drive>/Games`, `<drive>` being that games drive. Without `HOTEL_GAMES_ROOT` the install goes to
`~/Games` and the build tree to `build/upstream` in this repo. The build tree sits beside the install so the
install can hard-link to it. When the Ally is off, Fedora builds itself (`build --host local`, then
`install --host local --from local`). The other way, `install --host ally --from local` puts Fedora's build on the
Ally without a compile there (both run the same Fedora release). Every update covers both machines. Fedora has no system lld (installing it needs the user's sudo), so Fedora's own
`lld` and `lld-libs` packages, matching the installed clang, are unpacked without root into `~/.local/opt/lld`
(`dnf download lld-<ver> lld-libs-<ver>`, then `rpm2cpio <rpm> | cpio -idm` there); `build` puts them on PATH when present.
Otherwise this machine never compiles the game. The install holds the runtime, launcher, `targets/` and `scripts/`, not build
intermediates; on the Ally it is hard-linked to the build tree. `config/`, `mods/` and saves (`build/userdata`) in an
existing install are never overwritten.

## Commands

```sh
uv run --frozen python -m tools.hotel build                        # build on the Ally
uv run --frozen python -m tools.hotel build --host local --runtime  # only the runtime (seconds); --jobs N limits it
uv run --frozen python -m tools.hotel capture --help                # a hidden copy of the install to look at
uv run --frozen python -m tools.hotel install                      # Ally install + menu and Desktop shortcuts
uv run --frozen python -m tools.hotel install --host local         # Fedora install from the Ally's build + shortcuts
uv run --frozen python -m tools.hotel install --host ally --from local  # Ally install from this machine's build
uv run --frozen python -m tools.hotel import-save [--host local]   # this machine's eden save into the install
uv run --frozen python -m tools.hotel perf --name <run> [--scenario save] [frame_rate=60 ...]
```

The fork carries the Xbox button art (`games/lm3/runtime/art/`), so it builds without this repo. `tools.hotel art` draws it again
from `port-assets` (beside this repo under `shared/`, or `PORT_ASSETS_DIR`) with ImageMagick, after a change there.

The build passes `CPATH=/usr/include/ffmpeg`: Fedora keeps the FFmpeg headers there and hlbuild looks for
`<libavformat/avformat.h>`.

Shortcuts start `build/hotel-luigi-game --play` (the launcher skipping its screens); the settings are in the
pause menu: Settings, PC Settings.
On a machine with openSU (`~/.local/bin/opensu`), `install` also adds the menu entry to its library (`opensu games add`,
once: a re-run finds it listed, as openSU would add the same file twice), and removes an entry of ours whose
launcher moved: openSU lists only games added to it.

## Measurement

`perf --scenario save` loads the imported save on a copy (title, Story, the file, Load), then plays from second 90 (`perf.PLAY`:
the left stick with the Poltergust, the flash and the burst); every frame over 1.5x the target frame time is logged with
its cause (`HL_HITCH`) and the summary gives p50, p99, p99.9, max and presents over 1.5x and 2x per minute (`frametimes`),
a full-size screenshot is taken every 10 s, and the game's RSS and GPU memory (DRM fdinfo) are sampled.

`perf` (scenario `new-game`) runs upstream's `scripts/playtest.sh` in the install: a hidden-window scripted run from the title screen
through the file select and opening cutscene into the hotel lobby (reached at about 210 s at any frame rate). It adds:

- `frame-time:` lines (the game's own, one per second: mean frame time and frames presented that second);
- `HL_PACESTAT=1`: the runtime's display-timing histogram (refreshes each frame stayed on screen, per 600 frames);
- `perf stat -e instructions:u` over the whole run (user-space instructions retired, per presented frame);
- a once-a-second sample of the game process's CPU time (% of one core), `gpu_busy_percent` and load1.

The lobby stretch (seconds 215 to the end) is the fixed gameplay stretch the numbers are taken over. Results land in
`scratch/perf/<run>/`.
