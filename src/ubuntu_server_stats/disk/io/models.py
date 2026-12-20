from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DiskIoCounters:
    name: str
    read_bytes: int
    write_bytes: int
    busy_milliseconds: int | None


@dataclass(frozen=True, slots=True)
class DiskIoSnapshot:
    disks: tuple[DiskIoCounters, ...]
    taken_at_seconds: float


@dataclass(frozen=True, slots=True)
class DiskIoRate:
    name: str
    read_bytes_per_second: float
    write_bytes_per_second: float
    busy_percent: float | None
