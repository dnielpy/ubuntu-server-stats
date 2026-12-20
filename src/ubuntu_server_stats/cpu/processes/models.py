from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ProcessCpuTime:
    pid: int
    name: str | None
    username: str | None
    cpu_seconds: float


@dataclass(frozen=True, slots=True)
class ProcessesSnapshot:
    processes: tuple[ProcessCpuTime, ...]
    taken_at_seconds: float


@dataclass(frozen=True, slots=True)
class ProcessCpuUsage:
    pid: int
    name: str | None
    username: str | None
    cpu_percent: float
