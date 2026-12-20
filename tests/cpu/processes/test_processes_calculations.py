from ubuntu_server_stats.cpu.processes import (
    ProcessCpuTime,
    ProcessCpuUsage,
    ProcessesSnapshot,
    calculate_top_processes,
)


def snapshot(taken_at_seconds: float, *cpu_seconds_by_pid: tuple[int, float]) -> ProcessesSnapshot:
    return ProcessesSnapshot(
        processes=tuple(
            ProcessCpuTime(pid=pid, name=f"proc-{pid}", username="root", cpu_seconds=cpu_seconds)
            for pid, cpu_seconds in cpu_seconds_by_pid
        ),
        taken_at_seconds=taken_at_seconds,
    )


def test_ranks_processes_by_cpu_used_during_interval() -> None:
    previous = snapshot(10.0, (1, 5.0), (2, 1.0), (3, 0.0))
    current = snapshot(12.0, (1, 5.5), (2, 3.0), (3, 0.0))

    assert calculate_top_processes(previous, current, limit=10) == (
        ProcessCpuUsage(pid=2, name="proc-2", username="root", cpu_percent=100.0),
        ProcessCpuUsage(pid=1, name="proc-1", username="root", cpu_percent=25.0),
        ProcessCpuUsage(pid=3, name="proc-3", username="root", cpu_percent=0.0),
    )


def test_keeps_only_the_requested_number_of_processes() -> None:
    previous = snapshot(0.0, (1, 0.0), (2, 0.0), (3, 0.0))
    current = snapshot(1.0, (1, 0.1), (2, 0.3), (3, 0.2))

    assert [usage.pid for usage in calculate_top_processes(previous, current, limit=2)] == [2, 3]


def test_ignores_processes_that_started_during_interval() -> None:
    previous = snapshot(0.0, (1, 0.0))
    current = snapshot(1.0, (1, 0.1), (2, 0.9))

    assert [usage.pid for usage in calculate_top_processes(previous, current, limit=10)] == [1]


def test_never_reports_negative_usage_for_reused_pids() -> None:
    previous = snapshot(0.0, (1, 50.0))
    current = snapshot(1.0, (1, 0.2))

    assert calculate_top_processes(previous, current, limit=10)[0].cpu_percent == 0.0


def test_returns_empty_when_no_time_elapsed() -> None:
    assert calculate_top_processes(snapshot(5.0, (1, 0.0)), snapshot(5.0, (1, 1.0)), limit=10) == ()
