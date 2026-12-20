from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ProcessMemoryUsage:
    pid: int
    name: str | None
    username: str | None
    rss_bytes: int
    memory_percent: float
