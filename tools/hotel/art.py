"""The Xbox button art of the shared port-assets repo as the data the runtime builds in, kept in the fork so that it
builds alone: xbox_art.bin (straight RGBA, one picture after another) and xbox_art.h (their order, XA_<name>, and sizes)."""

from __future__ import annotations

import hashlib
import importlib.util
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .hosts import REPO, UPSTREAM

OUT = UPSTREAM / "games" / "lm3" / "runtime" / "art"

BUTTONS, DEVICES = "gamepad-xbox360", "devices"
PICTURES = {
    BUTTONS: ("face_a", "face_b", "face_x", "face_y", "lb", "rb", "lt", "rt", "ls", "rs", "stick", "stick_l", "stick_r",
              "stick_press", "stick_vertical", "ls_vertical", "dpad", "dpad_up", "dpad_down", "dpad_left", "dpad_right",
              "menu", "view", "guide"),
    DEVICES: ("gamepad_front", "gamepad_flat", "keyboard"),
}
SIDE = {BUTTONS: 128, DEVICES: 512}
VIEW_BOX = 72


def _port_assets():
    """port-assets' own module, which finds each picture, and its revision."""
    shared = Path(os.environ.get("SHARED_DIR", REPO.parent / "shared"))
    home = Path(os.environ.get("PORT_ASSETS_DIR", shared / "port-assets"))
    entry = home / "port_assets.py"
    if not entry.is_file():
        raise SystemExit(f"art: the button art is missing: no {entry}. Clone SomeoneIsWorking/port-assets there or set PORT_ASSETS_DIR")
    spec = importlib.util.spec_from_file_location("port_assets", entry)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    git = ["git", "-C", str(home)]
    if subprocess.run([*git, "status", "--porcelain", "sets"], check=True, capture_output=True).stdout:
        raise SystemExit(f"art: {home} has changes that are not committed: the fork names the revision its art comes from")
    return module, subprocess.run([*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()


def _draw(svg: Path, side: int) -> bytes:
    """`svg` as side x side RGBA. Clear texels take the dark of the outlines, so no light fringe appears when it is scaled."""
    size = f"{side}x{side}"
    done = subprocess.run(
        ["magick", "-background", "none", "-density", str(96 * side // VIEW_BOX * 2), str(svg), "-resize", size,
         "-background", "#101010", "-alpha", "background", "-depth", "8", "RGBA:-"], check=True, capture_output=True)
    if len(done.stdout) != side * side * 4:
        raise SystemExit(f"art: {svg} drew {len(done.stdout)} bytes, not {size} RGBA")
    return done.stdout


def write() -> None:
    if shutil.which("magick") is None:
        raise SystemExit("art: ImageMagick draws the button art: sudo dnf install ImageMagick (Fedora), "
                         "sudo apt install imagemagick (Debian/Ubuntu)")
    art, revision = _port_assets()
    todo = [(name, art.path(group, name), SIDE[group]) for group, names in PICTURES.items() for name in names]
    with ThreadPoolExecutor(4) as pool:
        data = list(pool.map(lambda t: _draw(Path(t[1]), t[2]), todo))
    pixels = b"".join(data)
    names = [re.sub(r"\W", "_", n) for n, _, _ in todo]
    # ccache does not see a change in an #embed file, so the header carries its hash.
    head = (f"/* Drawn by tools/hotel/art.py of github.com/SomeoneIsWorking/hotel-luigi from the SVGs of\n"
            f" * github.com/SomeoneIsWorking/port-assets {revision} (MIT); pixels {hashlib.sha256(pixels).hexdigest()} */\n#pragma once\n"
            f"enum {{ {', '.join('XA_' + n for n in names)}, XA_N }};\n"
            f"static const unsigned short xbox_art_side[XA_N] = {{{', '.join(str(s) for _, _, s in todo)}}};\n")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "xbox_art.bin").write_bytes(pixels)
    (OUT / "xbox_art.h").write_text(head)
    print(f"{OUT}: {len(todo)} pictures")
