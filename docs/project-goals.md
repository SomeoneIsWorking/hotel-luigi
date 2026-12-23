# Project goals

## G001 — Luigi's Mansion 3 runs from the recompilation here and on the Ally

The user (2026-12-08, Fedora): "second is Luigi Mansion 3 recomp, I saw a video today that
hotel-luigi is mature enough to run the game with good performance, set it up on here and Ally,
test its performance on Ally".

Success conditions:

- hotel-luigi is pinned here by revision (submodule, or our fork if we need changes), checked for
  malware before it is built or run.
- It runs from the user's own dump (base 1.0.0 + update 1.4.0) on this machine and on the Ally.
- Desktop and menu shortcuts on both machines (no Steam shortcut: the user, 2026-12-08, "Forget about Steam").

Non-goals: changing the recompilation itself unless it needs a change to run.

## G002 — Measured performance on the Ally

Success conditions:

- Frame rate and frame pacing over a fixed stretch of gameplay on the Ally, plus CPU and GPU load,
  reported with how they were taken.

## G003 — Plays smoothly on this PC

The user (2026-12-08, Fedora): "Primary target is this PC btw", after "If it runs fine, no stutters and such then you
can leave it" about the docked 60 fps work.

Success conditions:

- On this PC (Fedora, RX 6700 XT), docked 1920x1080 at 60 fps from the player's save while playing: no stutters in
  the per-present measurement (presents over 2x the target, and over 50 ms, outside loading screens), repeated runs.
- Performance work is judged here first; the Ally is a second target.

Non-goals: optimization beyond that once play is smooth here.

## G004 — The improved version is there for other players

Decided by the user on 2026-12-22: the maintained fork is released as its own version of the port ([0021](plans/0021-release-as-own-version.md)).

Success conditions:

- Anyone with their own copy of the game can install it, from its GitHub release or through RecompLauncher, and play.
- Licence, source and credits are in order; nothing of the game is in the repositories or the packages.
