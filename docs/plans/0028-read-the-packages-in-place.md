---
id: 0028
title: The game data is read from the player's packages, not from a copy
status: open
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
