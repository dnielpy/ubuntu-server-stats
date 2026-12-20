import json
from dataclasses import asdict

from ubuntu_server_stats import get_cpu_usage


def main() -> None:
    print(json.dumps({"cpu": asdict(get_cpu_usage())}, indent=2))


if __name__ == "__main__":
    main()
