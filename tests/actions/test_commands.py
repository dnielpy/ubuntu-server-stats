import sys

import pytest

from ubuntu_server_stats.actions import (
    CommandFailedError,
    CommandResult,
    SubprocessCommandRunner,
    SudoCommandRunner,
)
from ubuntu_server_stats.actions.commands import run_checked
from ubuntu_server_stats.actions.fakes import FakeCommandRunner


def test_subprocess_runner_captures_output_and_exit_code() -> None:
    result = SubprocessCommandRunner().run(
        [
            sys.executable,
            "-c",
            "import sys; print('out'); print('err', file=sys.stderr); sys.exit(3)",
        ]
    )

    assert (result.exit_code, result.stdout, result.stderr) == (3, "out\n", "err\n")
    assert not result.succeeded


def test_subprocess_runner_forces_c_locale() -> None:
    result = SubprocessCommandRunner().run(
        [sys.executable, "-c", "import os; print(os.environ['LC_ALL'])"]
    )

    assert result.stdout == "C\n"


def test_subprocess_runner_does_not_go_through_a_shell() -> None:
    result = SubprocessCommandRunner().run(
        [sys.executable, "-c", "import sys; print(sys.argv[1])", "$HOME; ls"]
    )

    assert result.stdout == "$HOME; ls\n"


def test_sudo_runner_prefixes_non_interactive_sudo() -> None:
    inner = FakeCommandRunner()

    SudoCommandRunner(inner).run(["systemctl", "reboot"])

    assert inner.calls == [("sudo", "-n", "systemctl", "reboot")]


def test_run_checked_raises_with_the_failed_result() -> None:
    failure = CommandResult(("kill", "-s", "TERM", "99"), 1, "", "No such process\n")
    runner = FakeCommandRunner({failure.args: failure})

    with pytest.raises(CommandFailedError, match="No such process") as error:
        run_checked(runner, failure.args)

    assert error.value.result == failure
