"""One measured run of the installed game on a host: upstream's scripted playtest (title to the hotel lobby, hidden
window), with the game's own per-second frame-time lines, its display pacing histogram, user-space instructions
retired (perf stat, whole process tree), and the process's CPU and the GPU's busy share sampled once a second.

Writes <out>/ on the host and copies it to scratch/perf/<name>/ here; prints the summary."""

from __future__ import annotations

import shlex
import subprocess
from pathlib import Path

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
with open(out, "w") as o:
    o.write("t cpu_percent gpu_busy_percent load1\n")
    t0, c0 = time.monotonic(), cpu_ticks()
    while not os.path.exists(stop):
        time.sleep(1)
        t1, c1 = time.monotonic(), cpu_ticks()
        gpu = open(busy[0]).read().strip() if busy else "na"
        used = sum(c1[p] - c0[p] for p in c1 if p in c0)
        o.write(f"{t1:.1f} {used / hz / (t1 - t0) * 100:.0f} {gpu} {os.getloadavg()[0]:.1f}\n")
        o.flush()
        t0, c0 = t1, c1
"""

# The desktop session's display, so the game's hidden window opens on it from an ssh login too.
SESSION_ENV = ("export $(systemctl --user show-environment"
               " | grep -E '^(WAYLAND_DISPLAY|DISPLAY|XAUTHORITY)=')")

# Seconds of the scripted run in which the lobby is on screen (upstream docs/TESTING.md: reached at about 210 s).
LOBBY_FROM = 215


def run(host: Host, name: str, seconds: int, settings: list[str]) -> None:
    out = f"{host.install}/build/playtest/{name}"
    inst = host.sh(host.install)
    o = host.sh(out)
    args = " ".join(shlex.quote(s) for s in settings)
    script = f"""set -e
cd {inst}
{SESSION_ENV}
mkdir -p build/perf
cat > build/perf/sampler.py <<'EOF'
{SAMPLER}
EOF
rm -f build/perf/stop
python3 -I build/perf/sampler.py build/perf/{name}.load build/perf/stop &
s=$!
perf stat -x, -e instructions:u -o build/perf/{name}.perfstat -- \\
    env HL_PACESTAT=1 sh scripts/playtest.sh {shlex.quote(name)} {seconds} {args} > build/perf/{name}.summary 2>&1 || true
touch build/perf/stop; wait $s
mv build/perf/{name}.load build/perf/{name}.perfstat build/perf/{name}.summary {o}/
"""
    host.run(script)
    dest = REPO / "scratch" / "perf" / name
    dest.mkdir(parents=True, exist_ok=True)
    src = host.rsync_target(f"{host.install}/build/playtest/{name}") + "/"
    subprocess.run(["rsync", "-a", "--exclude", "user", "--exclude", "*.bmp", src, f"{dest}/"], check=True)
    print(summarize(dest))


def summarize(d: Path) -> str:
    """Per-second frame times over the lobby stretch, the pacing lines, instructions per frame, CPU and GPU load."""
    log = (d / "run.log").read_text(errors="replace").splitlines()
    secs = [float(line.split()[1]) for line in log if line.startswith("frame-time:")]
    frames = [int(line.split("(")[1].split()[0]) for line in log if line.startswith("frame-time:")]
    lobby = secs[LOBBY_FROM:]
    lines = [(d / f"{d.name}.summary").read_text().strip()]
    if lobby:
        s = sorted(lobby)
        fps = sorted(frames[LOBBY_FROM:])
        lines.append(
            f"lobby {len(lobby)} s: frame time p50 {s[len(s) // 2]:.2f} ms, p99 {s[min(len(s) - 1, len(s) * 99 // 100)]:.2f},"
            f" worst second {s[-1]:.2f}; frames per second min {fps[0]}, median {fps[len(fps) // 2]}")
    lines += [line for line in log if "display" in line and ("refresh" in line or "frames" in line)][-4:]
    for line in (d / f"{d.name}.perfstat").read_text().splitlines():
        if "instructions" in line and sum(frames):
            n = int(line.split(",")[0])
            lines.append(f"instructions:u total {n}, {n / sum(frames) / 1e6:.1f} M per presented frame ({sum(frames)} frames)")
    rows = [r.split() for r in (d / f"{d.name}.load").read_text().splitlines()[1:]]
    tail = rows[LOBBY_FROM:] if len(rows) > LOBBY_FROM else rows
    if tail:
        cpu = sorted(float(r[1]) for r in tail)
        gpu = sorted(float(r[2]) for r in tail if r[2] != "na")
        load = sorted(float(r[3]) for r in tail)
        lines.append(f"lobby CPU (game process, % of one core): median {cpu[len(cpu) // 2]:.0f}, max {cpu[-1]:.0f}")
        if gpu:
            lines.append(f"lobby GPU busy %: median {gpu[len(gpu) // 2]:.0f}, max {gpu[-1]:.0f}")
        lines.append(f"host load1 during the lobby: median {load[len(load) // 2]:.1f}")
    return "\n".join(lines)
