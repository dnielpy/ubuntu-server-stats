from dataclasses import dataclass

from ubuntu_server_stats.cpu import CpuStats, get_cpu_stats


@dataclass(frozen=True, slots=True)
class ServerStats:
    cpu: CpuStats


def get_server_stats() -> ServerStats:
    return ServerStats(cpu=get_cpu_stats())
