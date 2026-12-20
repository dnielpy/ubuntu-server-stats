import pytest

from ubuntu_server_stats.disk.io import (
    DiskIoCounters,
    DiskIoRate,
    DiskIoSnapshot,
    calculate_io_rates,
)


def snapshot(taken_at_seconds: float, *disks: DiskIoCounters) -> DiskIoSnapshot:
    return DiskIoSnapshot(disks=disks, taken_at_seconds=taken_at_seconds)


def test_calculates_read_write_rates_and_busy_percent() -> None:
    previous = snapshot(10.0, DiskIoCounters("sda", 1000, 2000, 5000))
    current = snapshot(12.0, DiskIoCounters("sda", 5000, 2000, 6000))

    assert calculate_io_rates(previous, current) == (
        DiskIoRate(
            "sda", read_bytes_per_second=2000.0, write_bytes_per_second=0.0, busy_percent=50.0
        ),
    )


def test_busy_percent_is_none_when_platform_does_not_report_it() -> None:
    previous = snapshot(0.0, DiskIoCounters("disk0", 0, 0, None))
    current = snapshot(1.0, DiskIoCounters("disk0", 100, 100, None))

    assert calculate_io_rates(previous, current)[0].busy_percent is None


def test_clamps_busy_percent_to_one_hundred() -> None:
    previous = snapshot(0.0, DiskIoCounters("sda", 0, 0, 0))
    current = snapshot(1.0, DiskIoCounters("sda", 0, 0, 1500))

    assert calculate_io_rates(previous, current)[0].busy_percent == pytest.approx(100.0)


def test_ignores_disks_that_appeared_during_interval() -> None:
    previous = snapshot(0.0, DiskIoCounters("sda", 0, 0, 0))
    current = snapshot(1.0, DiskIoCounters("sda", 0, 0, 0), DiskIoCounters("sdb", 9, 9, 9))

    assert [rate.name for rate in calculate_io_rates(previous, current)] == ["sda"]


def test_returns_empty_when_no_time_elapsed() -> None:
    disk = DiskIoCounters("sda", 0, 0, 0)

    assert calculate_io_rates(snapshot(1.0, disk), snapshot(1.0, disk)) == ()
