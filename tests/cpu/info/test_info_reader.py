from pathlib import Path

from ubuntu_server_stats.cpu.info import get_cpu_info


def test_reads_model_name_from_cpuinfo_file(tmp_path: Path) -> None:
    cpuinfo_path = tmp_path / "cpuinfo"
    cpuinfo_path.write_text("model name\t: Test CPU 3000\n")

    assert get_cpu_info(cpuinfo_path).model_name == "Test CPU 3000"


def test_model_name_is_none_when_cpuinfo_file_is_missing(tmp_path: Path) -> None:
    assert get_cpu_info(tmp_path / "missing").model_name is None


def test_reads_real_machine_hardware() -> None:
    info = get_cpu_info()

    assert info.architecture
    assert info.logical_cores is None or info.logical_cores >= 1
    assert info.frequency is None or info.frequency.current_mhz > 0
