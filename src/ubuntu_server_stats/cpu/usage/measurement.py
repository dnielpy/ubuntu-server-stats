from ubuntu_server_stats.cpu.usage.calculations import calculate_usage
from ubuntu_server_stats.cpu.usage.models import CpuUsage
from ubuntu_server_stats.cpu.usage.psutil_source import PsutilCpuTimesSource
from ubuntu_server_stats.sampling import (
    DEFAULT_INTERVAL_SECONDS,
    StartedMeasurement,
    measure,
    start_measurement,
)


def start_cpu_usage() -> StartedMeasurement[CpuUsage]:
    return start_measurement(PsutilCpuTimesSource(), calculate_usage)


def get_cpu_usage(interval: float = DEFAULT_INTERVAL_SECONDS) -> CpuUsage:
    return measure(start_cpu_usage, interval)
