from ubuntu_server_stats.network.io.models import (
    InterfaceIoCounters,
    InterfaceIoRate,
    NetworkIoSnapshot,
)


def calculate_interface_rates(
    previous: NetworkIoSnapshot, current: NetworkIoSnapshot
) -> tuple[InterfaceIoRate, ...]:
    elapsed_seconds = current.taken_at_seconds - previous.taken_at_seconds
    if elapsed_seconds <= 0:
        return ()
    previous_by_name = {interface.name: interface for interface in previous.interfaces}
    return tuple(
        _to_rate(previous_by_name[interface.name], interface, elapsed_seconds)
        for interface in current.interfaces
        if interface.name in previous_by_name
    )


def _to_rate(
    before: InterfaceIoCounters, after: InterfaceIoCounters, elapsed_seconds: float
) -> InterfaceIoRate:
    return InterfaceIoRate(
        name=after.name,
        received_bytes_per_second=_rate(
            before.received_bytes, after.received_bytes, elapsed_seconds
        ),
        sent_bytes_per_second=_rate(before.sent_bytes, after.sent_bytes, elapsed_seconds),
    )


def _rate(before: int, after: int, elapsed_seconds: float) -> float:
    return max(after - before, 0) / elapsed_seconds
