from collections.abc import Mapping

from ubuntu_server_stats.memory.ram.models import RamBreakdown, RamUsage


def parse_ram_usage(fields: Mapping[str, float]) -> RamUsage:
    return RamUsage(
        total_bytes=int(fields["total"]),
        available_bytes=int(fields["available"]),
        used_bytes=int(fields["used"]),
        free_bytes=int(fields["free"]),
        usage_percent=fields["percent"],
        breakdown=RamBreakdown(
            buffers_bytes=_optional_bytes(fields, "buffers"),
            cached_bytes=_optional_bytes(fields, "cached"),
            shared_bytes=_optional_bytes(fields, "shared"),
            active_bytes=_optional_bytes(fields, "active"),
            inactive_bytes=_optional_bytes(fields, "inactive"),
        ),
    )


def _optional_bytes(fields: Mapping[str, float], name: str) -> int | None:
    value = fields.get(name)
    return None if value is None else int(value)
