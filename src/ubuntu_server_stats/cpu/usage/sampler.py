import time
from collections.abc import Callable

from ubuntu_server_stats.cpu.usage.calculations import calculate_usage
from ubuntu_server_stats.cpu.usage.models import CpuUsage
from ubuntu_server_stats.cpu.usage.psutil_source import PsutilCpuTimesSource
from ubuntu_server_stats.cpu.usage.source import CpuTimesSource

DEFAULT_INTERVAL_SECONDS = 0.5


class CpuUsageSampler:
    def __init__(
        self,
        source: CpuTimesSource,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._source = source
        self._sleep = sleep

    def sample(self, interval: float = DEFAULT_INTERVAL_SECONDS) -> CpuUsage:
        if interval <= 0:
            raise ValueError("interval must be greater than zero")
        previous = self._source.read()
        self._sleep(interval)
        return calculate_usage(previous, self._source.read())


def get_cpu_usage(interval: float = DEFAULT_INTERVAL_SECONDS) -> CpuUsage:
    return CpuUsageSampler(PsutilCpuTimesSource()).sample(interval)
