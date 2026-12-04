DANGEROUS_PORTS = (22, 3389)
PUBLIC_CIDRS_V4 = {"0.0.0.0/0"}
PUBLIC_CIDRS_V6 = {"::/0"}


def _is_exposed_to_internet(permission: dict) -> bool:
    v4_ranges = permission.get("ipv4Ranges") or permission.get("ipRanges") or []
    v6_ranges = permission.get("ipv6Ranges") or []

    has_public_v4 = any(
        (r.get("cidrIp") if isinstance(r, dict) else r) in PUBLIC_CIDRS_V4
        for r in v4_ranges
    )
    has_public_v6 = any(
        (r.get("cidrIpv6") if isinstance(r, dict) else r) in PUBLIC_CIDRS_V6
        for r in v6_ranges
    )
    return has_public_v4 or has_public_v6


def _get_exposed_ports(permission: dict) -> list[str]:
    protocol = str(permission.get("ipProtocol", ""))
    if protocol == "-1":
        return ["ALL(-1)"]

    from_port = permission.get("fromPort")
    to_port = permission.get("toPort")
    if from_port is None or to_port is None:
        return []

    return [str(port) for port in DANGEROUS_PORTS if from_port <= port <= to_port]


def evaluate(config_item: dict, rule_parameters: dict) -> tuple[str, str]:
    config = config_item.get("configuration") or {}
    permissions = config.get("ipPermissions") or []

    violations = []
    for perm in permissions:
        if not _is_exposed_to_internet(perm):
            continue
        violations.extend(_get_exposed_ports(perm))

    if violations:
        unique_ports = ", ".join(sorted(set(violations)))
        return (
            "NON_COMPLIANT",
            f"Security Group allows unrestricted internet access (0.0.0.0/0 or ::/0) on sensitive ports: {unique_ports}.",
        )

    return "COMPLIANT", "Security Group does not expose port 22 or 3389 to the internet."