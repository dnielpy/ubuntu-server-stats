from ubuntu_server_stats.actions.commands import CommandRunner, run_checked
from ubuntu_server_stats.actions.power.models import PowerAction

SHUTDOWN_FLAGS = {PowerAction.POWER_OFF: "-h", PowerAction.REBOOT: "-r"}


class PowerManager:
    def __init__(self, runner: CommandRunner) -> None:
        self._runner = runner

    def power_off(self) -> None:
        run_checked(self._runner, ["systemctl", PowerAction.POWER_OFF])

    def reboot(self) -> None:
        run_checked(self._runner, ["systemctl", PowerAction.REBOOT])

    def schedule(self, action: PowerAction, delay_minutes: int) -> None:
        if delay_minutes < 1:
            raise ValueError("delay_minutes must be at least one")
        run_checked(self._runner, ["shutdown", SHUTDOWN_FLAGS[action], f"+{delay_minutes}"])

    def cancel_scheduled(self) -> None:
        run_checked(self._runner, ["shutdown", "-c"])
