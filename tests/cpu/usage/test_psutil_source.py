from ubuntu_server_stats import get_cpu_usage
from ubuntu_server_stats.cpu.usage import PsutilCpuTimesSource


def test_reads_one_entry_per_core_with_consistent_times() -> None:
    snapshot = PsutilCpuTimesSource().read()

    assert snapshot.per_core
    assert all(0 <= core.idle <= core.total for core in snapshot.per_core)


def test_get_cpu_usage_reads_real_machine() -> None:
    usage = get_cpu_usage(interval=0.1)

    assert 0 <= usage.total_percent <= 100
    assert all(0 <= percent <= 100 for percent in usage.per_core_percent)
