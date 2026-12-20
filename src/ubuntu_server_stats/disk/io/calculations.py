from ubuntu_server_stats.disk.io.models import DiskIoCounters, DiskIoRate, DiskIoSnapshot

MILLISECONDS_PER_SECOND = 1000


def calculate_io_rates(previous: DiskIoSnapshot, current: DiskIoSnapshot) -> tuple[DiskIoRate, ...]:
    elapsed_seconds = current.taken_at_seconds - previous.taken_at_seconds
    if elapsed_seconds <= 0:
        return ()
    previous_by_name = {disk.name: disk for disk in previous.disks}
    return tuple(
        _to_rate(previous_by_name[disk.name], disk, elapsed_seconds)
        for disk in current.disks
        if disk.name in previous_by_name
    )


def _to_rate(before: DiskIoCounters, after: DiskIoCounters, elapsed_seconds: float) -> DiskIoRate:
    return DiskIoRate(
        name=after.name,
        read_bytes_per_second=max(after.read_bytes - before.read_bytes, 0) / elapsed_seconds,
        write_bytes_per_second=max(after.write_bytes - before.write_bytes, 0) / elapsed_seconds,
        busy_percent=_busy_percent(before, after, elapsed_seconds),
    )


def _busy_percent(
    before: DiskIoCounters, after: DiskIoCounters, elapsed_seconds: float
) -> float | None:
    if before.busy_milliseconds is None or after.busy_milliseconds is None:
        return None
    busy_seconds = (after.busy_milliseconds - before.busy_milliseconds) / MILLISECONDS_PER_SECOND
    return min(max(busy_seconds / elapsed_seconds * 100, 0.0), 100.0)
