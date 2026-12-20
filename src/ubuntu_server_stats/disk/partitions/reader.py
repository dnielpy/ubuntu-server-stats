from collections.abc import Iterator

import psutil

from ubuntu_server_stats.disk.partitions.filters import (
    is_physical_filesystem,
    keep_primary_mount_per_device,
)
from ubuntu_server_stats.disk.partitions.models import PartitionUsage


def get_partition_usages() -> tuple[PartitionUsage, ...]:
    return keep_primary_mount_per_device(_read_physical_partitions())


def _read_physical_partitions() -> Iterator[PartitionUsage]:
    for partition in psutil.disk_partitions(all=False):
        if not is_physical_filesystem(partition.fstype):
            continue
        try:
            usage = psutil.disk_usage(partition.mountpoint)
        except OSError:
            continue
        yield PartitionUsage(
            device=partition.device,
            mountpoint=partition.mountpoint,
            fstype=partition.fstype,
            total_bytes=usage.total,
            used_bytes=usage.used,
            free_bytes=usage.free,
            usage_percent=usage.percent,
        )
