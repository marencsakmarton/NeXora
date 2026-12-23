"""NeXora parancssori belépési pont (python -m nexora)."""

import argparse
import sys
import time

from nexora import __version__
from nexora.config import DEFAULT_CONFIG_PATH, ConfigError, load_config
from nexora.diagnostics.ping import ping_host
from nexora.discovery.scanner import ping_sweep
from nexora.network import load_allowed_networks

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

    subparsers = parser.add_subparsers(dest="command")
    ping_parser = subparsers.add_parser("ping", help="egy cím pingelése")
    ping_parser.add_argument("target", help="a pingelhető cím vagy hosztnév")
    ping_parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="küldött csomagok száma (alapértelmezés: 1)",
    )
    ping_parser.add_argument(
        "--timeout",
        type=int,
        default=1,
        help="várakozási idő másodpercben csomagonként (alapértelmezés: 1)",
    )

    subparsers.add_parser("discover", help="hálózatfelderítés ping sweep-pel")

    return parser

def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "ping":
        result = ping_host(args.target, count=args.count, timeout=args.timeout)
        if result.success:
            rtt = f"{result.rtt_ms:.2f}" if result.rtt_ms is not None else "?"
            print(
                f"{result.target} online - RTT: {rtt} ms, "
                f"veszteség: {result.packet_loss_pct:.0f}%"
            )
            return 0
        print(f"Hiba: {result.error or 'nincs válasz'}", file=sys.stderr)
        return 1

    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"Hiba: {exc}", file=sys.stderr)
        return 1

    if args.command == 'discover':
        try:
            networks = load_allowed_networks(config)
        except ConfigError as exc:
            print(f"Hiba: {exc}", file=sys.stderr)
            return 1

        for network in networks:
            print(f"Hálózat: {network} - címek: {network.num_addresses - 2}")
            start = time.perf_counter()
            alive = ping_sweep(network)
            elapsed = time.perf_counter() - start
            for ip in alive:
                print(f" {ip} online")
            if not alive:
                print(" nincs találat")
            print(f"Kész: {len(alive)} online, {elapsed:.1f} s")
        return 0

    version = config["app"].get("version", __version__)
    print(f"NeXora {version} - konfiguráció betöltve: {args.config}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
    