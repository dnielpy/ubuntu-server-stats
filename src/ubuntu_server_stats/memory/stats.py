from dataclasses import dataclass

from ubuntu_server_stats.memory.processes import ProcessMemoryUsage, get_top_memory_processes
from ubuntu_server_stats.memory.ram import RamUsage, get_ram_usage
from ubuntu_server_stats.memory.swap import SwapUsage, get_swap_usage


@dataclass(frozen=True, slots=True)
class MemoryStats:
    ram: RamUsage
    swap: SwapUsage
    top_processes: tuple[ProcessMemoryUsage, ...]


def get_memory_stats() -> MemoryStats:
    return MemoryStats(
        ram=get_ram_usage(),
        swap=get_swap_usage(),
        top_processes=get_top_memory_processes(),
    )
