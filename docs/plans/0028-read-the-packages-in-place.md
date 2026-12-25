---
id: 0028
title: The game data is read from the player's packages, not from a copy
status: done
created: 2026-12-24
---

# The game data is read from the player's packages, not from a copy

The user asked on 2026-12-24 (Fedora, about the full drive on the Ally, relayed by the coordinator): the recompiled ports read
the original game files where they are; the packages stay, and the installed copy is deleted once the port has loaded a level
from them. Rule: skill `first-run-setup`, "Read the game file in place".

## Design

- One reader for Switch packages in C, MIT, in a repository of its own, used by this port and by the Tears of the Kingdom
  install: XCI and NSP, the player's key file, NCA sections, the update's patch tables, the RomFS file table. Reads are
  positional and safe from several threads.
- `runtime/nnfs.c` opens a game file in the packages when no mod gives it; `nnfsdir.c` lists the packages' folders under
  the mods' ones. A mod's file still replaces the game's.
- Setup asks where the packages and the key file are, remembers the paths, checks the data and writes no `targets/romfs`.
  What setup makes (translated code, `exefs`, the Guide) stays.
- A missing or moved package brings the setup screen back and names the file.
- An extracted dump or a `.nup` holds no packages to read: a folder is read where it is.

## Proof

- A program that opens the packages through the shipping reader and compares every file with the extracted copy.
- Speed against the loose files on the same drive: random small reads and streaming, decryption included.
- The product once: started, a level loaded from the packages. Then the copy goes, on each machine by itself.

## Progress

- Reader: [switch-package-reader](https://github.com/SomeoneIsWorking/switch-package-reader) (MIT), pinned by the fork at
  `runtime/third_party/switch-package-reader`. The fork's `runtime/rom_source.c` opens it from `targets/romfs/source.txt`.
- Fedora, 2026-12-24: every file of the packages equals the extracted copy (239 files, 0 different).
- Fedora, 2026-12-25: a test copy with only the packages reached the title, loaded the save (Sewer C) and walked there; the only
  game files it held open were the two NSPs. A mod that replaces one file was listed as active.
- Ally, 2026-12-25: 239 files, 0 different; the player's install, run hidden from the agents' account, loaded the save (Sewer C)
  at 60 fps with only the two NSPs open. Its copy is deleted (7.1 GB).
- Speed, MiB/s, copy and packages: Ally 4 KiB random 26.9 / 23.8, 64 KiB random 168 / 158 (four threads 451 / 320), streaming
  1478 / 1351; Fedora, busy, 4 KiB random 5.7 / 13.9, 64 KiB random 50.6 / 59.7, streaming 224 / 177.
- Fedora, 2026-12-25: the player's install loaded the save (Sewer C) with only the two NSPs open; its copy is deleted (7.1 GB).
- 2026-12-25: released as [v1.1.0](https://github.com/SomeoneIsWorking/hotel-luigi-recomp/releases/tag/v1.1.0) from fork `72daf5d`. Both packages, downloaded from the draft first, built the game from
  the packages and played the story, on Fedora and under Wine.
