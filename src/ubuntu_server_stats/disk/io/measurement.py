from ubuntu_server_stats.disk.io.calculations import calculate_io_rates
from ubuntu_server_stats.disk.io.models import DiskIoRate
from ubuntu_server_stats.disk.io.psutil_source import PsutilDiskIoSource
from ubuntu_server_stats.sampling import (
    DEFAULT_INTERVAL_SECONDS,
    StartedMeasurement,
    measure,
    start_measurement,
)


def start_disk_io_rates() -> StartedMeasurement[tuple[DiskIoRate, ...]]:
    return start_measurement(PsutilDiskIoSource(), calculate_io_rates)


def get_disk_io_rates(interval: float = DEFAULT_INTERVAL_SECONDS) -> tuple[DiskIoRate, ...]:
    return measure(start_disk_io_rates, interval)
