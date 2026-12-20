from dataclasses import replace

from ubuntu_server_stats import CpuInfo, CpuStats, CpuUsage, ServerStats, render_report
from ubuntu_server_stats.cpu import CpuFrequency, CpuTemperature, ProcessCpuUsage
from ubuntu_server_stats.disk import DiskIoRate, DiskStats, PartitionUsage, ProcessIoRate
from ubuntu_server_stats.memory import (
    MemoryStats,
    ProcessMemoryUsage,
    RamBreakdown,
    RamUsage,
    SwapUsage,
)
from ubuntu_server_stats.network import InterfaceIoRate, InterfaceStatus, NetworkStats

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
    disk=DiskStats(
        partitions=(
            PartitionUsage(
                device="/dev/sda2",
                mountpoint="/",
                fstype="ext4",
                total_bytes=100 * GIB,
                used_bytes=40 * GIB,
                free_bytes=60 * GIB,
                usage_percent=40.0,
            ),
        ),
        io=(
            DiskIoRate(
                name="sda",
                read_bytes_per_second=2 * MIB,
                write_bytes_per_second=512.0,
                busy_percent=None,
            ),
        ),
        top_processes=(
            ProcessIoRate(
                pid=420,
                name="postgres",
                username="postgres",
                read_bytes_per_second=0.0,
                write_bytes_per_second=MIB,
            ),
        ),
    ),
    network=NetworkStats(
        interfaces=(
            InterfaceStatus(name="eth0", up=True, speed_mbps=1000, duplex="full", mtu=1500),
            InterfaceStatus(name="wlo1", up=False, speed_mbps=None, duplex=None, mtu=1500),
        ),
        io=(
            InterfaceIoRate(
                name="eth0", received_bytes_per_second=3 * MIB, sent_bytes_per_second=256.0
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
            "Disk",
            "  Partitions",
            "    - Device: /dev/sda2",
            "      Mountpoint: /",
            "      Fstype: ext4",
            "      Total: 100.0 GiB",
            "      Used: 40.0 GiB",
            "      Free: 60.0 GiB",
            "      Usage: 40.0%",
            "  I/O",
            "    - Name: sda",
            "      Read: 2.0 MiB/s",
            "      Write: 512.0 B/s",
            "      Busy: n/a",
            "  Top processes",
            "    - PID: 420",
            "      Name: postgres",
            "      Username: postgres",
            "      Read: 0.0 B/s",
            "      Write: 1.0 MiB/s",
            "Network",
            "  Interfaces",
            "    - Name: eth0",
            "      Up: yes",
            "      Speed: 1000 Mbps",
            "      Duplex: full",
            "      MTU: 1500",
            "    - Name: wlo1",
            "      Up: no",
            "      Speed: n/a",
            "      Duplex: n/a",
            "      MTU: 1500",
            "  I/O",
            "    - Name: eth0",
            "      Received: 3.0 MiB/s",
            "      Sent: 256.0 B/s",
        ]
    )


def test_renders_empty_list_as_unavailable() -> None:
    stats = replace(STATS, network=replace(STATS.network, io=()))

    assert render_report(stats).endswith("  I/O: n/a")
