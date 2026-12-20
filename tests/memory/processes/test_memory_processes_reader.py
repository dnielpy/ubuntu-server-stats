import pytest

from ubuntu_server_stats.memory.processes import get_top_memory_processes


def test_returns_at_most_limit_sorted_by_resident_memory() -> None:
    top = get_top_memory_processes(limit=3)

    rss = [process.rss_bytes for process in top]
    assert 1 <= len(top) <= 3
    assert rss == sorted(rss, reverse=True)


def test_rejects_limit_below_one() -> None:
    with pytest.raises(ValueError, match="limit"):
        get_top_memory_processes(limit=0)
