"""Present intervals of a measured stretch, from the runtime's own log: the `frame-time:` line each second gives how
many frames were presented, and HL_HITCH prints every presented frame slower than its threshold (1.5x the target
here) with its time. So every interval at or over the threshold is known exactly, and the summary (perf-units: p50,
p99, p99.9, max, presents over 1.5x and 2x the target per minute) is exact wherever it lies over the threshold;
a percentile under it reads "< threshold"."""

from __future__ import annotations


def _frames(line: str) -> int:
    return int(line.split("(")[1].split()[0])


def summary(stretch: list[str], rate: int, threshold_ms: float) -> str:
    """One line for the log lines of a stretch."""
    seconds = sum(1 for x in stretch if x.startswith("frame-time:"))
    presents = sum(_frames(x) for x in stretch if x.startswith("frame-time:"))
    if not seconds:
        return "present intervals: no frame-time lines in the stretch"
    slow = sorted((float(x.split(" ms |")[0].split()[-1]) for x in stretch if x.startswith("hitch: frame ")), reverse=True)

    def pct(q: float) -> str:
        k = int(presents * (1 - q))
        return f"{slow[k]:.1f}" if k < len(slow) else f"< {threshold_ms:g}"

    target, minutes = 1000 / rate, seconds / 60
    return (f"present intervals: {presents} presents in {seconds} s; p50 {pct(0.5)} ms, p99 {pct(0.99)}, p99.9"
            f" {pct(0.999)}, max {slow[0] if slow else f'< {threshold_ms:g}'}; over 1.5x"
            f" {sum(s > 1.5 * target for s in slow) / minutes:.1f}/min, over 2x {sum(s > 2 * target for s in slow) / minutes:.1f}/min,"
            f" over 50 ms {sum(s > 50 for s in slow)}")
