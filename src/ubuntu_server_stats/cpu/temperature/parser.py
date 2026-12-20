from collections.abc import Mapping, Sequence
from typing import Protocol

from ubuntu_server_stats.cpu.temperature.models import CpuTemperature

CPU_SENSOR_NAMES = ("coretemp", "k10temp", "zenpower", "cpu_thermal")


class SensorReading(Protocol):
    @property
    def label(self) -> str: ...
    @property
    def current(self) -> float: ...
    @property
    def high(self) -> float | None: ...
    @property
    def critical(self) -> float | None: ...


def parse_cpu_temperatures(
    sensors: Mapping[str, Sequence[SensorReading]],
) -> tuple[CpuTemperature, ...]:
    return tuple(
        _to_cpu_temperature(sensor_name, reading)
        for sensor_name in CPU_SENSOR_NAMES
        for reading in sensors.get(sensor_name, ())
    )


def _to_cpu_temperature(sensor_name: str, reading: SensorReading) -> CpuTemperature:
    return CpuTemperature(
        label=reading.label or sensor_name,
        current_celsius=reading.current,
        high_celsius=reading.high or None,
        critical_celsius=reading.critical or None,
    )
