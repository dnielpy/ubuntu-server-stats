from collections.abc import Mapping, Sequence

from ubuntu_server_stats.actions.commands import CommandResult


class FakeCommandRunner:
    def __init__(self, outputs: Mapping[tuple[str, ...], CommandResult] | None = None) -> None:
        self._outputs = dict(outputs or {})
        self.calls: list[tuple[str, ...]] = []

    def run(self, args: Sequence[str]) -> CommandResult:
        command = tuple(args)
        self.calls.append(command)
        return self._outputs.get(command, CommandResult(command, 0, "", ""))
