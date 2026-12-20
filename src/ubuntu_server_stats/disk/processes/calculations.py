from ubuntu_server_stats.disk.processes.models import (
    ProcessesIoSnapshot,
    ProcessIoCounters,
    ProcessIoRate,
)


def calculate_top_io_processes(
    previous: ProcessesIoSnapshot, current: ProcessesIoSnapshot, limit: int
) -> tuple[ProcessIoRate, ...]:
    elapsed_seconds = current.taken_at_seconds - previous.taken_at_seconds
    if elapsed_seconds <= 0:
        return ()
    previous_by_pid = {process.pid: process for process in previous.processes}
    rates = [
        _to_rate(previous_by_pid[process.pid], process, elapsed_seconds)
        for process in current.processes
        if process.pid in previous_by_pid
    ]
    active_rates = [rate for rate in rates if rate.total_bytes_per_second > 0]
    active_rates.sort(key=lambda rate: (-rate.total_bytes_per_second, rate.pid))
    return tuple(active_rates[:limit])


def _to_rate(
    before: ProcessIoCounters, after: ProcessIoCounters, elapsed_seconds: float
) -> ProcessIoRate:
    return ProcessIoRate(
        pid=after.pid,
        name=after.name,
        username=after.username,
        read_bytes_per_second=max(after.read_bytes - before.read_bytes, 0) / elapsed_seconds,
        write_bytes_per_second=max(after.write_bytes - before.write_bytes, 0) / elapsed_seconds,
    )
