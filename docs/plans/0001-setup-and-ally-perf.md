---
id: 0001
title: Set up hotel-luigi here and on the Ally, measure Ally performance
status: done
created: 2026-12-08
---

The user (2026-12-08, Fedora): "second is Luigi Mansion 3 recomp, I saw a video today that
hotel-luigi is mature enough to run the game with good performance, set it up on here and Ally,
test its performance on Ally".

Game files: `ROM/Switch/Luigi’s Mansion 3 [NSP + Update 1.4.0 + Multi Player Packs]/` on this machine's ROM drive
here, the same folder under `~/ROM/Switch/` on the Ally.

Elements:

1. Find hotel-luigi, read it (author, licence, build, needs), check it is not malware.
2. Pin it by revision (fork if we need changes).
3. Run it here and on the Ally; desktop and menu shortcuts on both, Steam shortcut on the Ally.
4. Measure on the Ally: frame rate and pacing over a fixed gameplay stretch, CPU/GPU load.

Progress (2026-12-08): all elements shown. Upstream Zexyen/Hotel-Luigi v0.2.27 vetted and pinned (`docs/setup.md`);
built on the Ally, installed there and on Fedora with shortcuts (Steam on the Ally); Ally numbers in
`docs/performance.md`.
