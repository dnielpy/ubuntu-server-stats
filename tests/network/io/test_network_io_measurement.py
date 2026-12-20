from ubuntu_server_stats.network import is_reportable_interface
from ubuntu_server_stats.network.io import PsutilNetworkIoSource, get_interface_rates


def test_snapshot_leaves_out_loopback_and_container_interfaces() -> None:
    snapshot = PsutilNetworkIoSource().read()

    assert all(is_reportable_interface(interface.name) for interface in snapshot.interfaces)


def test_reads_real_machine_interface_rates() -> None:
    rates = get_interface_rates(interval=0.1)

    assert all(rate.received_bytes_per_second >= 0 for rate in rates)
