---
id: 0003
title: Import the user's save, try 60 fps and test for stutters
status: done
created: 2026-12-08
---

The user (2026-12-08, Fedora): "You can import my save and try 60fps and test for stutters".

Elements:

1. Find the user's Luigi's Mansion 3 save (title 0100DCA0064A6000) and import it into the hotel-luigi installs.
2. Run at `frame_rate = 60` from that save, past the lobby.
3. Test for stutters: per-frame hitches over a fixed stretch, not per-second averages.

The user (2026-12-08, Fedora), same session: "Also test visuals on Fedora".

4. Check the picture on Fedora against what the game should show (rendering defects), from the imported save.

Progress (2026-12-08):

- 1 done: `tools.hotel import-save --host local|ally` copies the newest eden save (GAME 1, 10 h 59 min, 2026-08-16)
  into each install's `build/userdata/save`; the game loads it.
- 4 done on Fedora: `perf --host local --scenario save frame_rate=60` screenshots in the basement sewer show correct
  lighting, water reflections, steam and HUD at full size; no missing or corrupt surfaces seen.
- 2/3 on the Ally: the first attempt was void. Stopped (SIGSTOP) z3d runs of another project held ~8 GB of GPU
  memory, the game thrashed and the kernel OOM-killed plasmashell and another app. To rerun with no other GPU app alive.
- 2/3 done on the Ally after the other project's runs ended: 60 fps holds 43 fps median walking, 2 frames over 50 ms
  in 148 s; 30 fps steady with 9 hitches of 50-72 ms ([0004](../issues/0004-ally-30fps-sleepthread-hitches.md)).
  Numbers in `docs/performance.md`.
