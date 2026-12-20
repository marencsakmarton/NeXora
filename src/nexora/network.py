"""Hálózati tartományok betöltése és ellenőrzése. """

from ipaddress import IPv4Network
from typing import Any

from nexora.config import ConfigError


def load_allowed_networks(config: dict[str, Any]) -> list[IPv4Network]:
    """Betölti az engedélyezett alhálózatokat a konfigurációból."""
    network = config["network"]
    raw_cidrs = network.get("allowed_cidrs", [])

    if not isinstance(raw_cidrs, list):
        raise ConfigError(
            "A network.allowed_cidrs nem lista: config/config.yaml"
        )

    allow_public = network.get("allow_public", False)
    max_hosts = network.get("max_hosts", 254)

    networks: list[IPv4Network] = []
    for cidr in raw_cidrs:
        try:
            target = IPv4Network(cidr, strict=True)
        except (ValueError, TypeError) as exc:
            raise ConfigError(
                f"Érvénytelen CIDR a network.allowed_cidrs listában: {cidr!r} ({exc})"
            ) from exc

        if not target.is_private and not allow_public:
            raise ConfigError(
                f"A(z) {target} nem privát tartomány. "
                "Csak saját hálózat használható, vagy állítsd az allow_public értékét true-ra."
            )

        if target.num_addresses - 2 > max_hosts:
            raise ConfigError(
                f"A(z) {target} túl nagy tartomány: "
                f"{target.num_addresses - 2} hoszt, a legnagyobb engedélyezett {max_hosts}."
            )

        networks.append(target)

    return networks