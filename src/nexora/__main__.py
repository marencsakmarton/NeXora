"""NeXora parancssori belépési pont (python -m nexora)."""

import argparse
import sys

from nexora import __version__
from nexora.config import DEFAULT_CONFIG_PATH, ConfigError, load_config

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nexora",
        description="NeXora - hálózati monitorozó és diagnosztikai rendszer",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"NeXora {__version__}",
    )
    parser.add_argument(
        "--config",
        default=str(DEFAULT_CONFIG_PATH),
        metavar="FÁJL",
        help="a konfigurációs fájl helye: (alapértelmezés: config/config.yaml)",
    )
    return parser

def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"Hiba: {exc}", file=sys.stderr)
        return 1

    version = config["app"].get("version", __version__)
    print(f"NeXora {version} - konfiguráció betöltve: {args.config}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
    