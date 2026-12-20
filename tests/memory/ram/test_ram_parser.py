from ubuntu_server_stats.memory.ram import RamBreakdown, RamUsage, parse_ram_usage


def test_parses_linux_fields_including_breakdown() -> None:
    fields = {
        "total": 8000,
        "available": 5000,
        "percent": 37.5,
        "used": 2500,
        "free": 1000,
        "active": 3000,
        "inactive": 2000,
        "buffers": 300,
        "cached": 4000,
        "shared": 150,
        "slab": 200,
    }

    assert parse_ram_usage(fields) == RamUsage(
        total_bytes=8000,
        available_bytes=5000,
        used_bytes=2500,
        free_bytes=1000,
        usage_percent=37.5,
        breakdown=RamBreakdown(
            buffers_bytes=300,
            cached_bytes=4000,
            shared_bytes=150,
            active_bytes=3000,
            inactive_bytes=2000,
        ),
    )


def test_breakdown_fields_missing_on_the_platform_are_none() -> None:
    fields = {"total": 8000, "available": 5000, "percent": 37.5, "used": 2500, "free": 1000}

    breakdown = parse_ram_usage(fields).breakdown

    assert breakdown == RamBreakdown(None, None, None, None, None)
