from dataclasses import dataclass

from ubuntu_server_stats.disk.io import DiskIoRate, start_disk_io_rates
from ubuntu_server_stats.disk.partitions import PartitionUsage, get_partition_usages
from ubuntu_server_stats.disk.processes import ProcessIoRate, start_top_io_processes
from ubuntu_server_stats.sampling import DEFAULT_INTERVAL_SECONDS, StartedMeasurement, measure


@dataclass(frozen=True, slots=True)
class DiskStats:
    partitions: tuple[PartitionUsage, ...]
    io: tuple[DiskIoRate, ...]
    top_processes: tuple[ProcessIoRate, ...]


def start_disk_stats() -> StartedMeasurement[DiskStats]:
    io = start_disk_io_rates()
    top_processes = start_top_io_processes()

    def finish() -> DiskStats:
        return DiskStats(
            partitions=get_partition_usages(),
            io=io.finish(),
            top_processes=top_processes.finish(),
        )

    return StartedMeasurement(finish)


def get_disk_stats(interval: float = DEFAULT_INTERVAL_SECONDS) -> DiskStats:
    return measure(start_disk_stats, interval)
