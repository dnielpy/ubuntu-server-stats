from ubuntu_server_stats.memory.swap import SwapUsage, parse_swap_usage


def test_parses_swap_fields() -> None:
    fields = {"total": 2048, "used": 512, "free": 1536, "percent": 25.0, "sin": 4096, "sout": 1024}

    assert parse_swap_usage(fields) == SwapUsage(
        total_bytes=2048,
        used_bytes=512,
        free_bytes=1536,
        usage_percent=25.0,
        swapped_in_since_boot_bytes=4096,
        swapped_out_since_boot_bytes=1024,
    )
