from dataclasses import dataclass

from ubuntu_server_stats.network.interfaces import InterfaceStatus, get_interface_statuses
from ubuntu_server_stats.network.io import InterfaceIoRate, start_interface_rates
from ubuntu_server_stats.sampling import DEFAULT_INTERVAL_SECONDS, StartedMeasurement, measure


@dataclass(frozen=True, slots=True)
class NetworkStats:
    interfaces: tuple[InterfaceStatus, ...]
    io: tuple[InterfaceIoRate, ...]


def start_network_stats() -> StartedMeasurement[NetworkStats]:
    io = start_interface_rates()

    def finish() -> NetworkStats:
        return NetworkStats(interfaces=get_interface_statuses(), io=io.finish())

    return StartedMeasurement(finish)


def get_network_stats(interval: float = DEFAULT_INTERVAL_SECONDS) -> NetworkStats:
    return measure(start_network_stats, interval)
