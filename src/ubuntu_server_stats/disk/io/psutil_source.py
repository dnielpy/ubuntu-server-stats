import time
from collections.abc import Callable, Mapping
from pathlib import Path

import psutil

from ubuntu_server_stats.disk.io.filters import is_physical_disk
from ubuntu_server_stats.disk.io.models import DiskIoCounters, DiskIoSnapshot

SYS_BLOCK_PATH = Path("/sys/block")


class PsutilDiskIoSource:
    def __init__(
        self,
        clock: Callable[[], float] = time.monotonic,
        sys_block_path: Path = SYS_BLOCK_PATH,
    ) -> None:
        self._clock = clock
        self._sys_block_path = sys_block_path

    def read(self) -> DiskIoSnapshot:
        taken_at_seconds = self._clock()
        counters_by_disk = psutil.disk_io_counters(perdisk=True) or {}
        whole_disk_names = _list_whole_disk_names(self._sys_block_path)
        return DiskIoSnapshot(
            disks=tuple(
                _to_disk_io_counters(name, counters._asdict())
                for name, counters in counters_by_disk.items()
                if is_physical_disk(name, whole_disk_names)
            ),
            taken_at_seconds=taken_at_seconds,
        )


def _list_whole_disk_names(sys_block_path: Path) -> frozenset[str] | None:
    try:
        return frozenset(entry.name for entry in sys_block_path.iterdir())
    except OSError:
        return None


def _to_disk_io_counters(name: str, fields: Mapping[str, int]) -> DiskIoCounters:
    return DiskIoCounters(
        name=name,
        read_bytes=fields["read_bytes"],
        write_bytes=fields["write_bytes"],
        busy_milliseconds=fields.get("busy_time"),
    )
