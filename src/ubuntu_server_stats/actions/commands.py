import os
import subprocess
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

DEFAULT_TIMEOUT_SECONDS = 300
LOCALE_INDEPENDENT_ENV = {"LC_ALL": "C"}


@dataclass(frozen=True, slots=True)
class CommandResult:
    args: tuple[str, ...]
    exit_code: int
    stdout: str
    stderr: str

    @property
    def succeeded(self) -> bool:
        return self.exit_code == 0


class CommandFailedError(RuntimeError):
    def __init__(self, result: CommandResult) -> None:
        super().__init__(
            f"{' '.join(result.args)} exited with {result.exit_code}: {result.stderr.strip()}"
        )
        self.result = result


class CommandRunner(Protocol):
    def run(self, args: Sequence[str]) -> CommandResult: ...


class SubprocessCommandRunner:
    def __init__(self, timeout_seconds: float = DEFAULT_TIMEOUT_SECONDS) -> None:
        self._timeout_seconds = timeout_seconds

    def run(self, args: Sequence[str]) -> CommandResult:
        completed = subprocess.run(
            list(args),
            capture_output=True,
            text=True,
            timeout=self._timeout_seconds,
            check=False,
            stdin=subprocess.DEVNULL,
            env={**os.environ, **LOCALE_INDEPENDENT_ENV},
        )
        return CommandResult(
            args=tuple(args),
            exit_code=completed.returncode,
            stdout=completed.stdout,
            stderr=completed.stderr,
        )


class SudoCommandRunner:
    def __init__(self, runner: CommandRunner) -> None:
        self._runner = runner

    def run(self, args: Sequence[str]) -> CommandResult:
        return self._runner.run(["sudo", "-n", *args])


def privileged_runner() -> CommandRunner:
    return SudoCommandRunner(SubprocessCommandRunner())


def run_checked(runner: CommandRunner, args: Sequence[str]) -> CommandResult:
    result = runner.run(args)
    if not result.succeeded:
        raise CommandFailedError(result)
    return result
