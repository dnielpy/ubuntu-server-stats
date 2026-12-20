from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CpuTimes:
    idle: float
    total: float


@dataclass(frozen=True, slots=True)
class CpuTimesSnapshot:
    per_core: tuple[CpuTimes, ...]

    def combined(self) -> CpuTimes:
        return CpuTimes(
            idle=sum(core.idle for core in self.per_core),
            total=sum(core.total for core in self.per_core),
        )


@dataclass(frozen=True, slots=True)
class CpuUsage:
    total_percent: float
    per_core_percent: tuple[float, ...]
