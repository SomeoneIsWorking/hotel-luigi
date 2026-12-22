---
id: 0021
title: Release the fork as its own version, listed on RecompLauncher
status: planned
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
  `tools/hotel/art.py` here (MIT) makes `gen/xbox_art` from `port-assets` (MIT), and the fork only builds it in when it is there. A
  build from the fork alone has no Xbox art, so the art or its generator has to be part of the released source.
- **Credit:** Zexyen and every project in the fork's `NOTICE.md`; the release says what this version adds.
- **RecompLauncher:** the fork's `recomplauncher.json` is the start; its `repo` and name become the fork's. The launcher's rules
  are in the `port-release` skill. The coordinator submits it on the website once the release exists.
- No keys, game files, frame dumps or lifted code in the repo, the packages or the listing.
- The `release` and `port-release` skills are followed.

## Done when

A release of the fork can be installed through RecompLauncher and plays from the player's own copy, with its source,
licence and credits in order.
