from functools import partial

from ubuntu_server_stats.disk.processes.calculations import calculate_top_io_processes
from ubuntu_server_stats.disk.processes.models import ProcessIoRate
from ubuntu_server_stats.disk.processes.psutil_source import PsutilProcessesIoSource
from ubuntu_server_stats.sampling import (
    DEFAULT_INTERVAL_SECONDS,
    StartedMeasurement,
    measure,
    start_measurement,
)

DEFAULT_LIMIT = 10


def start_top_io_processes(
    limit: int = DEFAULT_LIMIT,
) -> StartedMeasurement[tuple[ProcessIoRate, ...]]:
    if limit < 1:
        raise ValueError("limit must be at least one")
    return start_measurement(
        PsutilProcessesIoSource(), partial(calculate_top_io_processes, limit=limit)
    )


def get_top_io_processes(
    limit: int = DEFAULT_LIMIT, interval: float = DEFAULT_INTERVAL_SECONDS
) -> tuple[ProcessIoRate, ...]:
    return measure(partial(start_top_io_processes, limit), interval)
