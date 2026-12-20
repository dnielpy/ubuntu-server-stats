import psutil

from ubuntu_server_stats.memory.swap.models import SwapUsage
from ubuntu_server_stats.memory.swap.parser import parse_swap_usage


def get_swap_usage() -> SwapUsage:
    return parse_swap_usage(psutil.swap_memory()._asdict())
