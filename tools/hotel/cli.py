"""hotel-luigi maintainer tool: build the pinned upstream on a host, install it with shortcuts, measure it."""

from __future__ import annotations

import argparse
import re

from . import build, install, perf, saves
from .hosts import HOSTS


def run_name(v: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9._-]+", v):
        raise argparse.ArgumentTypeError(f"{v!r}: letters, digits, '.', '_' and '-' only")
    return v


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="hotel", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="sync upstream to the host's build tree and build the game from the user's dump")
    b.add_argument("--host", choices=HOSTS, default="ally")
    b.add_argument("--from", dest="from_step", help="rerun hlbuild setup from this step (e.g. link after a build setting changed)")
    i = sub.add_parser("install", help="install a build into Games/hotel-luigi in the home folder with menu, Desktop and Steam shortcuts")
    i.add_argument("--host", choices=HOSTS, default="ally", help="where to install")
    i.add_argument("--from", dest="source", choices=HOSTS, default="ally", help="whose build tree to install")
    s = sub.add_parser("import-save", help="copy this machine's eden save of the game into the host's install")
    s.add_argument("--host", choices=HOSTS, default="ally")
    m = sub.add_parser("perf", help="one scripted, measured run (hidden window); results in scratch/perf/")
    m.add_argument("--host", choices=HOSTS, default="ally")
    m.add_argument("--scenario", choices=perf.SCENARIOS, default="new-game",
                   help="new-game: title to the lobby; save: the imported save, walking")
    m.add_argument("--name", required=True, type=run_name, help="run name (a folder under build/playtest/ on the host)")
    m.add_argument("--seconds", type=int, default=300)
    m.add_argument("settings", nargs="*", help="graphics.ini key=value pairs or VAR=value, as upstream playtest.sh")
    a = p.parse_args(argv)
    if a.cmd == "build":
        build.build(HOSTS[a.host], a.from_step)
    elif a.cmd == "install":
        install.install(HOSTS[a.host], HOSTS[a.source])
    elif a.cmd == "import-save":
        saves.import_save(HOSTS[a.host])
    else:
        perf.run(HOSTS[a.host], a.name, a.seconds, a.settings, a.scenario)
    return 0
