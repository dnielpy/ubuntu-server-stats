import time
from collections.abc import Callable

from ubuntu_server_stats.disk.processes.calculations import calculate_top_io_processes
from ubuntu_server_stats.disk.processes.models import ProcessIoRate
from ubuntu_server_stats.disk.processes.psutil_source import PsutilProcessesIoSource
from ubuntu_server_stats.disk.processes.source import ProcessesIoSource

DEFAULT_INTERVAL_SECONDS = 0.5
DEFAULT_LIMIT = 10


class TopIoProcessesSampler:
    def __init__(
        self,
        source: ProcessesIoSource,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._source = source
        self._sleep = sleep

    def sample(
        self, limit: int = DEFAULT_LIMIT, interval: float = DEFAULT_INTERVAL_SECONDS
    ) -> tuple[ProcessIoRate, ...]:
        if limit < 1:
            raise ValueError("limit must be at least one")
        if interval <= 0:
            raise ValueError("interval must be greater than zero")
        previous = self._source.read()
        self._sleep(interval)
        return calculate_top_io_processes(previous, self._source.read(), limit)


def get_top_io_processes(
    limit: int = DEFAULT_LIMIT, interval: float = DEFAULT_INTERVAL_SECONDS
) -> tuple[ProcessIoRate, ...]:
    return TopIoProcessesSampler(PsutilProcessesIoSource()).sample(limit, interval)
