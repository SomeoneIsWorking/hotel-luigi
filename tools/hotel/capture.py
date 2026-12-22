"""Frames of the installed game from a hidden, silent run on a copy, played by hand from the command line: `start` it,
`press` keys, look at `frame`s, `stop` it.

The run uses reflinked copies of the install's build folder, config and save under <games root>/hotel-luigi-build/capture,
so the player's install, settings and save are only read. Pads are ignored. Presses are written into the running copy's
table of upstream's timed input (HL_SCRIPT, runtime/nnhid.c `g_script`), reserved with steps that never come due."""

from __future__ import annotations

import json
import os
import re
import shutil
import signal
import struct
import subprocess
import time
from pathlib import Path

from .hosts import LOCAL, REPO

OUT = REPO / "scratch" / "capture"
STATE = OUT / "live.json"
SLOTS = 1024
STEP = struct.Struct("<dd12si")  # nnhid.c g_script: at, len, keys, said
NEVER = 900000.0
KEEP = 4  # raw frames kept while the game runs
# $1 the run's folder, $2 the owner's process: when the owner is gone, the game ends and the copy with it. The game stays in
# this shell's process group, which `stop` kills.
GUARD = """root=$1 owner=$2; shift 2
"$@" & game=$!
while [ -d "/proc/$owner" ] && kill -0 "$game" 2>/dev/null; do sleep 1; done
[ -d "/proc/$owner" ] || { pkill -KILL -P "$game"; kill -KILL "$game" 2>/dev/null; wait; rm -rf "$root"; }
"""


def _root() -> Path:
    return Path(LOCAL.work).parent / "capture"


def _set_keys(path: Path, values: dict[str, str]) -> None:
    """Set `key = value` lines of an ini file; every key must already be there."""
    lines = path.read_text().splitlines()
    left = dict(values)
    for i, line in enumerate(lines):
        key = line.split("=", 1)[0].strip()
        if "=" in line and key in left:
            lines[i] = f"{key} = {left.pop(key)}"
    if left:
        raise SystemExit(f"capture: {path.name} has no key {', '.join(left)}")
    path.write_text("\n".join(lines) + "\n")


def _copy(install: Path, root: Path, new_game: bool, runtime: Path | None) -> None:
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    subprocess.run(["cp", "-r", "--reflink=auto", str(install / "build"), str(install / "config"), str(root)], check=True)
    if new_game:
        shutil.rmtree(root / "build" / "userdata", ignore_errors=True)
    for d in (root / "build" / "userdata", root / "build" / "run", root / "shots"):
        d.mkdir(exist_ok=True)
    for f in ("hotel-luigi-runtime", "libhotelluigi.so", "game.so") if runtime else ():
        shutil.copy2(runtime / f, root / "build" / f)


