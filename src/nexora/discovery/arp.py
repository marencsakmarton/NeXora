"""ARP tábla kiolvasása: {ip: mac}."""

import re
import subprocess
import sys

def read_arp_table(timeout: int = 3) -> dict[str, str]:
    """Beolvassa az ARP táblát. Hiba esetén üres szórárt ad."""
    if sys.platform == "win32":
        cmd = ["arp", "-a"]
    else:
        cmd = ["ip", "neigh"]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return {}

    table: dict[str, str] = {}
    for line in result.stdout.splitlines():
        parts = line.split()
        if not parts:
            continue

        if sys.platform == "win32":
            #192.168.10.1 aa-bb-cc-dd-ee-ff dynamic
            if len(parts) >= 2 and re.fullmatch(
                r"([0-9a-fA-F]{2}-){5}[0-9a-fA-F]{2}", parts[1]
            ):
                table[parts[0]] = parts[1].replace("-", ":").lower()
        else:
            #192.168.10.1 dev wlan0 lladdr aa:bb:cc:dd:ee:ff REACHABLE
            if "lladdr" in parts:
                index = parts.index("lladdr")
                if index + 1 < len(parts):
                    table[parts[0]] = parts[index + 1].lower()

    return table
    