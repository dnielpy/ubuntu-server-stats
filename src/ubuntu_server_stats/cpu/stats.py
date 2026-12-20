from dataclasses import dataclass

from ubuntu_server_stats.cpu.info import CpuInfo, get_cpu_info
from ubuntu_server_stats.cpu.processes import ProcessCpuUsage, get_top_cpu_processes
from ubuntu_server_stats.cpu.temperature import CpuTemperature, get_cpu_temperatures
from ubuntu_server_stats.cpu.usage import CpuUsage, get_cpu_usage
from ubuntu_server_stats.cpu.usage.sampler import DEFAULT_INTERVAL_SECONDS


@dataclass(frozen=True, slots=True)
class CpuStats:
    info: CpuInfo
    usage: CpuUsage
    temperatures: tuple[CpuTemperature, ...]
    top_processes: tuple[ProcessCpuUsage, ...]


def get_cpu_stats(usage_interval: float = DEFAULT_INTERVAL_SECONDS) -> CpuStats:
    return CpuStats(
        info=get_cpu_info(),
        usage=get_cpu_usage(usage_interval),
        temperatures=get_cpu_temperatures(),
        top_processes=get_top_cpu_processes(interval=usage_interval),
    )
