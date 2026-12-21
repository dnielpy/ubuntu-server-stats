from pathlib import Path

from ubuntu_server_stats.actions import CommandResult, UpdateManager
from ubuntu_server_stats.actions.fakes import FakeCommandRunner

APT_LIST = ("apt", "list", "--upgradable")
APT_LIST_OUTPUT = (
    "Listing...\n"
    "libc6/noble-updates,noble-security 2.39-0ubuntu8.4 amd64 [upgradable from: 2.39-0ubuntu8]\n"
    "acl/noble-updates 2.3.2-1build1.1 amd64 [upgradable from: 2.3.2-1build1]\n"
)


def runner_listing(output: str) -> FakeCommandRunner:
    return FakeCommandRunner({APT_LIST: CommandResult(APT_LIST, 0, output, "")})


def test_reports_pending_updates_and_no_reboot(tmp_path: Path) -> None:
    status = UpdateManager(runner_listing(APT_LIST_OUTPUT), tmp_path / "reboot-required").check()

    assert [update.name for update in status.pending] == ["libc6", "acl"]
    assert status.security_count == 1
    assert not status.reboot_required
    assert status.reboot_required_by == ()


def test_reports_reboot_required_and_the_packages_asking_for_it(tmp_path: Path) -> None:
    flag = tmp_path / "reboot-required"
    flag.write_text("*** System restart required ***\n")
    (tmp_path / "reboot-required.pkgs").write_text("libc6\nlinux-image-6.8.0-90-generic\n")

    status = UpdateManager(runner_listing("Listing...\n"), flag).check()

    assert status.reboot_required
    assert status.reboot_required_by == ("libc6", "linux-image-6.8.0-90-generic")


def test_refreshes_package_lists_with_apt_get_update(tmp_path: Path) -> None:
    runner = FakeCommandRunner()

    UpdateManager(runner, tmp_path / "reboot-required").refresh_package_lists()

    assert runner.calls == [("apt-get", "update", "-q")]
