from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PartitionUsage:
    device: str
    mountpoint: str
    fstype: str
    total_bytes: int
    used_bytes: int
    free_bytes: int
    usage_percent: float
