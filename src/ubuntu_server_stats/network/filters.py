VIRTUAL_INTERFACE_PREFIXES = ("lo", "veth", "br-", "docker", "virbr", "cni", "flannel")


def is_reportable_interface(name: str) -> bool:
    return not name.startswith(VIRTUAL_INTERFACE_PREFIXES)
