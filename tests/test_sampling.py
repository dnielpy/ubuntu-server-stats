import pytest

from ubuntu_server_stats.sampling import StartedMeasurement, measure, start_measurement


class FakeCounterSource:
    def __init__(self, *readings: int) -> None:
        self._readings = list(readings)
        self.reads = 0

    def read(self) -> int:
        self.reads += 1
        return self._readings.pop(0)


def difference(previous: int, current: int) -> int:
    return current - previous


def test_start_reads_first_snapshot_and_finish_reads_second() -> None:
    source = FakeCounterSource(10, 25)

    started = start_measurement(source, difference)
    assert source.reads == 1

    assert started.finish() == 15
    assert source.reads == 2


def test_measure_sleeps_once_between_start_and_finish() -> None:
    slept: list[float] = []

    result = measure(
        lambda: start_measurement(FakeCounterSource(1, 4), difference), 0.3, slept.append
    )

    assert result == 3
    assert slept == [0.3]


def test_combined_measurements_share_a_single_sleep() -> None:
    def start_both() -> StartedMeasurement[tuple[int, int]]:
        first = start_measurement(FakeCounterSource(0, 2), difference)
        second = start_measurement(FakeCounterSource(5, 10), difference)
        return StartedMeasurement(lambda: (first.finish(), second.finish()))

    slept: list[float] = []

    assert measure(start_both, 1.0, slept.append) == (2, 5)
    assert slept == [1.0]


@pytest.mark.parametrize("interval", [0, -1])
def test_rejects_non_positive_interval_before_starting(interval: float) -> None:
    source = FakeCounterSource(0, 0)

    with pytest.raises(ValueError, match="greater than zero"):
        measure(lambda: start_measurement(source, difference), interval, lambda _: None)

    assert source.reads == 0
