from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import errno
import socket

SERVICES = {
    21: "ftp",
    22: "ssh",
    23: "telnet",
    25: "smtp",
    53: "dns",
    80: "http",
    110: "pop3",
    143: "imap",
    443: "https",
    445: "smb",
    3306: "mysql",
    3389: "rdp",
    5432: "postgres",
    8080: "http-alt", 
}

OPEN = "open"
CLOSED = "closed"
FILTERED = "filtered"


@dataclass
class PortResult:
    port: int
    state: str
    service: str | None = None


def check_port(host: str, port: int, timeout: float = 0.5) -> PortResult:
    service = SERVICES.get(port)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        code = sock.connect_ex((host, port))
    except OSError:
        code = -1
    finally:
        sock.close()

    if code == 0:
        state = OPEN
    elif code == errno.ECONNREFUSED:
        state = CLOSED
    else:
        state = FILTERED

    return PortResult(port=port, state=state, service=service)


def scan_ports(
    host: str,
    ports: list[int],
    max_ports: int = 64,
    timeout: float = 0.5,
) -> list[PortResult]:
    """Scan the given ports on host. The list is cut to max_prts."""
    if max_ports < 1:
        max_ports = 1
    targets = ports[:max_ports]

    results: list[PortResult] = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(check_port, host, port, timeout) for port in targets]
        for future in futures:
            results.append(future.result())

    results.sort(key=lambda r: r.port)
    return results


def parse_range(range_text: str, max_ports: int = 64) -> list[int]:
    """Parse '80', '1-1024' or '22,80,443'. Return a list cut to max_ports."""
    ports: list[int] = []
    for part in range_text.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_text, _, end_text = part.partition("-")
            try:
                start = int(start_text)
                end = int(end_text)
            except ValueError:
                raise ValueError(f"hibás tartomány: {range_text}")
            if start < 0 or end > 65535 or start > end:
                raise ValueError(f"hibás tartomány: {range_text}")
            ports.extend(range(start, end + 1))
        else:
            try:
                port = int(part)
            except ValueError:
                raise ValueError(f"hibás tartomány: {range_text}")
            if port < 0 or port > 65535:
                raise ValueError(f"hibás tartomány: {range_text}")
            ports.append(port)

    if max_ports < 1:
        max_ports = 1
    return ports[:max_ports]