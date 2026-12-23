from __future__ import annotations

import socket


def resolve_hostname(ip: str, timeout: float = 0.5) -> str | None:
    """Visszaadja az IP hostnevét, vagy None-t, ha nem oldható fel."""
    old_timeout = socket.getdefaulttimeout()
    try:
        socket.setdefaulttimeout(timeout)
        hostname, _, _ = socket.gethostbyaddr(ip)
        return hostname
    except (OSError, socket.herror, socket.gaierror):
        return None
    finally:
        socket.setdefaulttimeout(old_timeout)

        