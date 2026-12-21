import os
import signal

from ubuntu_server_stats.actions.commands import CommandRunner, run_checked

INIT_PID = 1


class ProcessManager:
    def __init__(self, runner: CommandRunner) -> None:
        self._runner = runner

    def terminate(self, pid: int) -> None:
        self._send(pid, signal.SIGTERM)

    def kill(self, pid: int) -> None:
        self._send(pid, signal.SIGKILL)

    def _send(self, pid: int, process_signal: signal.Signals) -> None:
        _ensure_signalable(pid)
        signal_name = process_signal.name.removeprefix("SIG")
        run_checked(self._runner, ["kill", "-s", signal_name, str(pid)])


def _ensure_signalable(pid: int) -> None:
    if pid <= INIT_PID:
        raise ValueError(f"refusing to signal pid {pid}")
    if pid == os.getpid():
        raise ValueError("refusing to signal the current process")
