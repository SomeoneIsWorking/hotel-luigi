# Project goals

## G001 — Luigi's Mansion 3 runs from the recompilation here and on the Ally

The user (2026-12-08, Fedora): "second is Luigi Mansion 3 recomp, I saw a video today that
hotel-luigi is mature enough to run the game with good performance, set it up on here and Ally,
test its performance on Ally".

Success conditions:

- hotel-luigi is pinned here by revision (submodule, or our fork if we need changes), checked for
  malware before it is built or run.
- It runs from the user's own dump (base 1.0.0 + update 1.4.0) on this machine and on the Ally.
- Desktop and menu shortcuts on both machines, and a Steam shortcut on the Ally.

Non-goals: changing the recompilation itself unless it needs a change to run.

## G002 — Measured performance on the Ally

Success conditions:

- Frame rate and frame pacing over a fixed stretch of gameplay on the Ally, plus CPU and GPU load,
  reported with how they were taken.
