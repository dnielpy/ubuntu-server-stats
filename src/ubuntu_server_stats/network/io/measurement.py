from ubuntu_server_stats.network.io.calculations import calculate_interface_rates
from ubuntu_server_stats.network.io.models import InterfaceIoRate
from ubuntu_server_stats.network.io.psutil_source import PsutilNetworkIoSource
from ubuntu_server_stats.sampling import (
    DEFAULT_INTERVAL_SECONDS,
    StartedMeasurement,
    measure,
    start_measurement,
)


def start_interface_rates() -> StartedMeasurement[tuple[InterfaceIoRate, ...]]:
    return start_measurement(PsutilNetworkIoSource(), calculate_interface_rates)


def get_interface_rates(interval: float = DEFAULT_INTERVAL_SECONDS) -> tuple[InterfaceIoRate, ...]:
    return measure(start_interface_rates, interval)
