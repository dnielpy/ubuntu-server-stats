from dataclasses import dataclass

from ubuntu_server_stats.cpu.info import CpuInfo, get_cpu_info
from ubuntu_server_stats.cpu.processes import ProcessCpuUsage, start_top_cpu_processes
from ubuntu_server_stats.cpu.temperature import CpuTemperature, get_cpu_temperatures
from ubuntu_server_stats.cpu.usage import CpuUsage, start_cpu_usage
from ubuntu_server_stats.sampling import DEFAULT_INTERVAL_SECONDS, StartedMeasurement, measure


@dataclass(frozen=True, slots=True)
class CpuStats:
    info: CpuInfo
    usage: CpuUsage
    temperatures: tuple[CpuTemperature, ...]
    top_processes: tuple[ProcessCpuUsage, ...]


def start_cpu_stats() -> StartedMeasurement[CpuStats]:
    usage = start_cpu_usage()
    top_processes = start_top_cpu_processes()

    def finish() -> CpuStats:
        return CpuStats(
            info=get_cpu_info(),
            usage=usage.finish(),
            temperatures=get_cpu_temperatures(),
            top_processes=top_processes.finish(),
        )

    return StartedMeasurement(finish)


def get_cpu_stats(interval: float = DEFAULT_INTERVAL_SECONDS) -> CpuStats:
    return measure(start_cpu_stats, interval)
