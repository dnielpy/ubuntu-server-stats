from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SwapUsage:
    total_bytes: int
    used_bytes: int
    free_bytes: int
    usage_percent: float
    swapped_in_since_boot_bytes: int
    swapped_out_since_boot_bytes: int
