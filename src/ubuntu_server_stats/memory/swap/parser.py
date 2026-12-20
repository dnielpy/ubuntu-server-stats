from collections.abc import Mapping

from ubuntu_server_stats.memory.swap.models import SwapUsage


def parse_swap_usage(fields: Mapping[str, float]) -> SwapUsage:
    return SwapUsage(
        total_bytes=int(fields["total"]),
        used_bytes=int(fields["used"]),
        free_bytes=int(fields["free"]),
        usage_percent=fields["percent"],
        swapped_in_since_boot_bytes=int(fields["sin"]),
        swapped_out_since_boot_bytes=int(fields["sout"]),
    )
