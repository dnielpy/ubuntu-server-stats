from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CpuTemperature:
    label: str
    current_celsius: float
    high_celsius: float | None
    critical_celsius: float | None
