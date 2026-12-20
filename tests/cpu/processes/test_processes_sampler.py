import pytest

from ubuntu_server_stats.cpu.processes import ProcessCpuTime, ProcessesSnapshot, TopProcessesSampler


class FakeProcessesSource:
    def __init__(self, *snapshots: ProcessesSnapshot) -> None:
        self._snapshots = list(snapshots)

    def read(self) -> ProcessesSnapshot:
        return self._snapshots.pop(0)


def single_process_snapshot(cpu_seconds: float, taken_at_seconds: float) -> ProcessesSnapshot:
    return ProcessesSnapshot(
        processes=(ProcessCpuTime(pid=1, name="init", username="root", cpu_seconds=cpu_seconds),),
        taken_at_seconds=taken_at_seconds,
    )


def test_samples_top_processes_between_two_reads() -> None:
    source = FakeProcessesSource(
        single_process_snapshot(0.0, 0.0), single_process_snapshot(0.3, 1.0)
    )
    slept: list[float] = []

    top = TopProcessesSampler(source, sleep=slept.append).sample(limit=5, interval=1.0)

    assert [usage.cpu_percent for usage in top] == pytest.approx([30.0])
    assert slept == [1.0]


@pytest.mark.parametrize(("limit", "interval", "message"), [(0, 1.0, "limit"), (5, 0, "interval")])
def test_rejects_invalid_arguments(limit: int, interval: float, message: str) -> None:
    sampler = TopProcessesSampler(FakeProcessesSource(), sleep=lambda _: None)

    with pytest.raises(ValueError, match=message):
        sampler.sample(limit, interval)
