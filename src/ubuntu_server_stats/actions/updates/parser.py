import re

from ubuntu_server_stats.actions.updates.models import PendingUpdate

UPGRADABLE_LINE = re.compile(
    r"(?P<name>[^/\s]+)/(?P<suites>\S+)\s+(?P<new_version>\S+)\s+\S+\s+\[[^:\]]+:\s*(?P<current_version>[^\]]+)\]"
)
SECURITY_SUITE_SUFFIX = "-security"


def parse_upgradable_packages(apt_list_output: str) -> tuple[PendingUpdate, ...]:
    return tuple(
        PendingUpdate(
            name=match["name"],
            current_version=match["current_version"].strip(),
            new_version=match["new_version"],
            security=any(
                suite.endswith(SECURITY_SUITE_SUFFIX) for suite in match["suites"].split(",")
            ),
        )
        for match in map(UPGRADABLE_LINE.fullmatch, apt_list_output.splitlines())
        if match is not None
    )


def parse_reboot_required_packages(pkgs_file_text: str) -> tuple[str, ...]:
    return tuple(
        dict.fromkeys(line.strip() for line in pkgs_file_text.splitlines() if line.strip())
    )
