from typing import Protocol

from ubuntu_server_stats.disk.io.models import DiskIoSnapshot


class DiskIoSource(Protocol):
    def read(self) -> DiskIoSnapshot: ...
