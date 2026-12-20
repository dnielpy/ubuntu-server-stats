from ubuntu_server_stats.cpu.temperature import get_cpu_temperatures


def test_reads_real_machine_temperatures_when_available() -> None:
    temperatures = get_cpu_temperatures()

    assert all(temperature.label for temperature in temperatures)
