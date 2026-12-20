import psutil

from ubuntu_server_stats.memory.ram.models import RamUsage
from ubuntu_server_stats.memory.ram.parser import parse_ram_usage


def get_ram_usage() -> RamUsage:
    return parse_ram_usage(psutil.virtual_memory()._asdict())
