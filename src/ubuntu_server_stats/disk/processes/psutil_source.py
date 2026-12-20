import time
from collections.abc import Callable, Iterator, Mapping
from typing import Any

import psutil

from ubuntu_server_stats.disk.processes.models import ProcessesIoSnapshot, ProcessIoCounters

PROCESS_ATTRIBUTES = ["pid", "name", "username", "io_counters"]


class PsutilProcessesIoSource:
    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock

    def read(self) -> ProcessesIoSnapshot:
        taken_at_seconds = self._clock()
        return ProcessesIoSnapshot(
            processes=tuple(_read_processes()), taken_at_seconds=taken_at_seconds
        )


def _read_processes() -> Iterator[ProcessIoCounters]:
    if not hasattr(psutil.Process, "io_counters"):
        return
    for process in psutil.process_iter(PROCESS_ATTRIBUTES):
        if process.info["io_counters"] is not None:
            yield _to_process_io_counters(process.info)


def _to_process_io_counters(info: Mapping[str, Any]) -> ProcessIoCounters:
    return ProcessIoCounters(
        pid=info["pid"],
        name=info["name"],
        username=info["username"],
        read_bytes=info["io_counters"].read_bytes,
        write_bytes=info["io_counters"].write_bytes,
    )
