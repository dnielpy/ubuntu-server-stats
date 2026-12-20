from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class InterfaceStatus:
    name: str
    up: bool
    speed_mbps: int | None
    duplex: str | None
    mtu: int
