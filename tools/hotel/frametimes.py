"""Present intervals: MangoHud's per-frame log (time between an application's own presents, from its Vulkan layer),
the one instrument both Hotel-Luigi and eden are measured with, and their smoothness summary (perf-units: p50, p99,
p99.9, max, and presents over 1.5x and 2x the target per minute)."""

from __future__ import annotations

from pathlib import Path


def env(folder: str, start: int, seconds: int) -> str:
    """Shell env words that log every present from `start` s after the process starts, for `seconds`, into folder."""
    return (f"MANGOHUD=1 MANGOHUD_CONFIG=no_display,log_interval=0,autostart_log={start},log_duration={seconds},"
            f"output_folder={folder}")


def intervals(csv: Path) -> list[float]:
    """Frame times in ms from one MangoHud log (the rows under its fps,frametime,... header)."""
    rows = csv.read_text().splitlines()
    head = next(i for i, r in enumerate(rows) if r.startswith("fps,frametime"))
    col = rows[head].split(",").index("frametime")
    return [float(r.split(",")[col]) for r in rows[head + 1:] if r]


def _pct(v: list[float], q: float) -> float:
    s = sorted(v)
    return s[min(len(s) - 1, int(len(s) * q))]


def summary(ms: list[float], rate: int) -> dict[str, float]:
    target = 1000 / rate
    minutes = sum(ms) / 60000
    return {
        "presents": len(ms),
        "seconds": sum(ms) / 1000,
        "p50": _pct(ms, 0.5),
        "p99": _pct(ms, 0.99),
        "p99.9": _pct(ms, 0.999),
        "max": max(ms),
        "over1.5x/min": sum(m > 1.5 * target for m in ms) / minutes,
        "over2x/min": sum(m > 2 * target for m in ms) / minutes,
    }


def line(name: str, s: dict[str, float]) -> str:
    return (f"{name}: {s['presents']:.0f} presents in {s['seconds']:.0f} s; interval p50 {s['p50']:.2f} ms, p99"
            f" {s['p99']:.2f}, p99.9 {s['p99.9']:.2f}, max {s['max']:.2f}; over 1.5x {s['over1.5x/min']:.1f}/min,"
            f" over 2x {s['over2x/min']:.1f}/min")


def report(folder: Path, rate: int) -> str:
    """One line per MangoHud log in folder (one per process that presented)."""
    logs = sorted(p for p in folder.glob("*.csv") if not p.name.endswith("_summary.csv"))
    if not logs:
        return f"frametimes: no MangoHud log in {folder}"
    return "\n".join(line(f"present intervals ({p.stem})", summary(intervals(p), rate)) for p in logs)
