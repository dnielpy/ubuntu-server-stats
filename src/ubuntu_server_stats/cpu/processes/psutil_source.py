import os
import time
from collections.abc import Callable, Mapping
from typing import Any

import psutil

from ubuntu_server_stats.cpu.processes.models import ProcessCpuTime, ProcessesSnapshot

PROCESS_ATTRIBUTES = ["pid", "name", "username", "cpu_times"]


class PsutilProcessesSource:
    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock

    def read(self) -> ProcessesSnapshot:
        taken_at_seconds = self._clock()
        own_pid = os.getpid()
        processes = tuple(
            _to_process_cpu_time(process.info)
            for process in psutil.process_iter(PROCESS_ATTRIBUTES)
            if process.info["cpu_times"] is not None and process.info["pid"] != own_pid
        )
        return ProcessesSnapshot(processes=processes, taken_at_seconds=taken_at_seconds)


def _to_process_cpu_time(info: Mapping[str, Any]) -> ProcessCpuTime:
    cpu_times = info["cpu_times"]
    return ProcessCpuTime(
        pid=info["pid"],
        name=info["name"],
        username=info["username"],
        cpu_seconds=cpu_times.user + cpu_times.system,
    )
