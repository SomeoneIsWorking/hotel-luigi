"""One measured run of the installed game on a host, hidden window, in one of two scenarios:

- new-game: upstream's scripted playtest from the title into the hotel lobby, measured in the lobby (from second 215);
- save: the player's imported save (build/userdata/save) loaded from the title on a copy, then Luigi plays (walks the room
  with the vacuum, the flash and the burst); measured from the first step, with every frame over 1.5x the target frame time logged with
  its cause (the runtime's HL_HITCH), every present interval of the walk (MangoHud, `frametimes`) and a full-size
  screenshot every 10 s.

Both add the game's per-second frame-time lines, user-space instructions retired (perf stat, whole process tree), and
the game process's CPU and the GPU's busy share sampled once a second. Results go to build/playtest/<name>/ on the
host and scratch/perf/<name>/ here; the summary is printed."""

from __future__ import annotations

import shlex
import subprocess
from pathlib import Path

from . import frametimes
from .hosts import REPO, Host

SAMPLER = r"""
import os, sys, time
out, stop = sys.argv[1], sys.argv[2]
busy = [p for p in ("/sys/class/drm/card0/device/gpu_busy_percent", "/sys/class/drm/card1/device/gpu_busy_percent")
        if os.path.exists(p)]
hz = os.sysconf("SC_CLK_TCK")
def runtime_pids():
    for d in os.listdir("/proc"):
        if d.isdigit():
            try:
                if os.readlink(f"/proc/{d}/exe").endswith("/hotel-luigi-runtime"):
                    yield d
            except OSError:
                pass
def cpu_ticks():
    t = {}
    for p in runtime_pids():
        try:
            f = open(f"/proc/{p}/stat").read().rsplit(")", 1)[1].split()
            t[p] = int(f[11]) + int(f[12])
        except OSError:
            pass
    return t
def memory_mb():
    rss, gpu, seen = 0, 0, set()
    for p in runtime_pids():
        try:
            rss += next(int(l.split()[1]) for l in open(f"/proc/{p}/status") if l.startswith("VmRSS:")) // 1024
            for fd in os.listdir(f"/proc/{p}/fdinfo"):
                info = dict(l.split(":", 1) for l in open(f"/proc/{p}/fdinfo/{fd}") if ":" in l)
                cid = info.get("drm-client-id", "").strip()
                if cid and cid not in seen:
                    seen.add(cid)
                    for k in ("drm-total-gtt", "drm-total-vram"):
                        if k in info:
                            gpu += int(info[k].split()[0]) // 1024
        except (OSError, StopIteration, ValueError):
            pass
    return rss, gpu
with open(out, "w") as o:
    o.write("t cpu_percent gpu_busy_percent load1 rss_mb gpu_mem_mb mem_available_mb\n")
    t0, c0 = time.monotonic(), cpu_ticks()
    while not os.path.exists(stop):
        time.sleep(1)
        t1, c1 = time.monotonic(), cpu_ticks()
        gpu = open(busy[0]).read().strip() if busy else "na"
        used = sum(c1[p] - c0[p] for p in c1 if p in c0)
        rss, gmem = memory_mb()
        avail = next(int(l.split()[1]) for l in open("/proc/meminfo") if l.startswith("MemAvailable:")) // 1024
        o.write(f"{t1:.1f} {used / hz / (t1 - t0) * 100:.0f} {gpu} {os.getloadavg()[0]:.1f} {rss} {gmem} {avail}\n")
        o.flush()
        t0, c0 = t1, c1
"""

# The desktop session's display, so the game's hidden window opens on it from an ssh login too.
SESSION_ENV = ("export $(systemctl --user show-environment"
               " | grep -E '^(WAYLAND_DISPLAY|DISPLAY|XAUTHORITY)=')")

