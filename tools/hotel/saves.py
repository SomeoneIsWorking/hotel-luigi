"""Imports the player's Luigi's Mansion 3 save from eden on this machine into a host's install (build/userdata/save,
the folder the game reads and writes). The game keeps a save as the same flat folder of files eden does."""

from __future__ import annotations

import subprocess
from pathlib import Path

from .hosts import Host

TITLE_ID = "0100DCA0064A6000"
EDEN_SAVES = Path.home() / ".local/share/eden/nand/user/save/0000000000000000"


def eden_save() -> Path:
    """The newest eden save folder of the title on this machine (one per eden user)."""
    found = sorted(EDEN_SAVES.glob(f"*/{TITLE_ID}"), key=lambda p: max(f.stat().st_mtime for f in p.iterdir()))
    if not found:
        raise SystemExit(f"import-save: no eden save of {TITLE_ID} under {EDEN_SAVES}")
    return found[-1]


def import_save(host: Host) -> None:
    """Copy the save in; an existing hotel-luigi save is kept beside it as save.before-import-<time>."""
    src = eden_save()
    save = host.sh(f"{host.install}/build/userdata/save")
    host.run(f"set -e; s={save}; mkdir -p \"$s\"\n"
             "if [ -n \"$(ls -A \"$s\")\" ]; then mv \"$s\" \"$s.before-import-$(date +%Y%m%d-%H%M%S)\"; mkdir \"$s\"; fi")
    subprocess.run(["rsync", "-a", f"{src}/", host.rsync_target(f"{host.install}/build/userdata/save") + "/"], check=True)
    print(f"imported {src} -> {host.name}:{host.install}/build/userdata/save")
