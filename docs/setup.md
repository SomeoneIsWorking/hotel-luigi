# Setup: build, install, shortcuts, measurement

`tools/hotel` owns how the pinned upstream becomes a playable install on each machine.

## Upstream

`upstream/` is the maintained fork [SomeoneIsWorking/hotel-luigi-recomp](https://github.com/SomeoneIsWorking/hotel-luigi-recomp) of [Zexyen/Hotel-Luigi](https://github.com/Zexyen/Hotel-Luigi) (GPL-3.0; remote `zexyen` in the submodule), a static recompilation of
Luigi's Mansion 3 1.4.0: `hlbuild` lifts the user's ARM64 `main` to C, compiles it and links it against a native
runtime (Vulkan 1.3, SDL3, FFmpeg). Its changes are commits on the fork, pinned by revision here; this repo copies none of its code.

Vetting before the first build (v0.2.27, `707f9dd`): all network use is the launcher's self-update (GitHub releases of
Zexyen/Hotel-Luigi, SHA-256 checked, off in a source build since it has no release version), `hlbuild runtimes`
(opt-in vendor upscaler downloads at pinned commits) and Discord presence (local socket). Keys are read in place and
never sent anywhere. Rust dependencies are 40 well-known crates locked by checksum; RmlUi is fetched at a pinned tag.
The only binaries are fonts, icons and two small test NSOs. Its `.claude/` and `.mcp.json` would enable a third-party
plugin and MCP server for an agent session opened inside `upstream/`; never start one there.

## Machines and paths

