from ubuntu_server_stats.disk.io import get_disk_io_rates


def test_reads_real_machine_disk_rates() -> None:
    rates = get_disk_io_rates(interval=0.1)

    assert all(rate.read_bytes_per_second >= 0 for rate in rates)
