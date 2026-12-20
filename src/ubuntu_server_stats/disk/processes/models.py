from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ProcessIoCounters:
    pid: int
    name: str | None
    username: str | None
    read_bytes: int
    write_bytes: int


@dataclass(frozen=True, slots=True)
class ProcessesIoSnapshot:
    processes: tuple[ProcessIoCounters, ...]
    taken_at_seconds: float


@dataclass(frozen=True, slots=True)
class ProcessIoRate:
    pid: int
    name: str | None
    username: str | None
    read_bytes_per_second: float
    write_bytes_per_second: float

    @property
    def total_bytes_per_second(self) -> float:
        return self.read_bytes_per_second + self.write_bytes_per_second
