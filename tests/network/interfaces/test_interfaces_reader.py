from ubuntu_server_stats.network import is_reportable_interface
from ubuntu_server_stats.network.interfaces import get_interface_statuses


def test_reads_real_machine_interfaces_without_virtual_ones() -> None:
    statuses = get_interface_statuses()

    assert statuses
    assert all(is_reportable_interface(status.name) for status in statuses)
    assert all(status.mtu > 0 for status in statuses)
