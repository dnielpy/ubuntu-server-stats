from typing import Protocol

from ubuntu_server_stats.disk.processes.models import ProcessesIoSnapshot


class ProcessesIoSource(Protocol):
    def read(self) -> ProcessesIoSnapshot: ...
