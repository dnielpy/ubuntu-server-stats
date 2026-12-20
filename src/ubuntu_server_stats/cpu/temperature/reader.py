import psutil

from ubuntu_server_stats.cpu.temperature.models import CpuTemperature
from ubuntu_server_stats.cpu.temperature.parser import parse_cpu_temperatures


def get_cpu_temperatures() -> tuple[CpuTemperature, ...]:
    read_sensors = getattr(psutil, "sensors_temperatures", None)
    if read_sensors is None:
        return ()
    return parse_cpu_temperatures(read_sensors())
