from typing import Protocol

from ubuntu_server_stats.cpu.processes.models import ProcessesSnapshot


class ProcessesSource(Protocol):
    def read(self) -> ProcessesSnapshot: ...
