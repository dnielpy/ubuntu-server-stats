from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RamBreakdown:
    buffers_bytes: int | None
    cached_bytes: int | None
    shared_bytes: int | None
    active_bytes: int | None
    inactive_bytes: int | None


@dataclass(frozen=True, slots=True)
class RamUsage:
    total_bytes: int
    available_bytes: int
    used_bytes: int
    free_bytes: int
    usage_percent: float
    breakdown: RamBreakdown
