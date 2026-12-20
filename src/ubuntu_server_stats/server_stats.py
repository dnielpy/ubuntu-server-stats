from dataclasses import dataclass

from ubuntu_server_stats.cpu import CpuStats, get_cpu_stats
from ubuntu_server_stats.disk import DiskStats, get_disk_stats
from ubuntu_server_stats.memory import MemoryStats, get_memory_stats


@dataclass(frozen=True, slots=True)
class ServerStats:
    cpu: CpuStats
    memory: MemoryStats
    disk: DiskStats


def get_server_stats() -> ServerStats:
    return ServerStats(cpu=get_cpu_stats(), memory=get_memory_stats(), disk=get_disk_stats())
