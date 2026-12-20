import heapq
from collections.abc import Iterable

from ubuntu_server_stats.memory.processes.models import ProcessMemoryUsage


def rank_by_memory(
    processes: Iterable[ProcessMemoryUsage], limit: int
) -> tuple[ProcessMemoryUsage, ...]:
    return tuple(
        heapq.nlargest(limit, processes, key=lambda process: (process.rss_bytes, -process.pid))
    )
