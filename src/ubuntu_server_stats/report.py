from collections.abc import Iterator
from dataclasses import fields, is_dataclass
from typing import Any

from ubuntu_server_stats.server_stats import ServerStats

INDENT = "  "
UNAVAILABLE = "n/a"
UNIT_SUFFIXES = {"_percent": "%", "_mhz": " MHz"}
ACRONYMS = {"cpu": "CPU"}


def render_report(stats: ServerStats) -> str:
    return "\n".join(_render_fields(stats, depth=0))


def _render_fields(section: Any, depth: int) -> Iterator[str]:
    indent = INDENT * depth
    for field in fields(section):
        value = getattr(section, field.name)
        if is_dataclass(value):
            yield f"{indent}{_label(field.name)}"
            yield from _render_fields(value, depth + 1)
        else:
            yield f"{indent}{_label(field.name)}: {_format_value(field.name, value)}"


def _label(field_name: str) -> str:
    words = _strip_unit_suffix(field_name).split("_")
    label = " ".join(ACRONYMS.get(word, word) for word in words)
    return label[0].upper() + label[1:]


def _strip_unit_suffix(field_name: str) -> str:
    for suffix in UNIT_SUFFIXES:
        if field_name.endswith(suffix):
            return field_name.removesuffix(suffix)
    return field_name


def _format_value(field_name: str, value: Any) -> str:
    if isinstance(value, tuple | list):
        return ", ".join(_format_scalar(field_name, item) for item in value)
    return _format_scalar(field_name, value)


def _format_scalar(field_name: str, value: Any) -> str:
    if value is None:
        return UNAVAILABLE
    number = f"{value:.1f}" if isinstance(value, float) else str(value)
    return number + _unit_for(field_name)


def _unit_for(field_name: str) -> str:
    for suffix, unit in UNIT_SUFFIXES.items():
        if field_name.endswith(suffix):
            return unit
    return ""
