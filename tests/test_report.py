from dataclasses import replace

from ubuntu_server_stats import CpuInfo, CpuStats, CpuUsage, ServerStats, render_report
from ubuntu_server_stats.cpu import CpuFrequency, CpuTemperature, ProcessCpuUsage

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
        temperatures=(
            CpuTemperature("Package id 0", 48.0, 80.0, 100.0),
            CpuTemperature("Core 0", 45.0, None, None),
        ),
        top_processes=(ProcessCpuUsage(pid=812, name="python3", username=None, cpu_percent=12.34),),
    )
)


def test_renders_nested_sections_lists_units_and_unavailable_values() -> None:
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
            "  Temperatures",
            "    - Label: Package id 0",
            "      Current: 48.0 °C",
            "      High: 80.0 °C",
            "      Critical: 100.0 °C",
            "    - Label: Core 0",
            "      Current: 45.0 °C",
            "      High: n/a",
            "      Critical: n/a",
            "  Top processes",
            "    - PID: 812",
            "      Name: python3",
            "      Username: n/a",
            "      CPU: 12.3%",
        ]
    )


def test_renders_empty_list_as_unavailable() -> None:
    stats = replace(STATS, cpu=replace(STATS.cpu, top_processes=()))

    assert render_report(stats).endswith("  Top processes: n/a")
