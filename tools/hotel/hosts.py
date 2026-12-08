"""Where commands run: this machine or an ssh host, and where hotel-luigi lives on each."""

from __future__ import annotations

import os
import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
UPSTREAM = REPO / "upstream"
PRODUCT = "hotel-luigi"
DISPLAY_NAME = "Luigi's Mansion 3 (Hotel Luigi)"
# This machine's ROM folder (laid out <System>/<game>/); HOTEL_ROM_ROOT when it is not ROM in the home folder.
ROM_ROOT = os.environ.get("HOTEL_ROM_ROOT", "ROM")
GAME_DIR_NAME = "Luigi’s Mansion 3 [NSP + Update 1.4.0 + Multi Player Packs]"
BASE_NSP = "Luigi’s Mansion 3 [0100DCA0064A6000].nsp"
UPDATE_NSP = "Luigi’s Mansion 3 [0100DCA0064A6800][US][v327680][CR-13].nsp"


@dataclass(frozen=True)
class Host:
    """A machine: `ssh` is None for this one. `box` names the distrobox its builds run in, if any."""

    name: str
    ssh: str | None
    box: str | None
    work: str  # the build tree, a copy of upstream that hlbuild writes into; home-relative unless absolute
    rom_dir: str  # the user's Switch dump folder, home-relative unless absolute
    keys: str  # the console keys hlbuild reads in place, home-relative

    install = "Games/" + PRODUCT

    def sh(self, path: str) -> str:
        """`path` as a bash word on the host."""
        return shlex.quote(path) if path.startswith("/") else '"$HOME"/' + shlex.quote(path)

    def run(self, script: str, *, in_box: bool = False, capture: bool = False) -> str:
        """Run a bash script on the host (inside its distrobox when `in_box`); raises on failure."""
        cmd = script
        if in_box and self.box:
            cmd = f"distrobox enter {shlex.quote(self.box)} -- bash -c {shlex.quote(script)}"
        argv = ["bash", "-c", cmd] if self.ssh is None else ["ssh", self.ssh, cmd]
        done = subprocess.run(argv, check=True, text=True, capture_output=capture)
        return done.stdout if capture else ""

    def rsync_target(self, path: str) -> str:
        """`path` as an rsync argument: rsync reads a remote relative path from the remote home."""
        if self.ssh is not None:
            return f"{self.ssh}:{path}"
        return path if path.startswith("/") else str(Path.home() / path)


LOCAL = Host(
    name="local",
    ssh=None,
    box=None,
    work=str(REPO / "build" / "upstream"),
    rom_dir=f"{ROM_ROOT}/Switch/{GAME_DIR_NAME}",
    keys=".local/share/eden/keys/prod.keys",
)
ALLY = Host(
    name="ally",
    ssh="ally",
    box="my-distrobox",
    work="agents/hotel-luigi/upstream",
    rom_dir="ROM/Switch/" + GAME_DIR_NAME,
    keys=".local/share/eden/keys/prod.keys",
)
HOSTS = {h.name: h for h in (LOCAL, ALLY)}
