from collections.abc import Iterator
from dataclasses import fields, is_dataclass
from typing import Any

from ubuntu_server_stats.server_stats import ServerStats

INDENT = "  "
LIST_BULLET = "- "
UNAVAILABLE = "n/a"
UNIT_SUFFIXES = {"_percent": "%", "_mhz": " MHz", "_mbps": " Mbps", "_celsius": " °C"}
BYTES_SUFFIX = "_bytes"
BYTES_PER_SECOND_SUFFIX = "_bytes_per_second"
BYTE_UNITS = ("B", "KiB", "MiB", "GiB", "TiB", "PiB")
BYTES_PER_UNIT = 1024
ACRONYMS = {"cpu": "CPU", "io": "I/O", "mtu": "MTU", "pid": "PID", "ram": "RAM", "rss": "RSS"}


def render_report(stats: ServerStats) -> str:
    return "\n".join(_render_fields(stats, depth=0))


def _render_fields(section: Any, depth: int) -> Iterator[str]:
    indent = INDENT * depth
    for field in fields(section):
        value = getattr(section, field.name)
        label = _label(field.name)
        if is_dataclass(value):
            yield f"{indent}{label}"
            yield from _render_fields(value, depth + 1)
        elif _is_sequence_of_dataclasses(value):
            yield f"{indent}{label}"
            for item in value:
                yield from _render_list_item(item, depth + 1)
        else:
            yield f"{indent}{label}: {_format_value(field.name, value)}"


def _render_list_item(item: Any, depth: int) -> Iterator[str]:
    lines = _render_fields(item, depth + 1)
    yield INDENT * depth + LIST_BULLET + next(lines).lstrip()
    yield from lines


def _is_sequence_of_dataclasses(value: Any) -> bool:
    return isinstance(value, tuple | list) and bool(value) and all(map(is_dataclass, value))


def _label(field_name: str) -> str:
    words = _strip_unit_suffix(field_name).split("_")
    label = " ".join(ACRONYMS.get(word, word) for word in words)
    return label[0].upper() + label[1:]


def _strip_unit_suffix(field_name: str) -> str:
    for suffix in (*UNIT_SUFFIXES, BYTES_PER_SECOND_SUFFIX, BYTES_SUFFIX):
        if field_name.endswith(suffix):
            return field_name.removesuffix(suffix)
    return field_name


def _format_value(field_name: str, value: Any) -> str:
    if isinstance(value, tuple | list):
        if not value:
            return UNAVAILABLE
        return ", ".join(_format_scalar(field_name, item) for item in value)
    return _format_scalar(field_name, value)


def _format_scalar(field_name: str, value: Any) -> str:
    if value is None:
        return UNAVAILABLE
    if isinstance(value, bool):
        return "yes" if value else "no"
    if field_name.endswith(BYTES_PER_SECOND_SUFFIX):
        return f"{_format_bytes(value)}/s"
    if field_name.endswith(BYTES_SUFFIX):
        return _format_bytes(value)
    number = f"{value:.1f}" if isinstance(value, float) else str(value)
    return number + _unit_for(field_name)


def _unit_for(field_name: str) -> str:
    for suffix, unit in UNIT_SUFFIXES.items():
        if field_name.endswith(suffix):
            return unit
    return ""


def _format_bytes(value: float) -> str:
    size = float(value)
    unit_index = 0
    while size >= BYTES_PER_UNIT and unit_index < len(BYTE_UNITS) - 1:
        size /= BYTES_PER_UNIT
        unit_index += 1
    return f"{size:.1f} {BYTE_UNITS[unit_index]}"
