import pytest

from ubuntu_server_stats.actions import CommandFailedError, CommandResult, PowerAction, PowerManager
from ubuntu_server_stats.actions.fakes import FakeCommandRunner


def test_powers_off_and_reboots_through_systemctl() -> None:
    runner = FakeCommandRunner()
    power = PowerManager(runner)

    power.power_off()
    power.reboot()

    assert runner.calls == [("systemctl", "poweroff"), ("systemctl", "reboot")]


@pytest.mark.parametrize(
    ("action", "expected"),
    [
        (PowerAction.POWER_OFF, ("shutdown", "-h", "+10")),
        (PowerAction.REBOOT, ("shutdown", "-r", "+10")),
    ],
)
def test_schedules_power_action_in_minutes(action: PowerAction, expected: tuple[str, ...]) -> None:
    runner = FakeCommandRunner()

    PowerManager(runner).schedule(action, delay_minutes=10)

    assert runner.calls == [expected]


def test_rejects_schedule_without_delay() -> None:
    runner = FakeCommandRunner()

    with pytest.raises(ValueError, match="delay_minutes"):
        PowerManager(runner).schedule(PowerAction.REBOOT, delay_minutes=0)

    assert runner.calls == []


def test_cancels_scheduled_power_action() -> None:
    runner = FakeCommandRunner()

    PowerManager(runner).cancel_scheduled()

    assert runner.calls == [("shutdown", "-c")]


def test_raises_when_the_command_is_not_allowed() -> None:
    denied = CommandResult(("systemctl", "reboot"), 1, "", "sudo: a password is required\n")

    with pytest.raises(CommandFailedError, match="password is required"):
        PowerManager(FakeCommandRunner({denied.args: denied})).reboot()
