import pytest

from ubuntu_server_stats.network import is_reportable_interface


@pytest.mark.parametrize("name", ["enx00e04c680683", "eth0", "wlo1", "tailscale0", "en0"])
def test_keeps_physical_and_vpn_interfaces(name: str) -> None:
    assert is_reportable_interface(name)


@pytest.mark.parametrize(
    "name", ["lo", "lo0", "veth0a7b1c5", "br-47fdcdf58142", "docker0", "virbr0"]
)
def test_skips_loopback_and_container_interfaces(name: str) -> None:
    assert not is_reportable_interface(name)
