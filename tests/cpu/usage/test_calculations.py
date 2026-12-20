import pytest

from ubuntu_server_stats.cpu.usage import CpuTimes, CpuTimesSnapshot, calculate_usage


def snapshot(*cores: tuple[float, float]) -> CpuTimesSnapshot:
    return CpuTimesSnapshot(
        per_core=tuple(CpuTimes(idle=idle, total=total) for idle, total in cores)
    )


def test_calculates_per_core_and_total_usage() -> None:
    usage = calculate_usage(snapshot((0, 0), (0, 0)), snapshot((25, 100), (75, 100)))

    assert usage.per_core_percent == (75.0, 25.0)
    assert usage.total_percent == 50.0


def test_returns_zero_when_no_time_elapsed() -> None:
    usage = calculate_usage(snapshot((10, 100)), snapshot((10, 100)))

    assert usage.total_percent == 0.0


def test_clamps_usage_between_zero_and_one_hundred() -> None:
    usage = calculate_usage(snapshot((0, 0), (50, 0)), snapshot((150, 100), (0, 100)))

    assert usage.per_core_percent == (0.0, 100.0)


def test_rejects_snapshots_with_different_core_counts() -> None:
    with pytest.raises(ValueError, match="core count changed"):
        calculate_usage(snapshot((0, 0)), snapshot((0, 0), (0, 0)))
