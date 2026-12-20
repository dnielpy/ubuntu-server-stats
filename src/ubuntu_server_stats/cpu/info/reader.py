import platform
from pathlib import Path

import psutil

from ubuntu_server_stats.cpu.info.cpuinfo_parser import parse_model_name
from ubuntu_server_stats.cpu.info.models import CpuFrequency, CpuInfo

PROC_CPUINFO_PATH = Path("/proc/cpuinfo")


def get_cpu_info(cpuinfo_path: Path = PROC_CPUINFO_PATH) -> CpuInfo:
    return CpuInfo(
        model_name=_read_model_name(cpuinfo_path),
        architecture=platform.machine(),
        physical_cores=psutil.cpu_count(logical=False),
        logical_cores=psutil.cpu_count(logical=True),
        frequency=_read_frequency(),
    )


def _read_model_name(cpuinfo_path: Path) -> str | None:
    try:
        return parse_model_name(cpuinfo_path.read_text())
    except OSError:
        return None


def _read_frequency() -> CpuFrequency | None:
    frequency = psutil.cpu_freq()
    if frequency is None:
        return None
    return CpuFrequency(
        current_mhz=frequency.current,
        min_mhz=frequency.min or None,
        max_mhz=frequency.max or None,
    )
