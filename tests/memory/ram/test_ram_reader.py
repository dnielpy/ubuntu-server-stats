from ubuntu_server_stats.memory.ram import get_ram_usage


def test_reads_real_machine_ram() -> None:
    usage = get_ram_usage()

    assert usage.total_bytes > 0
    assert 0 <= usage.available_bytes <= usage.total_bytes
    assert 0 <= usage.usage_percent <= 100
