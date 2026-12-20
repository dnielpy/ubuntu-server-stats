from dataclasses import dataclass

from ubuntu_server_stats.disk.io import DiskIoRate, get_disk_io_rates
from ubuntu_server_stats.disk.io.sampler import DEFAULT_INTERVAL_SECONDS
from ubuntu_server_stats.disk.partitions import PartitionUsage, get_partition_usages
from ubuntu_server_stats.disk.processes import ProcessIoRate, get_top_io_processes


@dataclass(frozen=True, slots=True)
class DiskStats:
    partitions: tuple[PartitionUsage, ...]
    io: tuple[DiskIoRate, ...]
    top_processes: tuple[ProcessIoRate, ...]


def get_disk_stats(io_interval: float = DEFAULT_INTERVAL_SECONDS) -> DiskStats:
    return DiskStats(
        partitions=get_partition_usages(),
        io=get_disk_io_rates(io_interval),
        top_processes=get_top_io_processes(interval=io_interval),
    )
