from ubuntu_server_stats.disk.io import is_physical_disk

WHOLE_DISKS = frozenset({"sda", "nvme0n1", "loop0"})


def test_keeps_whole_disks() -> None:
    assert is_physical_disk("sda", WHOLE_DISKS)
    assert is_physical_disk("nvme0n1", WHOLE_DISKS)


def test_skips_partitions_of_whole_disks() -> None:
    assert not is_physical_disk("sda1", WHOLE_DISKS)


def test_skips_virtual_disks_even_when_listed_as_whole_disks() -> None:
    assert not is_physical_disk("loop0", WHOLE_DISKS)


def test_keeps_any_non_virtual_disk_when_whole_disks_are_unknown() -> None:
    assert is_physical_disk("disk0", None)
    assert not is_physical_disk("zram0", None)
