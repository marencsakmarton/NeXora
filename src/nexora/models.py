from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


def _now() -> datetime:
    return datetime.now()



@dataclass
class Device:
    ip: str
    mac: str | None = None
    hostname: str | None = None
    status: str = "online"
    device_type: str | None = None
    is_known: bool = False
    first_seen: datetime = field(default_factory=_now)
    last_seen: datetime = field(default_factory=_now)
    