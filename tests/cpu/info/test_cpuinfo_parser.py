from ubuntu_server_stats.cpu.info import parse_model_name

CPUINFO_SAMPLE = """\
processor\t: 0
vendor_id\t: GenuineIntel
model name\t: Intel(R) Celeron(R) CPU N3060 @ 1.60GHz
cpu MHz\t\t: 1600.000

processor\t: 1
model name\t: Intel(R) Celeron(R) CPU N3060 @ 1.60GHz
"""


def test_parses_model_name_from_first_processor() -> None:
    assert parse_model_name(CPUINFO_SAMPLE) == "Intel(R) Celeron(R) CPU N3060 @ 1.60GHz"


def test_returns_none_when_model_name_is_missing() -> None:
    assert parse_model_name("processor\t: 0\nvendor_id\t: GenuineIntel\n") is None


def test_returns_none_when_model_name_is_empty() -> None:
    assert parse_model_name("model name\t:\n") is None
