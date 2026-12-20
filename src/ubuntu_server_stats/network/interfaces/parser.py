from collections.abc import Mapping
from typing import Any

from ubuntu_server_stats.network.interfaces.models import InterfaceStatus

DUPLEX_NAMES = {1: "half", 2: "full"}


def parse_interface_status(name: str, fields: Mapping[str, Any]) -> InterfaceStatus:
    return InterfaceStatus(
        name=name,
        up=bool(fields["isup"]),
        speed_mbps=fields["speed"] or None,
        duplex=DUPLEX_NAMES.get(int(fields["duplex"])),
        mtu=fields["mtu"],
    )
