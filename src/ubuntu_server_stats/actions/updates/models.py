from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PendingUpdate:
    name: str
    current_version: str
    new_version: str
    security: bool


@dataclass(frozen=True, slots=True)
class UpdatesStatus:
    pending: tuple[PendingUpdate, ...]
    reboot_required: bool
    reboot_required_by: tuple[str, ...]

    @property
    def security_count(self) -> int:
        return sum(update.security for update in self.pending)
