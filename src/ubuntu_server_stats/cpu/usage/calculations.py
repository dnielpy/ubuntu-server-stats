from ubuntu_server_stats.cpu.usage.models import CpuTimes, CpuTimesSnapshot, CpuUsage


def calculate_usage(previous: CpuTimesSnapshot, current: CpuTimesSnapshot) -> CpuUsage:
    if len(previous.per_core) != len(current.per_core):
        raise ValueError("CPU core count changed between snapshots")
    return CpuUsage(
        total_percent=_busy_percent(previous.combined(), current.combined()),
        per_core_percent=tuple(
            _busy_percent(before, after)
            for before, after in zip(previous.per_core, current.per_core, strict=True)
        ),
    )


def _busy_percent(before: CpuTimes, after: CpuTimes) -> float:
    elapsed = after.total - before.total
    if elapsed <= 0:
        return 0.0
    idle_ratio = (after.idle - before.idle) / elapsed
    return min(max((1 - idle_ratio) * 100, 0.0), 100.0)
