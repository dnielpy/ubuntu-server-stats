VIRTUAL_FILESYSTEMS = frozenset({"squashfs", "tmpfs", "devtmpfs", "overlay", "autofs", "efivarfs"})


def is_physical_filesystem(fstype: str) -> bool:
    return fstype not in VIRTUAL_FILESYSTEMS
