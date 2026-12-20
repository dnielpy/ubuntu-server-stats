from ubuntu_server_stats.memory.swap import get_swap_usage


def test_reads_real_machine_swap() -> None:
    usage = get_swap_usage()

    assert 0 <= usage.used_bytes <= usage.total_bytes
