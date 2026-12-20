from ubuntu_server_stats import get_server_stats


def test_collects_stats_from_real_machine() -> None:
    stats = get_server_stats(interval=0.1)

    assert stats.cpu.info.architecture
    assert 0 <= stats.cpu.usage.total_percent <= 100
    assert stats.memory.ram.total_bytes > 0
    assert stats.disk.partitions
    assert stats.network.interfaces
