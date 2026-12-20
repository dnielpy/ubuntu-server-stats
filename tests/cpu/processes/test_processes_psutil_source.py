import os

from ubuntu_server_stats.cpu.processes import PsutilProcessesSource, get_top_cpu_processes


def test_snapshot_excludes_the_measuring_process_itself() -> None:
    snapshot = PsutilProcessesSource().read()

    assert snapshot.processes
    assert all(process.pid != os.getpid() for process in snapshot.processes)


def test_get_top_cpu_processes_returns_at_most_limit_sorted_by_usage() -> None:
    top = get_top_cpu_processes(limit=3, interval=0.1)

    percents = [usage.cpu_percent for usage in top]
    assert len(top) <= 3
    assert percents == sorted(percents, reverse=True)
