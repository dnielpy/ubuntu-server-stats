from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class InterfaceIoCounters:
    name: str
    received_bytes: int
    sent_bytes: int


@dataclass(frozen=True, slots=True)
class NetworkIoSnapshot:
    interfaces: tuple[InterfaceIoCounters, ...]
    taken_at_seconds: float


@dataclass(frozen=True, slots=True)
class InterfaceIoRate:
    name: str
    received_bytes_per_second: float
    sent_bytes_per_second: float
