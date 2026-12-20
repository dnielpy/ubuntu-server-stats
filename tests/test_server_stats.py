from ubuntu_server_stats import get_server_stats


def test_collects_stats_from_real_machine() -> None:
    stats = get_server_stats()

    assert stats.cpu.info.architecture
    assert 0 <= stats.cpu.usage.total_percent <= 100
