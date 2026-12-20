from dataclasses import replace

from ubuntu_server_stats import CpuInfo, CpuStats, CpuUsage, ServerStats, render_report
from ubuntu_server_stats.cpu import CpuFrequency, CpuTemperature, ProcessCpuUsage
from ubuntu_server_stats.memory import (
    MemoryStats,
    ProcessMemoryUsage,
    RamBreakdown,
    RamUsage,
    SwapUsage,
)

GIB = 1024**3
MIB = 1024**2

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
    ),
    memory=MemoryStats(
        ram=RamUsage(
            total_bytes=8 * GIB,
            available_bytes=5 * GIB,
            used_bytes=3 * GIB,
            free_bytes=GIB,
            usage_percent=37.5,
            breakdown=RamBreakdown(
                buffers_bytes=300 * MIB,
                cached_bytes=4 * GIB,
                shared_bytes=512,
                active_bytes=None,
                inactive_bytes=None,
            ),
        ),
        swap=SwapUsage(
            total_bytes=2 * GIB,
            used_bytes=0,
            free_bytes=2 * GIB,
            usage_percent=0.0,
            swapped_in_since_boot_bytes=1536,
            swapped_out_since_boot_bytes=0,
        ),
        top_processes=(
            ProcessMemoryUsage(
                pid=1, name="systemd", username="root", rss_bytes=12 * MIB, memory_percent=0.15
            ),
        ),
    ),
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
            "Memory",
            "  RAM",
            "    Total: 8.0 GiB",
            "    Available: 5.0 GiB",
            "    Used: 3.0 GiB",
            "    Free: 1.0 GiB",
            "    Usage: 37.5%",
            "    Breakdown",
            "      Buffers: 300.0 MiB",
            "      Cached: 4.0 GiB",
            "      Shared: 512.0 B",
            "      Active: n/a",
            "      Inactive: n/a",
            "  Swap",
            "    Total: 2.0 GiB",
            "    Used: 0.0 B",
            "    Free: 2.0 GiB",
            "    Usage: 0.0%",
            "    Swapped in since boot: 1.5 KiB",
            "    Swapped out since boot: 0.0 B",
            "  Top processes",
            "    - PID: 1",
            "      Name: systemd",
            "      Username: root",
            "      RSS: 12.0 MiB",
            "      Memory: 0.1%",
        ]
    )


def test_renders_empty_list_as_unavailable() -> None:
    stats = replace(STATS, memory=replace(STATS.memory, top_processes=()))

    assert render_report(stats).endswith("  Top processes: n/a")
