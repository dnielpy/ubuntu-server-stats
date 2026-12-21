import os
import subprocess
import sys

import pytest

from ubuntu_server_stats.actions import ProcessManager, SubprocessCommandRunner
from ubuntu_server_stats.actions.fakes import FakeCommandRunner


def test_terminate_sends_sigterm_and_kill_sends_sigkill() -> None:
    runner = FakeCommandRunner()
    processes = ProcessManager(runner)

    processes.terminate(4242)
    processes.kill(4242)

    assert runner.calls == [("kill", "-s", "TERM", "4242"), ("kill", "-s", "KILL", "4242")]


@pytest.mark.parametrize("pid", [-1, 0, 1, os.getpid()])
def test_refuses_to_signal_init_invalid_pids_or_itself(pid: int) -> None:
    runner = FakeCommandRunner()

    with pytest.raises(ValueError, match="refusing"):
        ProcessManager(runner).terminate(pid)

    assert runner.calls == []


def test_terminates_a_real_process() -> None:
    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])

    ProcessManager(SubprocessCommandRunner()).terminate(child.pid)

    assert child.wait(timeout=5) != 0
