from collections.abc import Iterator, Mapping
from typing import Any

import psutil

from ubuntu_server_stats.memory.processes.models import ProcessMemoryUsage
from ubuntu_server_stats.memory.processes.ranking import rank_by_memory

DEFAULT_LIMIT = 10
PROCESS_ATTRIBUTES = ["pid", "name", "username", "memory_info", "memory_percent"]


def get_top_memory_processes(limit: int = DEFAULT_LIMIT) -> tuple[ProcessMemoryUsage, ...]:
    if limit < 1:
        raise ValueError("limit must be at least one")
    return rank_by_memory(_read_processes(), limit)


def _read_processes() -> Iterator[ProcessMemoryUsage]:
    for process in psutil.process_iter(PROCESS_ATTRIBUTES):
        if process.info["memory_info"] is not None:
            yield _to_process_memory_usage(process.info)


def _to_process_memory_usage(info: Mapping[str, Any]) -> ProcessMemoryUsage:
    return ProcessMemoryUsage(
        pid=info["pid"],
        name=info["name"],
        username=info["username"],
        rss_bytes=info["memory_info"].rss,
        memory_percent=info["memory_percent"] or 0.0,
    )
