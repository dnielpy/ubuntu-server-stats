from ubuntu_server_stats.disk.partitions import get_partition_usages, is_physical_filesystem


def test_reads_root_partition_from_real_machine() -> None:
    partitions = get_partition_usages()

    assert any(partition.mountpoint == "/" for partition in partitions)
    assert all(is_physical_filesystem(partition.fstype) for partition in partitions)
    assert all(partition.used_bytes <= partition.total_bytes for partition in partitions)
