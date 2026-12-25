---
id: 0021
title: Release the fork as its own version, listed on RecompLauncher
status: in-progress
created: 2026-12-22
---

# Release the fork as its own version, listed on RecompLauncher

Decided by the user on 2026-12-22 (relayed by the Fedora coordinator): the maintained fork is released as the user's own
version of the port and listed on RecompLauncher. Starts once the settings pages of [0017](0017-proper-menus-and-xbox-buttons.md)
are checked in the running game and the green panel is gone.

## Design

- **Name:** "Luigi's Mansion 3 Revamped" for now, chosen by the coordinator; the user may change it. It is defined in one
  place that the build, the packages and the texts read.
- **Licence:** the runtime is GPL-3.0, so the released build and all its source are offered under GPL-3.0 terms, and each
  release names the exact source revision. That source includes whatever this repo or `port-assets` puts into the build.
  This repo is marked MIT: how the two are combined is checked and stated correctly before the release. Known so far:
  the Xbox button art of `port-assets` (MIT), drawn by `tools/hotel/art.py` here (MIT). The fork carries it since 2026-12-22
  (`games/lm3/runtime/art/`, in its `NOTICE.md`), so it builds alone; before that it did not.
- **Credit:** Zexyen and every project in the fork's `NOTICE.md`; the release says what this version adds.
- **RecompLauncher:** the fork's `recomplauncher.json` is the start; its `repo` and name become the fork's. The launcher's rules
  are in the `port-release` skill. The coordinator submits it on the website once the release exists.
- No keys, game files, frame dumps or lifted code in the repo, the packages or the listing.
- The `release` and `port-release` skills are followed.

## Steps

1. **Upstream's v0.4.3 is merged first.** On 2026-12-23 the fork was 34 commits behind: graphics fixes, setup from a `.nup`
   without keys, graphics presets, HUD upscaling, DualSense rumble, ScareScraper options and online play over Steam or a LAN. The
   conflicts are mostly rows added to the panel the fork removed ([0017](0017-proper-menus-and-xbox-buttons.md)); their keys in the
   ini files keep working.
2. The new options a player would change get a place in the game's Settings, judged by the user like the others. Online play
   needs a page of its own (mode, who can join, invite, room code), since upstream has it only in that panel.
3. Name, licence, credits and `recomplauncher.json`.
4. Packages built here, not on hosted runners (`release` skill): Linux and Windows on the user's Linux machines, macOS on the
   Mac. Upstream builds all of them in `.github/workflows/release.yml`. The Windows one is tried under Wine.
5. The release, then the listing.

## Progress

- 2026-12-23: v0.4.3 is merged (steps 1 and 2; the user has not judged the ScareScraper page yet). Seen on Fedora: the story, the Guide, the
  Settings pages. Upstream's own tests of a LAN room, the timer and the depth pyramid pass. The first start after it prepares the
  shaders once more.
- Online play over Steam needs a real try by the user: a test here would start Steam on the user's account. Until then the
  release says it is untested in this version.
- In a room only for those invited, the code is copied to the clipboard when the room opens and a note says so: the game's Settings
  are likely out of reach in the waiting room (neither is checked in the game).

- 2026-12-23, steps 3 to 5: [v1.0.0](https://github.com/SomeoneIsWorking/hotel-luigi-recomp/releases/tag/v1.0.0) is released from fork `da64bba`
  with a Linux AppImage and a Windows zip, built by the fork's `scripts/release/` (`docs/setup.md`). The hosted workflows are
  gone from the fork. The name is defined once, in `runtime/product.h`.
- Licence: the fork and its packages are GPL-3.0 as a whole; the button art drawn from `port-assets` stays MIT and is named in
  `NOTICE.md`. This repo holds none of the port's code and stays MIT. The release names its source revision.
- Checked: each package built the game from the real copy and reached the story from a copied save, on Fedora and, for the
  Windows one, under Wine as a user named `Łukasz`.
- Not checked: Windows itself, the setup inside RecompLauncher, online play, two real pads (the user will try the last two).
- The listing was submitted by the coordinator on 2026-12-23 (submission 25732) with four pictures of v1.0.0; it is in review.
- 2026-12-23: [v1.0.1](https://github.com/SomeoneIsWorking/hotel-luigi-recomp/releases/tag/v1.0.1) from fork `fb44d89` ([0026](../issues/0026-texts-speak-of-the-console.md),
  [0027](../issues/0027-screampark-blend-missing-on-amd.md), the stick picture). Both packages, downloaded from the draft first, built the game,
  played the story and showed ScreamPark's player page, on Fedora and under Wine.
- 2026-12-25: [v1.1.0](https://github.com/SomeoneIsWorking/hotel-luigi-recomp/releases/tag/v1.1.0) from fork `72daf5d`: the game is read from the player's packages ([0028](0028-read-the-packages-in-place.md)).
- Game files may be copied to the Mac for testing (the user, 2026-12-23).
- Left: the listing's acceptance and one install through RecompLauncher; a Mac package (needs bundled libraries); the user's word on the
  name; Discord status, off until the user makes a Discord application for it.

## Done when

A release of the fork can be installed through RecompLauncher and plays from the player's own copy, with its source,
licence and credits in order.