SCENARIOS = ("new-game", "save")
# new-game: the lobby is on screen from about second 210 (upstream docs/TESTING.md).
LOBBY_FROM = 215
# save: title, the news, Story, the file, Load (the presses of upstream's from= mode), then the walk.
SAVE_MENU = " ".join(f"{t}:Z" for t in range(20, 80, 5))
WALK_FROM = 90
# save: playing, not standing: the left stick round the room with the Poltergust (S = ZR) on and off, the flash (Z = A,
# a tap and a charged hold) and the burst (X = B); keys as upstream's HL_SCRIPT. One cycle is 20 s.
PLAY = ((4, "uS"), (0.3, "Z"), (3, "r"), (3, "dS"), (0.3, "X"), (3, "l"), (1.5, "Z"), (2, "uS"), (2.9, "rS"))


def save_script(seconds: int) -> str:
    steps = [SAVE_MENU]
    t, i = float(WALK_FROM), 0
    while t + PLAY[i % len(PLAY)][0] <= seconds:
        dur, keys = PLAY[i % len(PLAY)]
        steps.append(f"{t:g}+{dur:g}:{keys}")
        t, i = t + dur, i + 1
    return " ".join(steps)


def save_rate(settings: list[str]) -> int:
    return next((int(kv.split("=", 1)[1]) for kv in settings if kv.startswith("frame_rate=")), 30)


def _save_run(name: str, seconds: int, settings: list[str]) -> str:
    """The save scenario's game run, from the install root, laid out as upstream playtest.sh lays out its runs."""
    rate = save_rate(settings)
    ini, env = [], []
    for kv in settings:
        k, v = kv.split("=", 1)
        if k.islower():
            ini.append(f"sed -i 's|^{k} = .*|{k} = {v}|' \"$o/graphics.ini\"")
        else:
            env.append(shlex.quote(kv))
    nl = "\n"
    return f"""o=$PWD/build/playtest/{name}
rm -rf "$o"; mkdir -p "$o/shots" "$o/user" "$o/mango" build/run
cp config/graphics.ini "$o/graphics.ini"
sed -i 's/^frame_time_overlay = .*/frame_time_overlay = on/' "$o/graphics.ini"
{nl.join(ini)}
cp -r build/userdata/save "$o/user/save"
r=$PWD/build/run
env -C "$r" HL_SCRIPT={shlex.quote(save_script(seconds))} HL_SHOT_EVERY={rate * 10} HL_SHOT_SCALE=1 \\
    HL_HITCH={1500 // rate} HL_GRAPHICS_CONFIG="$o/graphics.ini" HL_USERDATA="$o/user" HL_SHOW=0 \\
    HL_SHOT_DIR="$o/shots" HL_ROMFS="$PWD/targets/romfs" {frametimes.env('"$o/mango"', WALK_FROM, seconds - WALK_FROM)} \\
    {" ".join(env)} \\
    timeout -s KILL {seconds + 40} "$PWD/build/hotel-luigi-runtime" "$PWD/targets/exefs/main.elf" {seconds} \\
    > "$o/run.log" 2>&1
"""


def run(host: Host, name: str, seconds: int, settings: list[str], scenario: str) -> None:
    out = f"{host.install}/build/playtest/{name}"
    o = host.sh(out)
    if scenario == "new-game":
        game = f"env HL_PACESTAT=1 sh scripts/playtest.sh {shlex.quote(name)} {seconds} " + " ".join(
            shlex.quote(s) for s in settings)
    else:
        game = "sh build/perf/game.sh"
    script = f"""set -e
cd {host.sh(host.install)}
{SESSION_ENV}
mkdir -p build/perf
cat > build/perf/sampler.py <<'EOF'
{SAMPLER}
EOF
cat > build/perf/game.sh <<'EOF'
{_save_run(name, seconds, settings) if scenario == "save" else ""}
EOF
rm -f build/perf/stop
python3 -I build/perf/sampler.py build/perf/{name}.load build/perf/stop &
s=$!
perf stat -x, -e instructions:u -o build/perf/{name}.perfstat -- {game} > build/perf/{name}.summary 2>&1 || true
touch build/perf/stop; wait $s
mv build/perf/{name}.load build/perf/{name}.perfstat build/perf/{name}.summary {o}/
"""
    host.run(script)
    dest = REPO / "scratch" / "perf" / name
    dest.mkdir(parents=True, exist_ok=True)
    skip = ["--exclude", "user"] + (["--exclude", "*.bmp"] if scenario == "new-game" else [])
    subprocess.run(["rsync", "-a", "--delete", *skip, host.rsync_target(out) + "/", f"{dest}/"], check=True)
    print(summarize(dest, scenario))
    if scenario == "save":
        print(frametimes.report(dest / "mango", save_rate(settings)))


