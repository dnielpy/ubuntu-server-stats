from ubuntu_server_stats.actions.updates import (
    PendingUpdate,
    parse_reboot_required_packages,
    parse_upgradable_packages,
)

APT_LIST_OUTPUT = (
    "Listing...\n"
    "accountsservice/noble-updates,noble-security 23.13.9-2ubuntu6.1 amd64"
    " [upgradable from: 23.13.9-2ubuntu6]\n"
    "acl/noble-updates 2.3.2-1build1.1 amd64 [upgradable from: 2.3.2-1build1]\n"
)


def test_parses_upgradable_packages_and_flags_security_ones() -> None:
    assert parse_upgradable_packages(APT_LIST_OUTPUT) == (
        PendingUpdate("accountsservice", "23.13.9-2ubuntu6", "23.13.9-2ubuntu6.1", security=True),
        PendingUpdate("acl", "2.3.2-1build1", "2.3.2-1build1.1", security=False),
    )


def test_parses_localized_apt_output() -> None:
    spanish_output = (
        "Listando...\nacl/noble-updates 2.3.2-1build1.1 amd64 [actualizable desde: 2.3.2-1build1]\n"
    )

    assert parse_upgradable_packages(spanish_output) == (
        PendingUpdate("acl", "2.3.2-1build1", "2.3.2-1build1.1", security=False),
    )


def test_returns_empty_when_everything_is_up_to_date() -> None:
    assert parse_upgradable_packages("Listing...\n") == ()


def test_lists_each_package_requiring_reboot_once() -> None:
    assert parse_reboot_required_packages("linux-base\nlibc6\nlinux-base\n\n") == (
        "linux-base",
        "libc6",
    )
