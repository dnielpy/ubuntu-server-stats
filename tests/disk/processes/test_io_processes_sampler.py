import pytest

from ubuntu_server_stats.disk.processes import (
    ProcessesIoSnapshot,
    ProcessIoCounters,
    TopIoProcessesSampler,
    get_top_io_processes,
)


class FakeProcessesIoSource:
    def __init__(self, *snapshots: ProcessesIoSnapshot) -> None:
        self._snapshots = list(snapshots)

    def read(self) -> ProcessesIoSnapshot:
        return self._snapshots.pop(0)


def test_samples_top_io_processes_between_two_reads() -> None:
    source = FakeProcessesIoSource(
        ProcessesIoSnapshot((ProcessIoCounters(1, "dd", "root", 0, 0),), taken_at_seconds=0.0),
        ProcessesIoSnapshot((ProcessIoCounters(1, "dd", "root", 0, 2048),), taken_at_seconds=1.0),
    )
    slept: list[float] = []

    top = TopIoProcessesSampler(source, sleep=slept.append).sample(limit=5, interval=1.0)

    assert [rate.write_bytes_per_second for rate in top] == [2048.0]
    assert slept == [1.0]


@pytest.mark.parametrize(("limit", "interval", "message"), [(0, 1.0, "limit"), (5, 0, "interval")])
def test_rejects_invalid_arguments(limit: int, interval: float, message: str) -> None:
    sampler = TopIoProcessesSampler(FakeProcessesIoSource(), sleep=lambda _: None)

    with pytest.raises(ValueError, match=message):
        sampler.sample(limit, interval)


def test_reads_real_machine_top_io_processes() -> None:
    top = get_top_io_processes(limit=3, interval=0.1)

    assert len(top) <= 3
