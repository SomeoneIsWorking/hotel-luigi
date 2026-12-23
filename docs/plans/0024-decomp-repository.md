---
id: 0024
title: A decomp repository for Luigi's Mansion 3
status: planned
created: 2026-12-23
---

# A decomp repository for Luigi's Mansion 3

The user asked on 2026-12-23 (Fedora, relayed by the coordinator) which ports have no decomp repository and wants that work
to move. This game has none: what is known about it sits in the port's code. The rule is the skill `decomp-split`.

## Design

- Prior art first: any decomp, symbol map or notes for the exact build (1.4.0). If there is one, it is forked instead.
- Otherwise a new `luigis-mansion-3-decomp`, MIT, public after the `go-public` audit:
  - a symbol map of the game functions and structures the fork uses: the Guide, button prompts, co-op dialog, settings pages, and
    those in `game_shim_eh.c`;
  - short notes on how those parts of the game work, the RE frontier, prior art, and progress in the README.
- Nothing of the C the build lifts from the game goes in: it is derived from the game.
- Pinned by this repo, not by the fork, so merging upstream stays easy. Where Hotel Luigi names an address already, its name stays.

## Order

After the button pictures still missing in [0017](0017-proper-menus-and-xbox-buttons.md), before the Mac package of
[0021](0021-release-as-own-version.md).
