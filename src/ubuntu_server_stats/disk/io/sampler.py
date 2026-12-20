import time
from collections.abc import Callable

from ubuntu_server_stats.disk.io.calculations import calculate_io_rates
from ubuntu_server_stats.disk.io.models import DiskIoRate
from ubuntu_server_stats.disk.io.psutil_source import PsutilDiskIoSource
from ubuntu_server_stats.disk.io.source import DiskIoSource

DEFAULT_INTERVAL_SECONDS = 0.5


class DiskIoSampler:
    def __init__(
        self,
        source: DiskIoSource,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._source = source
        self._sleep = sleep

    def sample(self, interval: float = DEFAULT_INTERVAL_SECONDS) -> tuple[DiskIoRate, ...]:
        if interval <= 0:
            raise ValueError("interval must be greater than zero")
        previous = self._source.read()
        self._sleep(interval)
        return calculate_io_rates(previous, self._source.read())


def get_disk_io_rates(interval: float = DEFAULT_INTERVAL_SECONDS) -> tuple[DiskIoRate, ...]:
    return DiskIoSampler(PsutilDiskIoSource()).sample(interval)
