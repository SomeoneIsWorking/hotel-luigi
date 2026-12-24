# Project state

Current focus: S019 and S020, the plan [0017](plans/0017-proper-menus-and-xbox-buttons.md) (ahead of S012, which waits on the user's own play test on this PC).

| ID | Capability | State | Evidence / dependency | Goals |
|----|------------|-------|-----------------------|-------|
| S001 | hotel-luigi located, vetted and pinned | verified | `upstream/` at v0.2.27 `707f9dd`; vetting in `docs/setup.md` | G001 |
| S002 | Runs on Fedora from the user's dump | verified | `tools.hotel perf --host local --name fedora`: title, cutscene, hotel (copied from the Ally's build) | G001 |
| S003 | Runs on the Ally from the user's dump | verified | `tools.hotel perf --name ally-30fps`: title, cutscene, lobby | G001 |
| S004 | Desktop and menu shortcuts on Fedora | verified | `tools.hotel install --host local` | G001 |
| S005 | Desktop and menu shortcuts on the Ally | verified | `tools.hotel install`: the Ally install runs the pinned fork `801860f` (2026-12-09); menu and Desktop entries present (no Steam shortcut by the user's word, 2026-12-08); config and save kept | G001 |
| S006 | Ally frame rate, pacing and CPU/GPU load measured | partial | lobby and the player's save (Sewer C, walking) at 30 and 60 fps, one run each (`docs/performance.md`); no ghost fight or room change, no run-to-run spread | G002 |
| S008 | Player's save imported (both machines) | verified | `tools.hotel import-save`; GAME 1 loads in Sewer C | G001 |
| S009 | Visuals on Fedora | verified | `perf --host local --scenario save` screenshots: lighting, reflections, HUD correct | G001 |
| S007 | 60 fps on the Ally | partial | docked 60 held walking from the save on a quiet Ally (60 median, no frame over 50 ms; [0002](issues/0002-ally-60fps-gpu-bound.md)); one run, lobby not re-measured | G002 |
| S010 | FSR 3.1 frame generation on Linux | partial | generated pictures between real frames on this PC (fork `8a4c511`); Ally not shown ([0006](plans/0006-native-fsr-frame-generation.md)) | G003 |
| S011 | Docked mode cheaper on the Ally | missing | [0007](plans/0007-optimize-docked-ally.md) | G002 |
| S012 | Smooth docked 60 while playing on this PC | partial | 60 held, p99.9 26 ms, 1-2 presents over 2x per minute at fixed play moments (`docs/performance.md`; [0010](issues/0010-main-thread-off-cpu-hitches.md)) | G003 |
| S013 | Listed in Painted Wall on both machines | verified | `install` adds the menu entry (`paintedwall games add`): own:19 here, own:2 on the Ally, runs `hotel-luigi-game --play`; search "Luigi" lists it beside the eden ROM | G001 |
| S014 | Upscaler list offers only what the device can run | verified | [0012](issues/0012-upscaler-options-not-filtered-by-device.md) | G003 |
| S015 | Frame rate changes apply without a restart | verified | 30 -> 60 mid-play on this PC, fork `514640f`; 60 -> 30 not shown ([0013](plans/0013-frame-rate-applies-live.md)) | G003 |
| S016 | Upscaler provider and preset are separate settings | verified | panel rows on this PC, FSR 3.1 at the chosen preset, fork `4e4e3ca` ([0014](plans/0014-upscaler-provider-and-preset.md)) | G003 |
| S017 | Resolution row is the output; the preset shows its render height | verified | panel on this PC ([0015](plans/0015-output-resolution-then-upscaling.md)) | G003 |
| S018 | Resolution can match the display | verified | 1800p window on this PC, fork `801860f`; a live resize not shown ([0016](plans/0016-resolution-match-display.md)) | G003 |
| S019 | The port's options are part of the game's own menus | partial | PC Settings in the game's Settings, both looks; co-op's dialog asks for the second controller; the Guide opens; the green panel is gone; a lost controller and the shader screen have the Guide's look; the user has not judged those two ([0017](plans/0017-proper-menus-and-xbox-buttons.md)) | G003 |
| S020 | Xbox buttons everywhere the game shows a button | partial | the shared `port-assets` buttons, seen in hint bars, dialogs, the map bar, a room prompt, the Controls page, the co-op dialog, ZL + ZR and the button models; not seen in their place yet: the stick held each way, the ring while pulling a ghost ([0017](plans/0017-proper-menus-and-xbox-buttons.md), [0020](issues/0020-controller-picture-looked-bad.md)) | G003 |
| S021 | Released as its own version for Linux and Windows | partial | [v1.0.0](https://github.com/SomeoneIsWorking/hotel-luigi-recomp/releases/tag/v1.0.0), both packages built the game and played it (Windows under Wine); the RecompLauncher listing is in review; no Mac package, not tried on Windows ([0021](plans/0021-release-as-own-version.md)) | G004 |
| S022 | What is known about the game is in a decomp repository | verified | `decomp/`: symbol map, structures, notes ([0024](plans/0024-decomp-repository.md)); the code still writes addresses by hand ([0025](plans/0025-addresses-from-the-decomp-symbol-map.md)) | G004 |
| S023 | ScreamPark is playable | partial | its menu pages draw right on the Ally ([0027](issues/0027-screampark-blend-missing-on-amd.md)); a match not shown: it needs two controllers | G001 |
| S024 | The game is read from the player's packages, no second copy | partial | the Ally's install loaded a level from the packages and its copy is gone; the PC's install and a release to do ([0028](plans/0028-read-the-packages-in-place.md)) | G003 |

## Comparison baseline

Luigi's Mansion 3 on the Nintendo Switch (and in a Switch emulator): 30 fps, 720p docked.
