import pytest

from ubuntu_server_stats.disk.partitions import is_physical_filesystem


@pytest.mark.parametrize("fstype", ["ext4", "xfs", "btrfs", "vfat", "apfs"])
def test_accepts_physical_filesystems(fstype: str) -> None:
    assert is_physical_filesystem(fstype)


@pytest.mark.parametrize("fstype", ["squashfs", "tmpfs", "devtmpfs", "overlay"])
def test_rejects_virtual_filesystems(fstype: str) -> None:
    assert not is_physical_filesystem(fstype)
