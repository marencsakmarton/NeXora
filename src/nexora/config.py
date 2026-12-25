"""YAML konfiguráció betöltése és alap ellenőrzése."""

from pathlib import Path
from typing import Any

import yaml

DEFAULT_CONFIG_PATH = Path("config/config.yaml")

REQUIRED_SECTIONS = (
    "app",
    "database",
    "network",
    "ping",
    "ports",
    "dns",
    "monitor",
    "alerts",
    "web",
)

class ConfigError(Exception):
    """A konfiguráció hiányzik, hibás vagy hiányos."""

def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Betölti és ellenőrzi a YAML konfigurációt.
    
    Visszaad: a konfiguráció tartalma szótárként.
    Hibánál ConfigError-t dob, érthető magyar üzenettel.
    """

    config_path = Path(path) if path is not None else DEFAULT_CONFIG_PATH

    if not config_path.is_file():
        raise ConfigError(
            f"A konfigurációs fájl nem található: {config_path}\n"
            "Másold le a példát: cp config/config.example.yaml config/config.yaml"
        )
    
    try:
        with config_path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as exc:
        raise ConfigError(
            f"A konfigurációs fájl nem olvasható: {config_path}\n{exc}"
        ) from exc

    except OSError as exc:
        raise ConfigError(
            f"A konfigurációs fájl nem olvasható: {config_path}\n{exc}"
        ) from exc

    if not isinstance(data, dict):
        raise ConfigError(
            f"A konfigurációs fájl üres vagy hibás szerkezetű: {config_path}"
        )

    missing = [name for name in REQUIRED_SECTIONS if name not in data]
    if missing:
        raise ConfigError(
            f"Hiányzó szakasz a(z) {config_path} fájlban: {', '.join(missing)}"
        )

    for name in REQUIRED_SECTIONS:
        if not isinstance(data[name], dict):
            raise ConfigError(
                f"A(z) '{name}' szakasz nem kulcs-érték szerkezetű: {config_path}"
            )

    ping_cfg = data["ping"]
    for key in ("count", "timeout_sec"):
        value = ping_cfg.get(key)
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ConfigError(
                f"A(z) 'ping.{key}' értéke pozitív egész szám kell legyen: {config_path}"
            )
    return data