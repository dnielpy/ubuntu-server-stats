import pytest

from ubuntu_server_stats.disk.partitions import (
    PartitionUsage,
    is_physical_filesystem,
    keep_primary_mount_per_device,
)


@pytest.mark.parametrize("fstype", ["ext4", "xfs", "btrfs", "vfat", "apfs"])
def test_accepts_physical_filesystems(fstype: str) -> None:
    assert is_physical_filesystem(fstype)


@pytest.mark.parametrize("fstype", ["squashfs", "tmpfs", "devtmpfs", "overlay"])
def test_rejects_virtual_filesystems(fstype: str) -> None:
    assert not is_physical_filesystem(fstype)


def partition(device: str, mountpoint: str) -> PartitionUsage:
    return PartitionUsage(device, mountpoint, "ext4", 100, 40, 60, 40.0)


def test_keeps_shortest_mountpoint_of_a_device_mounted_twice() -> None:
    partitions = [
        partition("/dev/sda2", "/var/snap/firefox/common/host-hunspell"),
        partition("/dev/sda1", "/boot/efi"),
        partition("/dev/sda2", "/"),
    ]

    assert [p.mountpoint for p in keep_primary_mount_per_device(partitions)] == ["/", "/boot/efi"]


def test_keeps_partitions_of_different_devices() -> None:
    partitions = [partition("/dev/sda2", "/"), partition("/dev/sdb1", "/mnt/media")]

    assert keep_primary_mount_per_device(partitions) == tuple(partitions)
