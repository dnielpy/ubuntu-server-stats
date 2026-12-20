import psutil

from ubuntu_server_stats.network.filters import is_reportable_interface
from ubuntu_server_stats.network.interfaces.models import InterfaceStatus
from ubuntu_server_stats.network.interfaces.parser import parse_interface_status


def get_interface_statuses() -> tuple[InterfaceStatus, ...]:
    return tuple(
        parse_interface_status(name, stats._asdict())
        for name, stats in psutil.net_if_stats().items()
        if is_reportable_interface(name)
    )
