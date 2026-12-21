from pathlib import Path

from ubuntu_server_stats.actions.commands import CommandRunner, run_checked
from ubuntu_server_stats.actions.updates.models import UpdatesStatus
from ubuntu_server_stats.actions.updates.parser import (
    parse_reboot_required_packages,
    parse_upgradable_packages,
)

REBOOT_REQUIRED_PATH = Path("/var/run/reboot-required")


class UpdateManager:
    def __init__(
        self, runner: CommandRunner, reboot_required_path: Path = REBOOT_REQUIRED_PATH
    ) -> None:
        self._runner = runner
        self._reboot_required_path = reboot_required_path

    def refresh_package_lists(self) -> None:
        run_checked(self._runner, ["apt-get", "update", "-q"])

    def check(self) -> UpdatesStatus:
        listing = run_checked(self._runner, ["apt", "list", "--upgradable"])
        return UpdatesStatus(
            pending=parse_upgradable_packages(listing.stdout),
            reboot_required=self._reboot_required_path.exists(),
            reboot_required_by=self._read_reboot_required_packages(),
        )

    def _read_reboot_required_packages(self) -> tuple[str, ...]:
        pkgs_path = self._reboot_required_path.with_name(f"{self._reboot_required_path.name}.pkgs")
        try:
            return parse_reboot_required_packages(pkgs_path.read_text())
        except OSError:
            return ()
