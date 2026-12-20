from ubuntu_server_stats.network.io import (
    InterfaceIoCounters,
    InterfaceIoRate,
    NetworkIoSnapshot,
    calculate_interface_rates,
)


def snapshot(taken_at_seconds: float, *interfaces: InterfaceIoCounters) -> NetworkIoSnapshot:
    return NetworkIoSnapshot(interfaces=interfaces, taken_at_seconds=taken_at_seconds)


def test_calculates_received_and_sent_rates_per_interface() -> None:
    previous = snapshot(
        0.0, InterfaceIoCounters("eth0", 1000, 500), InterfaceIoCounters("wlo1", 0, 0)
    )
    current = snapshot(
        2.0, InterfaceIoCounters("eth0", 5000, 700), InterfaceIoCounters("wlo1", 0, 0)
    )

    assert calculate_interface_rates(previous, current) == (
        InterfaceIoRate("eth0", received_bytes_per_second=2000.0, sent_bytes_per_second=100.0),
        InterfaceIoRate("wlo1", received_bytes_per_second=0.0, sent_bytes_per_second=0.0),
    )


def test_counter_reset_is_not_reported_as_negative() -> None:
    previous = snapshot(0.0, InterfaceIoCounters("eth0", 9000, 9000))
    current = snapshot(1.0, InterfaceIoCounters("eth0", 10, 10))

    assert calculate_interface_rates(previous, current)[0].received_bytes_per_second == 0.0


def test_ignores_interfaces_that_appeared_during_interval() -> None:
    previous = snapshot(0.0, InterfaceIoCounters("eth0", 0, 0))
    current = snapshot(1.0, InterfaceIoCounters("eth0", 0, 0), InterfaceIoCounters("tun0", 5, 5))

    assert [rate.name for rate in calculate_interface_rates(previous, current)] == ["eth0"]


def test_returns_empty_when_no_time_elapsed() -> None:
    same = snapshot(1.0, InterfaceIoCounters("eth0", 0, 0))

    assert calculate_interface_rates(same, same) == ()
