---
id: 0011
title: Sparks of Hope through the hotel-luigi recompilation (deferred by the user, not started)
status: planned
created: 2026-12-08
---

The user (2026-12-08, Fedora): "Can we apply the same recomp thing to Sparks of Hope?", then, after the scope below:
"Nevermind then, maybe after my other projects". Deferred by the user; nothing started.

## Scope estimate (2026-12-08)

- A new port, not a setting: a new `games/<title>` layer beside upstream's `games/lm3`, on the same lifter
  (`hlbuild`, game-neutral ARM64 to C) and runtime (NVN on Vulkan, nn:: services, threads).
- A much heavier engine (Ubisoft's Snowdrop): expect runtime gaps only this title hits (NVN features, threading,
  middleware, services), each found and fixed by running it; then its own performance work.
- Weeks of work, no guarantee of playable. No existing recompilation of it (GitHub search, and none among the
  upstream author's repositories).
- First step when started: a feasibility check of about an hour, lifting and compiling its `main` with nothing
  title-specific, to see how much goes through cleanly.

## The user's dump

Mario + Rabbids Sparks of Hope (World): the cartridge XCI, update v1.6.2225577 (v393216) and the DLC NSPs, in
`Switch/Mario + Rabbids - Sparks of Hope (World) (En,Fr,De,Es,It,Nl,Pt,Ru)/` under the ROM drive here
(`$HOTEL_ROM_ROOT`) and under `ROM/` in the home folder on the Ally. Game data never enters git.
