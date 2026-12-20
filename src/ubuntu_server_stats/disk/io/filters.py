VIRTUAL_DISK_PREFIXES = ("loop", "ram", "zram")


def is_physical_disk(name: str, whole_disk_names: frozenset[str] | None) -> bool:
    if name.startswith(VIRTUAL_DISK_PREFIXES):
        return False
    return whole_disk_names is None or name in whole_disk_names
