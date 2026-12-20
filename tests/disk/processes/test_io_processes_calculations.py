from ubuntu_server_stats.disk.processes import (
    ProcessesIoSnapshot,
    ProcessIoCounters,
    calculate_top_io_processes,
)


def snapshot(taken_at_seconds: float, *bytes_by_pid: tuple[int, int, int]) -> ProcessesIoSnapshot:
    return ProcessesIoSnapshot(
        processes=tuple(
            ProcessIoCounters(pid, f"proc-{pid}", "root", read_bytes, write_bytes)
            for pid, read_bytes, write_bytes in bytes_by_pid
        ),
        taken_at_seconds=taken_at_seconds,
    )


def test_ranks_processes_by_total_io_rate() -> None:
    previous = snapshot(0.0, (1, 0, 0), (2, 0, 0), (3, 0, 0))
    current = snapshot(2.0, (1, 100, 0), (2, 0, 400), (3, 200, 100))

    top = calculate_top_io_processes(previous, current, limit=10)

    assert [rate.pid for rate in top] == [2, 3, 1]
    assert (top[0].read_bytes_per_second, top[0].write_bytes_per_second) == (0.0, 200.0)


def test_leaves_out_processes_without_io() -> None:
    previous = snapshot(0.0, (1, 50, 50), (2, 0, 0))
    current = snapshot(1.0, (1, 50, 50), (2, 10, 0))

    assert [rate.pid for rate in calculate_top_io_processes(previous, current, limit=10)] == [2]


def test_keeps_only_the_requested_number_of_processes() -> None:
    previous = snapshot(0.0, (1, 0, 0), (2, 0, 0), (3, 0, 0))
    current = snapshot(1.0, (1, 1, 0), (2, 3, 0), (3, 2, 0))

    assert [rate.pid for rate in calculate_top_io_processes(previous, current, limit=2)] == [2, 3]


def test_returns_empty_when_no_time_elapsed() -> None:
    same = snapshot(1.0, (1, 0, 0))

    assert calculate_top_io_processes(same, snapshot(1.0, (1, 5, 5)), limit=10) == ()
