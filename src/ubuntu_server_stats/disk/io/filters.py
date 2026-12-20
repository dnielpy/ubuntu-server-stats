import re

VIRTUAL_DISK_PREFIXES = ("loop", "ram", "zram")
EMMC_HARDWARE_PARTITION = re.compile(r"mmcblk\d+(boot\d+|rpmb)")


def is_physical_disk(name: str, whole_disk_names: frozenset[str] | None) -> bool:
    if name.startswith(VIRTUAL_DISK_PREFIXES) or EMMC_HARDWARE_PARTITION.fullmatch(name):
        return False
    return whole_disk_names is None or name in whole_disk_names
