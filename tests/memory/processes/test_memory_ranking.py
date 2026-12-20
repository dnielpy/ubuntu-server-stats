from ubuntu_server_stats.memory.processes import ProcessMemoryUsage, rank_by_memory


def process(pid: int, rss_bytes: int) -> ProcessMemoryUsage:
    return ProcessMemoryUsage(
        pid=pid, name=f"proc-{pid}", username="root", rss_bytes=rss_bytes, memory_percent=0.0
    )


def test_ranks_processes_by_resident_memory() -> None:
    processes = [process(1, 100), process(2, 300), process(3, 200)]

    assert [ranked.pid for ranked in rank_by_memory(processes, limit=10)] == [2, 3, 1]


def test_keeps_only_the_requested_number_of_processes() -> None:
    processes = [process(1, 100), process(2, 300), process(3, 200)]

    assert [ranked.pid for ranked in rank_by_memory(processes, limit=2)] == [2, 3]


def test_breaks_ties_by_lowest_pid() -> None:
    processes = [process(7, 100), process(3, 100)]

    assert [ranked.pid for ranked in rank_by_memory(processes, limit=10)] == [3, 7]
