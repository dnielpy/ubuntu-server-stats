from collections.abc import Iterable

from ubuntu_server_stats.disk.partitions.models import PartitionUsage

VIRTUAL_FILESYSTEMS = frozenset({"squashfs", "tmpfs", "devtmpfs", "overlay", "autofs", "efivarfs"})


def is_physical_filesystem(fstype: str) -> bool:
    return fstype not in VIRTUAL_FILESYSTEMS


def keep_primary_mount_per_device(
    partitions: Iterable[PartitionUsage],
) -> tuple[PartitionUsage, ...]:
    primary_by_device: dict[str, PartitionUsage] = {}
    for partition in partitions:
        current = primary_by_device.get(partition.device)
        if current is None or len(partition.mountpoint) < len(current.mountpoint):
            primary_by_device[partition.device] = partition
    return tuple(primary_by_device.values())