| `--host` | Build tree | Install | Dump and keys |
|---|---|---|---|
| `local` (Fedora) | `$HOTEL_GAMES_ROOT/hotel-luigi-build/upstream` | `$HOTEL_GAMES_ROOT/hotel-luigi` | `$HOTEL_ROM_ROOT/Switch/Luigi’s Mansion 3 [...]/`, `~/.local/share/eden/keys/prod.keys` |
| `ally` (the agents' account) | `~/agents/hotel-luigi/upstream`, built in `my-distrobox` through `~/agents/turn.py`; none kept there now | none | the player's, read in place |
| `ally-player` (the player's account) | none | `~/Games/hotel-luigi` | |

Fedora builds, and every update goes to both installs: `install --host local`, then `install --host ally-player` (both run the same
Fedora release). In the player's account only the install happens; openSU's command runs through `agent-quiet-run`. `install`
refuses while the game runs on that machine. A build on the Ally has not been made since its accounts were split (2026-12-23);
its queue, build box, dump and keys were checked.

Fedora's games live on its games drive, not in `/home`: every local command runs with
`HOTEL_ROM_ROOT=<drive>/ROM HOTEL_GAMES_ROOT=<drive>/Games`. Without `HOTEL_GAMES_ROOT` the install goes to
`~/Games` and the build tree to `build/upstream` in this repo. The build tree sits beside the install so the
install can hard-link to it.

Fedora has no system lld (installing it needs the user's sudo), so Fedora's own
`lld` and `lld-libs` packages, matching the installed clang, are unpacked without root into `~/.local/opt/lld`
(`dnf download lld-<ver> lld-libs-<ver>`, then `rpm2cpio <rpm> | cpio -idm` there); `build` puts them on PATH when present.
The install holds the runtime, launcher, `targets/` and `scripts/`, not build
intermediates; on Fedora it is hard-linked to the build tree. `config/`, `mods/` and saves (`build/userdata`) in an
existing install are never overwritten.

## Commands

```sh
uv run --frozen python -m tools.hotel build --from link --jobs 4   # after a runtime change; without --from everything
uv run --frozen python -m tools.hotel build --runtime              # only the runtime (seconds)
uv run --frozen python -m tools.hotel capture --help               # a hidden copy of the install to look at
uv run --frozen python -m tools.hotel install                      # Fedora's install + menu and Desktop shortcuts
uv run --frozen python -m tools.hotel install --host ally-player   # the Ally's install from the same build
uv run --frozen python -m tools.hotel import-save [--host ally-player]  # this machine's eden save into the install
uv run --frozen python -m tools.hotel perf --name <run> [--scenario save] [frame_rate=60 ...]
```

The fork carries the Xbox button art (`games/lm3/runtime/art/`), so it builds without this repo. `tools.hotel art` draws it again
from `port-assets` (beside this repo under `shared/`, or `PORT_ASSETS_DIR`) with ImageMagick, after a change there.

The build passes `CPATH=/usr/include/ffmpeg`: Fedora keeps the FFmpeg headers there and hlbuild looks for
`<libavformat/avformat.h>`.

Shortcuts start `build/hotel-luigi-game --play` (the launcher skipping its screens); the settings are in the
pause menu: Settings, PC Settings.
The game's files are read from the player's packages (XCI or NSP, update, key file) where they are; `targets/romfs/source.txt` in
the install names them. An install that still has the loose copy sets it aside as `targets/romfs.copy`. `packages compare` checks
every file against it, `packages bench` times both, and `packages drop-copy` deletes it, after a level has loaded from the packages.

On a machine with openSU (`~/.local/bin/opensu`), `install` also adds the menu entry to its library (`opensu games add`,
once: a re-run finds it listed, as openSU would add the same file twice), and removes an entry of ours whose
launcher moved: openSU lists only games added to it.

## Release

The fork's `scripts/release/release.py` (in `upstream/`; `--help`) builds both packages here, never on hosted runners:

```sh
upstream/scripts/release/release.py --work <drive>/Games/hotel-luigi-build/release --image-dir <repos>/shared/ubuntu-build-image
```

Linux gets an AppImage, Windows a zip cross-built in the same container. Both hold the launcher, the source and the compilers, and build
the game on the player's PC from the player's copy. Libraries are pinned by checksum in `scripts/release/archives.py`. Before a release
each package is unpacked, builds the game and plays from a copied save; the Windows one under Wine as a user with a non-ASCII name and
its own home. They are uploaded as a draft, downloaded again and tested from there; the draft is published when both pass. The name comes
from `runtime/product.h`, the version from `--version`.

There is no Mac package: upstream's needs Homebrew libraries on the player's Mac, which the release rules do not allow. It needs its
libraries bundled first.

## Measurement

`perf --scenario save` loads the imported save on a copy (title, Story, the file, Load), then plays from second 90 (`perf.PLAY`:
the left stick with the Poltergust, the flash and the burst); every frame over 1.5x the target frame time is logged with
its cause (`HL_HITCH`) and the summary gives p50, p99, p99.9, max and presents over 1.5x and 2x per minute (`frametimes`),
a full-size screenshot is taken every 10 s, and the game's RSS and GPU memory (DRM fdinfo) are sampled.

`perf` measures this machine's install. The runs on the Ally in `docs/performance.md` were made in the player's account, which is no
longer allowed; measuring there again needs a test copy in the agents' account, run through its queue ([0007](plans/0007-optimize-docked-ally.md)).

`perf` (scenario `new-game`) runs upstream's `scripts/playtest.sh` in the install: a hidden-window scripted run from the title screen
through the file select and opening cutscene into the hotel lobby (reached at about 210 s at any frame rate). It adds:

- `frame-time:` lines (the game's own, one per second: mean frame time and frames presented that second);
- `HL_PACESTAT=1`: the runtime's display-timing histogram (refreshes each frame stayed on screen, per 600 frames);
- `perf stat -e instructions:u` over the whole run (user-space instructions retired, per presented frame);
- a once-a-second sample of the game process's CPU time (% of one core), `gpu_busy_percent` and load1.

The lobby stretch (seconds 215 to the end) is the fixed gameplay stretch the numbers are taken over. Results land in
`scratch/perf/<run>/`.
