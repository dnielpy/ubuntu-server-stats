from ubuntu_server_stats.network.interfaces import InterfaceStatus, parse_interface_status


def test_parses_a_wired_interface() -> None:
    fields = {"isup": True, "duplex": 2, "speed": 1000, "mtu": 1500, "flags": "up,running"}

    assert parse_interface_status("eth0", fields) == InterfaceStatus(
        name="eth0", up=True, speed_mbps=1000, duplex="full", mtu=1500
    )


def test_unknown_speed_and_duplex_are_none() -> None:
    fields = {"isup": False, "duplex": 0, "speed": 0, "mtu": 1500}

    assert parse_interface_status("wlo1", fields) == InterfaceStatus(
        name="wlo1", up=False, speed_mbps=None, duplex=None, mtu=1500
    )


def test_parses_half_duplex() -> None:
    fields = {"isup": True, "duplex": 1, "speed": 100, "mtu": 1500}

    assert parse_interface_status("eth1", fields).duplex == "half"
