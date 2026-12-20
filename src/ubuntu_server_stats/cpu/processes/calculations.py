from ubuntu_server_stats.cpu.processes.models import (
    ProcessCpuTime,
    ProcessCpuUsage,
    ProcessesSnapshot,
)


def calculate_top_processes(
    previous: ProcessesSnapshot, current: ProcessesSnapshot, limit: int
) -> tuple[ProcessCpuUsage, ...]:
    elapsed_seconds = current.taken_at_seconds - previous.taken_at_seconds
    if elapsed_seconds <= 0:
        return ()
    previous_cpu_seconds = {process.pid: process.cpu_seconds for process in previous.processes}
    usages = [
        _to_usage(process, process.cpu_seconds - previous_cpu_seconds[process.pid], elapsed_seconds)
        for process in current.processes
        if process.pid in previous_cpu_seconds
    ]
    usages.sort(key=lambda usage: (-usage.cpu_percent, usage.pid))
    return tuple(usages[:limit])


def _to_usage(
    process: ProcessCpuTime, cpu_seconds_used: float, elapsed_seconds: float
) -> ProcessCpuUsage:
    return ProcessCpuUsage(
        pid=process.pid,
        name=process.name,
        username=process.username,
        cpu_percent=max(cpu_seconds_used, 0.0) / elapsed_seconds * 100,
    )
