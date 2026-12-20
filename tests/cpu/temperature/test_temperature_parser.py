from typing import NamedTuple

from ubuntu_server_stats.cpu.temperature import CpuTemperature, parse_cpu_temperatures


class FakeReading(NamedTuple):
    label: str
    current: float
    high: float | None
    critical: float | None


def test_parses_cpu_sensors_and_ignores_other_devices() -> None:
    sensors = {
        "acpitz": [FakeReading("", 30.0, None, None)],
        "coretemp": [
            FakeReading("Package id 0", 48.0, 80.0, 100.0),
            FakeReading("Core 0", 45.0, 80.0, 100.0),
        ],
        "nvme": [FakeReading("Composite", 38.0, 70.0, 80.0)],
    }

    assert parse_cpu_temperatures(sensors) == (
        CpuTemperature("Package id 0", 48.0, 80.0, 100.0),
        CpuTemperature("Core 0", 45.0, 80.0, 100.0),
    )


def test_uses_sensor_name_when_label_is_empty_and_drops_zero_thresholds() -> None:
    sensors = {"cpu_thermal": [FakeReading("", 52.5, 0.0, None)]}

    assert parse_cpu_temperatures(sensors) == (CpuTemperature("cpu_thermal", 52.5, None, None),)


def test_returns_empty_when_no_cpu_sensor_is_present() -> None:
    assert parse_cpu_temperatures({"nvme": [FakeReading("Composite", 38.0, 70.0, 80.0)]}) == ()
