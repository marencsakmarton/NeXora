"""NeXora parancssori belépési pont (python -m nexora)."""

import argparse
import json
import sys
import time

from nexora import __version__
from nexora.config import DEFAULT_CONFIG_PATH, ConfigError, load_config
from nexora.diagnostics.ping import ping_host
from nexora.discovery.arp import read_arp_table
from nexora.discovery.hostname import resolve_hostname
from nexora.discovery.scanner import ping_sweep
from nexora.models import Device
from nexora.network import load_allowed_networks

from nexora.diagnostics.dns import resolve_domain
from nexora.diagnostics.ports import OPEN, SERVICES, parse_range, scan_ports


from nexora.storage.db import init_db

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
        default=None,
        help="küldött csomagok száma (alapértelmezés: a config ping.count)",
    )
    ping_parser.add_argument(
        "--timeout",
        type=int,
        default=None,
        help="várakozási idő másodpercben csomagonként (alapértelmezés: a config ping.timeout_sec)",
    )

    discover_parser = subparsers.add_parser(
        "discover", help="hálózatfelderítés ping sweep-pel"
    )
    discover_parser.add_argument(
        "--json",
        action="store_true",
        help="a találatok kiírása JSON formátumban",
    )

    dns_parser = subparsers.add_parser("dns", help="domain név feloldása")
    dns_parser.add_argument("domain", help="a feloldandó domain név")
    dns_parser.add_argument(
        "--server",
        default=None,
        help="a használandó DNS szerver IP címe (alapértelmezés: a config dns.server)",
    )

    ports_parser = subparsers.add_parser("ports", help="TCP port szkennelés")
    ports_parser.add_argument("ip", help="a célpont IP címe")
    ports_parser.add_argument(
        "--range",
        default=None,
        help="porttartomány, pl.1-1024 (alapértelmezés: a config ports.default_range)",
    )

    db_parser = subparsers.add_parser("db", help="Adatbázis kezelése")
    db_sub = db_parser.add_subparsers(dest="db_command")
    db_sub.add_parser("init", help="Adatbázis és táblák létrehozása")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"Hiba: {exc}", file=sys.stderr)
        return 1

    if args.command == "ping":
        ping_cfg = config.get("ping", {})
        count = args.count if args.count is not None else int(ping_cfg.get("count", 1))
        timeout = (
            args.timeout
            if args.timeout is not None
            else int(ping_cfg.get("timeout_sec", 1))
        )
        result = ping_host(args.target, count=count, timeout=timeout)
        if not result.success:
            print(f"Hiba: {result.error or 'nincs válasz'}", file=sys.stderr)
            return 1

        rtt_min = f"{result.rtt_min_ms:.2f}" if result.rtt_min_ms is not None else "?"
        rtt_avg = f"{result.rtt_avg_ms:.2f}" if result.rtt_avg_ms is not None else "?"
        rtt_max = f"{result.rtt_max_ms:.2f}" if result.rtt_max_ms is not None else "?"
        print(f"{result.target}: {result.status}")
        print(f"  Csomagok: {result.sent} küldve, {result.received} fogadva")
        print(f"  Veszteség: {result.packet_loss_pct:.0f}%")
        print(f"  RTT: min {rtt_min} ms, átlag {rtt_avg} ms, max {rtt_max} ms")
        return 0

    if args.command == "discover":
        try:
            networks = load_allowed_networks(config)
        except ConfigError as exc:
            print(f"Hiba: {exc}", file=sys.stderr)
            return 1

        all_devices: list[Device] = []
        for network in networks:
            if not args.json:
                print(f"Hálózat: {network} - címek: {network.num_addresses - 2}")
            start = time.perf_counter()
            alive = ping_sweep(network)
            time.sleep(0.5)
            arp = read_arp_table()
            elapsed = time.perf_counter() - start

            devices = []
            for ip in alive:
                device = Device(
                    ip=ip,
                    mac=arp.get(ip),
                    hostname=resolve_hostname(ip),
                )
                devices.append(device)
            all_devices.extend(devices)

            if not args.json:
                for device in devices:
                    mac = device.mac or "ismeretlen MAC"
                    hostname = device.hostname or "ismeretlen név"
                    print(f" {device.ip} online - {mac} - {hostname}")
                if not devices:
                    print(" nincs találat")
                print(f"Kész: {len(devices)} online, {elapsed:.1f} s")

        if args.json:
            print(json.dumps(
                all_devices,
                ensure_ascii=False,
                indent=2,
                default=lambda o: o.isoformat() if hasattr(o, "isoformat") else str(o),
            ))
        return 0

    if args.command == "dns":
        dns_cfg = config.get("dns", {})
        server = args.server if args.server is not None else dns_cfg.get("server")
        timeout = float(dns_cfg.get("timeout_sec", 2))
        result = resolve_domain(args.domain, server=server, timeout=timeout)
        if not result.success:
            print(f"Hiba: {result.error_code} - {result.error_message}", file=sys.stderr)
            return 1

        server_text = result.server or "rendszer szerver"
        print(f"{result.domain} -> {', '.join(result.resolved_ips)}")
        print(f"  Szerver: {server_text}")
        print(f"  Válaszidő: {result.response_time_ms:.1f} ms")
        return 0

    if args.command == "ports":
        ports_cfg = config.get("ports", {})
        allowed = ports_cfg.get("allowed_targets", [])
        timeout = float(ports_cfg.get("timeout_sec", 0.5))
        max_ports = int(ports_cfg.get("max_ports", 64))
        default_range = str(ports_cfg.get("default_range", "1-1024"))

        if args.ip not in allowed:
            print(f"Hiba: a célpont nem engedélyezett: {args.ip}", file=sys.stderr)
            return 1

        range_text = args.range if args.range else default_range
        try:
            port_list = parse_range(range_text, max_ports=max_ports)
        except ValueError as exc:
            print(f"Hiba: {exc}", file=sys.stderr)
            return 1

        results = scan_ports(args.ip, port_list, max_ports=max_ports, timeout=timeout)

        print(f"Célpont: {args.ip}, portok: {len(port_list)}")
        print(f"{'PORT': <7}{'ÁLLAPOT': <10}SZOLGÁLTATÁS")
        for result in results:
            service = SERVICES.get(result.port, "")
            print(f"{result.port:<7}{result.state:<10}{service}")

        open_count = sum(1 for r in results if r.state == OPEN)
        print(f"Nyitott portok: {open_count}")
        return 0


    if args.command == "db":
        if args.db_command == "init":
            db_path = config["database"]["path"]
            conn = init_db(db_path)
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
            ).fetchall()
            conn.close()
            tables = [r["name"] for r in rows]
            print(f"Adatbázis kész: {db_path}")
            print(f"Táblák ({len(tables)}): {', '.join(tables)}")
            return 0
        print("Használat: pyhton -m nexora db init")
        return 1


    version = config["app"].get("version", __version__)
    print(f"NeXora {version} - konfiguráció betöltve: {args.config}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())