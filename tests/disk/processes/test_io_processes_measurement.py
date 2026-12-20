import pytest

from ubuntu_server_stats.disk.processes import get_top_io_processes, start_top_io_processes


def test_rejects_limit_below_one() -> None:
    with pytest.raises(ValueError, match="limit"):
        start_top_io_processes(limit=0)


def test_reads_real_machine_top_io_processes() -> None:
    top = get_top_io_processes(limit=3, interval=0.1)

    assert len(top) <= 3
