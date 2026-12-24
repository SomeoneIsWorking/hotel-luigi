"""hotel-luigi maintainer tool: build the pinned upstream on a host, install it with shortcuts, measure it."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from . import art, build, capture, install, packages, perf, saves
from .hosts import BUILD_HOSTS, HOSTS, INSTALL_HOSTS


def run_name(v: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9._-]+", v):
        raise argparse.ArgumentTypeError(f"{v!r}: letters, digits, '.', '_' and '-' only")
    return v


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="hotel", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="sync upstream to the host's build tree and build the game from the user's dump")
    b.add_argument("--host", choices=BUILD_HOSTS, default="local")
    b.add_argument("--from", dest="from_step", help="rerun hlbuild setup from this step (e.g. link after a build setting changed)")
    b.add_argument("--runtime", action="store_true", help="only the port's own runtime, in a tree that is built already (seconds)")
    b.add_argument("--jobs", type=int, default=build.JOBS, help="compile jobs at once")
    i = sub.add_parser("install", help="install a build into Games/hotel-luigi in the home folder with menu and Desktop shortcuts")
    i.add_argument("--host", choices=INSTALL_HOSTS, default="local", help="where to install")
    i.add_argument("--from", dest="source", choices=BUILD_HOSTS, default="local", help="whose build tree to install")
    g = sub.add_parser("packages", help="the player's packages an install reads, beside the copy an older install made (targets/romfs.copy)")
    g.add_argument("action", choices=("compare", "bench", "drop-copy"),
                   help="compare every file, measure reading speed, or remove the copy once the game has run from the packages")
    g.add_argument("--host", choices=INSTALL_HOSTS, default="local")
    s = sub.add_parser("import-save", help="copy this machine's eden save of the game into the host's install")
    s.add_argument("--host", choices=INSTALL_HOSTS, default="local")
    m = sub.add_parser("perf", help="one scripted, measured run of this machine's install (hidden window); results in scratch/perf/")
    m.add_argument("--scenario", choices=perf.SCENARIOS, default="new-game",
                   help="new-game: title to the lobby; save: the imported save, walking")
    m.add_argument("--name", required=True, type=run_name, help="run name (a folder under build/playtest/ on the host)")
    m.add_argument("--seconds", type=int, default=300)
    m.add_argument("settings", nargs="*", help="graphics.ini key=value pairs or VAR=value, as upstream playtest.sh")
    c = sub.add_parser("capture", help="play a hidden, silent copy of this machine's install by hand and save its frames")
    cs = c.add_subparsers(dest="action", required=True)
    cb = cs.add_parser("start", help="copy the install and start it (a minute to the title)")
    cb.add_argument("--seconds", type=int, default=900, help="the longest it may run")
    cb.add_argument("--prompts", choices=("xbox", "playstation", "switch", "keyboard", "auto"), default="xbox")
    cb.add_argument("--layout", choices=("auto", "positional", "labels"), default="auto")
    cb.add_argument("--new-game", action="store_true", help="start without the save")
    cb.add_argument("--owner", type=int, default=1, help="a process id: the run ends when that process does")
    cb.add_argument("--runtime", type=Path, help="a build folder whose runtime and game library replace the install's")
    cb.add_argument("settings", nargs="*", help="graphics.ini key=value pairs or VAR=value")
    cp = cs.add_parser("press", help="press keys in the running copy (upstream's HL_SCRIPT key names: Z = A, X = B, ! = Plus, udlr = stick)")
    cp.add_argument("steps", nargs="+", help="'<keys>', '<keys>+<held seconds>' or '.<seconds to wait>'")
    cf = cs.add_parser("frame", help="save the newest frame as scratch/capture/<name>.png")
    cf.add_argument("name", type=run_name)
    cs.add_parser("stop", help="end the run and remove the copy")
    sub.add_parser("art", help="draw the Xbox button art of port-assets into the fork (games/lm3/runtime/art); commit it there")
    a = p.parse_args(argv)
    if a.cmd == "build":
        if a.runtime:
            build.build_runtime(HOSTS[a.host], a.jobs)
        else:
            build.build(HOSTS[a.host], a.from_step, a.jobs)
    elif a.cmd == "art":
        art.write()
    elif a.cmd == "install":
        install.install(HOSTS[a.host], HOSTS[a.source])
    elif a.cmd == "packages":
        if a.action == "drop-copy":
            packages.drop_copy(HOSTS[a.host])
        else:
            packages.compare(HOSTS[a.host], a.action)
    elif a.cmd == "import-save":
        saves.import_save(HOSTS[a.host])
    elif a.cmd == "capture":
        if a.action == "start":
            capture.start(a.seconds, a.prompts, a.layout, a.new_game, a.settings, a.runtime, a.owner)
        elif a.action == "press":
            capture.press(a.steps)
        elif a.action == "frame":
            capture.frame(a.name)
        else:
            capture.stop()
    else:
        perf.run(HOSTS["local"], a.name, a.seconds, a.settings, a.scenario)
    return 0
