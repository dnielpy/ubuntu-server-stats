MODEL_NAME_KEY = "model name"


def parse_model_name(cpuinfo_text: str) -> str | None:
    for line in cpuinfo_text.splitlines():
        key, separator, value = line.partition(":")
        if separator and key.strip() == MODEL_NAME_KEY:
            return value.strip() or None
    return None
