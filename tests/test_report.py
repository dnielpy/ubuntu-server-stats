from ubuntu_server_stats import CpuInfo, CpuStats, CpuUsage, ServerStats, render_report
from ubuntu_server_stats.cpu import CpuFrequency

STATS = ServerStats(
    cpu=CpuStats(
        info=CpuInfo(
            model_name="Test CPU 3000",
            architecture="x86_64",
            physical_cores=2,
            logical_cores=4,
            frequency=CpuFrequency(current_mhz=1600.0, min_mhz=None, max_mhz=2400.0),
        ),
        usage=CpuUsage(total_percent=42.123, per_core_percent=(40.0, 44.25)),
    )
)


def test_renders_nested_sections_with_units_and_unavailable_values() -> None:
    assert render_report(STATS) == "\n".join(
        [
            "CPU",
            "  Info",
            "    Model name: Test CPU 3000",
            "    Architecture: x86_64",
            "    Physical cores: 2",
            "    Logical cores: 4",
            "    Frequency",
            "      Current: 1600.0 MHz",
            "      Min: n/a",
            "      Max: 2400.0 MHz",
            "  Usage",
            "    Total: 42.1%",
            "    Per core: 40.0%, 44.2%",
        ]
    )
