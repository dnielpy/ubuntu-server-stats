import pytest

from ubuntu_server_stats.disk.io import (
    DiskIoCounters,
    DiskIoSampler,
    DiskIoSnapshot,
    get_disk_io_rates,
)


class FakeDiskIoSource:
    def __init__(self, *snapshots: DiskIoSnapshot) -> None:
        self._snapshots = list(snapshots)

    def read(self) -> DiskIoSnapshot:
        return self._snapshots.pop(0)


def test_samples_rates_between_two_reads() -> None:
    source = FakeDiskIoSource(
        DiskIoSnapshot(disks=(DiskIoCounters("sda", 0, 0, 0),), taken_at_seconds=0.0),
        DiskIoSnapshot(disks=(DiskIoCounters("sda", 512, 0, 0),), taken_at_seconds=0.5),
    )
    slept: list[float] = []

    rates = DiskIoSampler(source, sleep=slept.append).sample(interval=0.5)

    assert rates[0].read_bytes_per_second == 1024.0
    assert slept == [0.5]


def test_rejects_non_positive_interval() -> None:
    with pytest.raises(ValueError, match="interval"):
        DiskIoSampler(FakeDiskIoSource(), sleep=lambda _: None).sample(interval=0)


def test_reads_real_machine_disk_rates() -> None:
    rates = get_disk_io_rates(interval=0.1)

    assert all(rate.read_bytes_per_second >= 0 for rate in rates)
