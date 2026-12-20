from functools import partial

from ubuntu_server_stats.cpu.processes.calculations import calculate_top_processes
from ubuntu_server_stats.cpu.processes.models import ProcessCpuUsage
from ubuntu_server_stats.cpu.processes.psutil_source import PsutilProcessesSource
from ubuntu_server_stats.sampling import (
    DEFAULT_INTERVAL_SECONDS,
    StartedMeasurement,
    measure,
    start_measurement,
)

DEFAULT_LIMIT = 10


def start_top_cpu_processes(
    limit: int = DEFAULT_LIMIT,
) -> StartedMeasurement[tuple[ProcessCpuUsage, ...]]:
    if limit < 1:
        raise ValueError("limit must be at least one")
    return start_measurement(PsutilProcessesSource(), partial(calculate_top_processes, limit=limit))


def get_top_cpu_processes(
    limit: int = DEFAULT_LIMIT, interval: float = DEFAULT_INTERVAL_SECONDS
) -> tuple[ProcessCpuUsage, ...]:
    return measure(partial(start_top_cpu_processes, limit), interval)
