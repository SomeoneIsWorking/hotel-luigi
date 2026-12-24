"""Where commands run: this machine or an ssh host, and where hotel-luigi lives on each."""

from __future__ import annotations

import os
import re
import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
UPSTREAM = REPO / "upstream"
PRODUCT = "hotel-luigi"
DISPLAY_NAME = re.search(r'^#define PRODUCT_NAME "([^"]+)"', (UPSTREAM / "runtime" / "product.h").read_text(encoding="utf-8"), re.MULTILINE)[1]
# This machine's ROM folder (laid out <System>/<game>/); HOTEL_ROM_ROOT when it is not ROM in the home folder.
ROM_ROOT = os.environ.get("HOTEL_ROM_ROOT", "ROM")
# This machine's games folder: the install, and the build tree beside it (the install hard-links to the build tree,
# so both stay on one file system). HOTEL_GAMES_ROOT when it is not Games in the home folder.
GAMES_ROOT = os.environ.get("HOTEL_GAMES_ROOT")
GAME_DIR_NAME = "Luigi’s Mansion 3 [NSP + Update 1.4.0 + Multi Player Packs]"
BASE_NSP = "Luigi’s Mansion 3 [0100DCA0064A6000].nsp"
UPDATE_NSP = "Luigi’s Mansion 3 [0100DCA0064A6800][US][v327680][CR-13].nsp"

JOB_MB = 1500  # what a build holds at its peak, for the queue


@dataclass(frozen=True)
class Host:
    """An account on a machine: `ssh` is None for this one. Paths are home-relative unless absolute."""

    name: str
    ssh: str | None = None
    box: str | None = None  # the distrobox its builds run in
    work: str | None = None  # the build tree, a copy of upstream that hlbuild writes into; None: nothing is built there
    rom_dir: str = ""  # the user's packages, which the game is read from
    keys: str = ""  # the console keys, read in place
    install: str | None = None  # the player's install; None: the account has none
    queue: str = ""  # the command heavy work goes through, as shell words
    quiet: str = ""  # the command that runs a program without reaching the player's session, as a shell word

    def sh(self, path: str) -> str:
        """`path` as a bash word on the host."""
        return shlex.quote(path) if path.startswith("/") else '"$HOME"/' + shlex.quote(path)

    def run(self, script: str, *, in_box: bool = False, capture: bool = False, jobs: int = 0) -> str:
        """Run a bash script on the host (inside its distrobox when `in_box`, through its queue when `jobs` is the
        number of cores it uses); raises on failure."""
        cmd = script
        if in_box and self.box:
            cmd = f"distrobox enter {shlex.quote(self.box)} -- bash -c {shlex.quote(script)}"
        if jobs and self.queue:
            cmd = f"{self.queue} --jobs {jobs} --memory {JOB_MB} {PRODUCT} bash -c {shlex.quote(cmd)}"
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
    work=f"{GAMES_ROOT}/{PRODUCT}-build/upstream" if GAMES_ROOT else str(REPO / "build" / "upstream"),
    rom_dir=f"{ROM_ROOT}/Switch/{GAME_DIR_NAME}",
    keys=".local/share/eden/keys/prod.keys",
    install=f"{GAMES_ROOT}/{PRODUCT}" if GAMES_ROOT else "Games/" + PRODUCT,
)
# The agents' account; the player's files as its build box sees them.
ALLY_BOX_PLAYER = "/run/host/var/home/bazzite"
ALLY = Host(
    name="ally",
    ssh="ally",
    box="my-distrobox",
    work="agents/hotel-luigi/upstream",
    rom_dir=f"{ALLY_BOX_PLAYER}/ROM/Switch/{GAME_DIR_NAME}",
    keys=f"{ALLY_BOX_PLAYER}/.local/share/eden/keys/prod.keys",
    queue="python3 ~/agents/turn.py",
)
# The player's own account on the Ally: installs only.
ALLY_PLAYER = Host(
    name="ally-player",
    ssh="ally-player",
    rom_dir=f"ROM/Switch/{GAME_DIR_NAME}",
    keys=".local/share/eden/keys/prod.keys",
    install="Games/" + PRODUCT,
    quiet="agent-quiet-run",
)
HOSTS = {h.name: h for h in (LOCAL, ALLY, ALLY_PLAYER)}
BUILD_HOSTS = [h.name for h in HOSTS.values() if h.work]
INSTALL_HOSTS = [h.name for h in HOSTS.values() if h.install]
