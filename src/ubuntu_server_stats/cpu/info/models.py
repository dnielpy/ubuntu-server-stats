from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CpuFrequency:
    current_mhz: float
    min_mhz: float | None
    max_mhz: float | None


@dataclass(frozen=True, slots=True)
class CpuInfo:
    model_name: str | None
    architecture: str
    physical_cores: int | None
    logical_cores: int | None
    frequency: CpuFrequency | None
