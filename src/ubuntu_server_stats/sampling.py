import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

DEFAULT_INTERVAL_SECONDS = 0.5


class SnapshotSource[SnapshotT](Protocol):
    def read(self) -> SnapshotT: ...


@dataclass(frozen=True, slots=True)
class StartedMeasurement[ResultT]:
    finish: Callable[[], ResultT]


def start_measurement[SnapshotT, ResultT](
    source: SnapshotSource[SnapshotT],
    calculate: Callable[[SnapshotT, SnapshotT], ResultT],
) -> StartedMeasurement[ResultT]:
    previous = source.read()
    return StartedMeasurement(finish=lambda: calculate(previous, source.read()))


def measure[ResultT](
    start: Callable[[], StartedMeasurement[ResultT]],
    interval: float = DEFAULT_INTERVAL_SECONDS,
    sleep: Callable[[float], None] = time.sleep,
) -> ResultT:
    if interval <= 0:
        raise ValueError("interval must be greater than zero")
    started = start()
    sleep(interval)
    return started.finish()
