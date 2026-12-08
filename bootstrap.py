"""Starts Luigi's Mansion 3 (hotel-luigi) on this machine: the installed build in Games/hotel-luigi in the home folder.

Without an install it builds here from the user's dump and installs it first. Arguments go to the game's launcher."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))

from hotel import build, install  # noqa: E402
from hotel.hosts import LOCAL  # noqa: E402


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("launcher_args", nargs="*", help="passed to hotel-luigi-game (default: --play)")
    a = p.parse_args()
    game = Path.home() / LOCAL.install / install.LAUNCHER
    if not game.exists():
        build.build(LOCAL)
        install.install(LOCAL, LOCAL)
    os.chdir(game.parent.parent)
    os.execv(game, [str(game), *(a.launcher_args or ["--play"])])


if __name__ == "__main__":
    main()
