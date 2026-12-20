import argparse
import json
from dataclasses import asdict

from ubuntu_server_stats.report import render_report
from ubuntu_server_stats.server_stats import get_server_stats


def main() -> None:
    parser = argparse.ArgumentParser(prog="server-stats", description="Show this server's stats")
    parser.add_argument("--json", action="store_true", help="print the stats as JSON")
    arguments = parser.parse_args()

    stats = get_server_stats()
    print(json.dumps(asdict(stats), indent=2) if arguments.json else render_report(stats))


if __name__ == "__main__":
    main()