def _stretch_start(log: list[str], scenario: str) -> int:
    """Index of the first log line of the measured stretch."""
    if scenario == "save":
        for i, line in enumerate(log):
            if line.startswith("input script: t=") and line.endswith(f"keys {PLAY[0][1]}"):
                return i
        return len(log)
    seen = 0
    for i, line in enumerate(log):
        if line.startswith("frame-time:"):
            seen += 1
            if seen > LOBBY_FROM:
                return i
    return len(log)


def _pct(v: list[float], q: float) -> float:
    s = sorted(v)
    return s[min(len(s) - 1, int(len(s) * q))]


def _frames(line: str) -> int:
    return int(line.split("(")[1].split()[0])


def summarize(d: Path, scenario: str) -> str:
    """Over the measured stretch: per-second frame times, frames over the hitch threshold and their causes, the
    runtime's pacing lines, instructions per frame, CPU and GPU load."""
    log = (d / "run.log").read_text(errors="replace").splitlines()
    stretch = log[_stretch_start(log, scenario):]
    secs = [float(x.split()[1]) for x in stretch if x.startswith("frame-time:")]
    fps = [_frames(x) for x in stretch if x.startswith("frame-time:")]
    all_frames = sum(_frames(x) for x in log if x.startswith("frame-time:"))
    lines = [(d / f"{d.name}.summary").read_text().strip()]
    if secs:
        lines.append(
            f"stretch {len(secs)} s, {sum(fps)} frames: frame time per second p50 {_pct(secs, 0.5):.2f} ms,"
            f" p99 {_pct(secs, 0.99):.2f}, worst second {max(secs):.2f}; fps per second min {min(fps)},"
            f" median {_pct(fps, 0.5):.0f}")
    armed = [x for x in log if x.startswith("hitch: frames over")]
    if armed:
        hitches = [float(x.split(" ms |")[0].split()[-1]) for x in stretch if x.startswith("hitch: frame ")]
        lines.append(f"frames over {armed[0].split()[3]} ms in the stretch: {len(hitches)}"
                     + (f", worst {max(hitches):.1f} ms, over 50 ms: {sum(h > 50 for h in hitches)}" if hitches else ""))
        lines += [x for x in log if x.startswith("hitch-cause:")][:6]
    lines += [x for x in log if "display" in x and ("refresh" in x or "frames" in x)][-4:]
    for x in (d / f"{d.name}.perfstat").read_text().splitlines():
        if "instructions" in x and all_frames:
            n = int(x.split(",")[0])
            lines.append(f"instructions:u total {n}, {n / all_frames / 1e6:.1f} M per presented frame ({all_frames} frames)")
    rows = [r.split() for r in (d / f"{d.name}.load").read_text().splitlines()[1:]]
    tail = [r for r in rows[-len(secs):] if float(r[1]) >= 0] if secs else []
    if tail:
        cpu = [float(r[1]) for r in tail]
        gpu = [float(r[2]) for r in tail if r[2] != "na"]
        lines.append(f"stretch CPU (game process, % of one core): median {_pct(cpu, 0.5):.0f}, max {max(cpu):.0f}")
        if gpu:
            lines.append(f"stretch GPU busy %: median {_pct(gpu, 0.5):.0f}, max {max(gpu):.0f}")
        lines.append(f"host load1 during the stretch: median {_pct([float(r[3]) for r in tail], 0.5):.1f}")
        if len(tail[0]) > 6:
            lines.append(f"game memory: RSS max {max(int(r[4]) for r in rows if len(r) > 6)} MB, GPU (GTT+VRAM) max"
                         f" {max(int(r[5]) for r in rows if len(r) > 6)} MB; host MemAvailable min"
                         f" {min(int(r[6]) for r in rows if len(r) > 6)} MB")
    return "\n".join(lines)
