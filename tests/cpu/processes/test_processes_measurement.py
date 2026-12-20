import pytest

from ubuntu_server_stats.cpu.processes import start_top_cpu_processes


def test_rejects_limit_below_one() -> None:
    with pytest.raises(ValueError, match="limit"):
        start_top_cpu_processes(limit=0)
