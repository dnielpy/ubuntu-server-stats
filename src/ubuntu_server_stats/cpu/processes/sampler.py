import time
from collections.abc import Callable

from ubuntu_server_stats.cpu.processes.calculations import calculate_top_processes
from ubuntu_server_stats.cpu.processes.models import ProcessCpuUsage
from ubuntu_server_stats.cpu.processes.psutil_source import PsutilProcessesSource
from ubuntu_server_stats.cpu.processes.source import ProcessesSource

DEFAULT_INTERVAL_SECONDS = 0.5
DEFAULT_LIMIT = 10


class TopProcessesSampler:
    def __init__(
        self,
        source: ProcessesSource,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._source = source
        self._sleep = sleep

    def sample(
        self, limit: int = DEFAULT_LIMIT, interval: float = DEFAULT_INTERVAL_SECONDS
    ) -> tuple[ProcessCpuUsage, ...]:
        if limit < 1:
            raise ValueError("limit must be at least one")
        if interval <= 0:
            raise ValueError("interval must be greater than zero")
        previous = self._source.read()
        self._sleep(interval)
        return calculate_top_processes(previous, self._source.read(), limit)


def get_top_cpu_processes(
    limit: int = DEFAULT_LIMIT, interval: float = DEFAULT_INTERVAL_SECONDS
) -> tuple[ProcessCpuUsage, ...]:
    return TopProcessesSampler(PsutilProcessesSource()).sample(limit, interval)
