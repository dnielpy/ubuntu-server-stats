from dataclasses import dataclass

from ubuntu_server_stats.cpu import CpuStats, start_cpu_stats
from ubuntu_server_stats.disk import DiskStats, start_disk_stats
from ubuntu_server_stats.memory import MemoryStats, get_memory_stats
from ubuntu_server_stats.network import NetworkStats, start_network_stats
from ubuntu_server_stats.sampling import DEFAULT_INTERVAL_SECONDS, StartedMeasurement, measure


@dataclass(frozen=True, slots=True)
class ServerStats:
    cpu: CpuStats
    memory: MemoryStats
    disk: DiskStats
    network: NetworkStats


def start_server_stats() -> StartedMeasurement[ServerStats]:
    cpu = start_cpu_stats()
    disk = start_disk_stats()
    network = start_network_stats()

    def finish() -> ServerStats:
        return ServerStats(
            cpu=cpu.finish(),
            memory=get_memory_stats(),
            disk=disk.finish(),
            network=network.finish(),
        )

    return StartedMeasurement(finish)


def get_server_stats(interval: float = DEFAULT_INTERVAL_SECONDS) -> ServerStats:
    return measure(start_server_stats, interval)
