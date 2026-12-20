import pytest

from ubuntu_server_stats.cpu.usage import CpuTimes, CpuTimesSnapshot, CpuUsageSampler


class FakeCpuTimesSource:
    def __init__(self, *snapshots: CpuTimesSnapshot) -> None:
        self._snapshots = list(snapshots)

    def read(self) -> CpuTimesSnapshot:
        return self._snapshots.pop(0)


def test_samples_usage_between_two_reads_separated_by_interval() -> None:
    source = FakeCpuTimesSource(
        CpuTimesSnapshot(per_core=(CpuTimes(idle=0, total=0),)),
        CpuTimesSnapshot(per_core=(CpuTimes(idle=40, total=100),)),
    )
    slept: list[float] = []

    usage = CpuUsageSampler(source, sleep=slept.append).sample(interval=1.5)

    assert usage.total_percent == 60.0
    assert slept == [1.5]


@pytest.mark.parametrize("interval", [0, -1])
def test_rejects_non_positive_interval(interval: float) -> None:
    sampler = CpuUsageSampler(FakeCpuTimesSource(), sleep=lambda _: None)

    with pytest.raises(ValueError, match="greater than zero"):
        sampler.sample(interval)