def start(seconds: int, prompts: str, layout: str, new_game: bool, settings: list[str], runtime: Path | None,
          owner: int) -> None:
    if STATE.exists() and Path(f"/proc/{json.loads(STATE.read_text())['pid']}").exists():
        raise SystemExit("capture: a run is up already; stop it first")
    install = Path(LOCAL.install if LOCAL.install.startswith("/") else Path.home() / LOCAL.install)
    root = _root()
    _copy(install, root, new_game, runtime)
    ini, env = {}, {}
    for kv in settings:
        k, v = kv.split("=", 1)
        (ini if k.islower() else env)[k] = v
    _set_keys(root / "config" / "graphics.ini", ini)
    _set_keys(root / "config" / "controllers.ini", {"input": "keyboard", "button_prompts": prompts, "layout": layout})
    OUT.mkdir(parents=True, exist_ok=True)
    env = os.environ | {
        "HL_SCRIPT": " ".join(f"{NEVER + i:.0f}:?" for i in range(SLOTS)),
        "HL_SHOT_EVERY": "15", "HL_SHOT_SCALE": "1", "HL_SHOT_DIR": str(root / "shots"), "HL_PCMENU_SHOT": str(root / "shots"),
        "HL_SHOW": "0", "HL_AUDIO_MUTE": "1", "HL_DISCORD": "0", "HL_ERROR_DIALOG": "0",
        "HL_USERDATA": str(root / "build" / "userdata"), "HL_CONFIG": str(root / "config" / "controllers.ini"),
        "HL_GRAPHICS_CONFIG": str(root / "config" / "graphics.ini"), "HL_ROMFS": str(install / "targets" / "romfs"),
    } | env
    with (OUT / "run.log").open("w") as log:
        game = subprocess.Popen(
            ["bash", "-c", GUARD, "guard", root, str(owner), "timeout", "--foreground", "-s", "KILL", str(seconds + 60), root / "build" / "hotel-luigi-runtime",
             install / "targets" / "exefs" / "main.elf", str(seconds)],
            cwd=root / "build" / "run", env=env, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    STATE.write_text(json.dumps({"pid": game.pid, "next": 0}))
    print(f"started, process group {game.pid}, at most {seconds} s")


def _state() -> dict:
    if not STATE.exists():
        raise SystemExit("capture: no run; start one")
    return json.loads(STATE.read_text())


def _game_pid(group: int) -> int:
    for d in Path("/proc").iterdir():
        if d.name.isdigit():
            try:
                if os.getpgid(int(d.name)) == group and (d / "exe").resolve().name == "hotel-luigi-runtime":
                    return int(d.name)
            except OSError:
                continue
    raise SystemExit("capture: the game is not running; see scratch/capture/run.log")


def _table(pid: int, mem) -> int:
    """The address of g_script: where the first reserved steps lie one after the other."""
    head = b"".join(STEP.pack(NEVER + i, 0.15, b"?", 0) for i in range(4))
    for line in Path(f"/proc/{pid}/maps").read_text().splitlines():
        m = re.match(r"([0-9a-f]+)-([0-9a-f]+) rw", line)
        if not m or int(m[2], 16) - int(m[1], 16) > 64 << 20:
            continue
        lo, hi = int(m[1], 16), int(m[2], 16)
        try:
            mem.seek(lo)
            at = mem.read(hi - lo).find(head)
        except OSError:
            continue
        if at >= 0:
            return lo + at
    raise SystemExit("capture: the input table is not there yet (the game reads its pad only after it has started)")


def press(steps: list[str]) -> None:
    """Each step: '<keys>', '<keys>+<held seconds>' or '.<seconds to wait>', in order; returns when they are done."""
    state = _state()
    pid = _game_pid(state["pid"])
    with open(f"/proc/{pid}/mem", "r+b", buffering=0) as mem:
        if "table" not in state:
            state["table"] = _table(pid, mem)
        if "origin" not in state:  # a step due at once and for ever: `said` turns 1 at the game's next pad read
            slot = state["table"] + (SLOTS - 1) * STEP.size
            mem.seek(slot)
            mem.write(STEP.pack(0.0, NEVER, b"?", 0))
            for _ in range(2000):
                mem.seek(slot)
                if STEP.unpack(mem.read(STEP.size))[3]:
                    now = time.time()
                    break
                time.sleep(0.005)
            else:
                raise SystemExit("capture: the game does not read its pad (loading, or held)")
            time.sleep(0.5)
            said = re.findall(r"input script: t=([\d.]+) s keys \?", (OUT / "run.log").read_text(errors="replace"))
            if not said:
                raise SystemExit("capture: the probe's line is not in run.log yet; press again")
            state["origin"] = now - float(said[-1])
        at = time.time() - state["origin"] + 0.3
        for s in steps:
            if s.startswith("."):
                at += float(s[1:])
                continue
            keys, _, held = s.partition("+")
            slot = state["next"] % (SLOTS - 1)
            mem.seek(state["table"] + slot * STEP.size)
            mem.write(STEP.pack(at, float(held or 0.15), keys.encode(), 0))
            state["next"] = slot + 1
            at += float(held or 0.15) + 0.35
    STATE.write_text(json.dumps(state))
    time.sleep(max(0.0, at + state["origin"] - time.time()))


def _frames() -> list[Path]:
    """Finished frames, oldest first; older ones than the last few are removed."""
    done = sorted((p for p in (_root() / "shots").glob("*.bmp") if time.time() - p.stat().st_mtime > 0.2),
                  key=lambda p: p.stat().st_mtime)
    for p in done[:-KEEP]:
        p.unlink()
    return done[-KEEP:]


def frame(name: str) -> None:
    """The newest frame as scratch/capture/<name>.png."""
    frames = _frames()
    if not frames:
        raise SystemExit("capture: no frame yet")
    dest = OUT / f"{name}.png"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", frames[-1], dest], check=True)
    print(f"{dest} ({frames[-1].name})")


def stop() -> None:
    state = _state()
    try:
        os.killpg(state["pid"], signal.SIGKILL)
    except ProcessLookupError:
        pass
    STATE.unlink()
    time.sleep(1)
    shutil.rmtree(_root(), ignore_errors=True)
    print("stopped; the copy is removed")
