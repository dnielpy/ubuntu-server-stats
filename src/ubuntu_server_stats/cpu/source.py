from typing import Protocol

from ubuntu_server_stats.cpu.models import CpuTimesSnapshot


class CpuTimesSource(Protocol):
    def read(self) -> CpuTimesSnapshot: ...
