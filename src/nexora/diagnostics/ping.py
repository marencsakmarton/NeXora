"""Ping diagnosztika: hoszt elérhetőség és RTT mérése."""

import platform
import re
import subprocess
from dataclasses import dataclass

DEFAULT_COUNT = 1
DEFAULT_TIMEOUT = 1

@dataclass
class PingResult:
    """Egy ping mérés eredménye."""

    target: str
    success: bool
    rtt_ms: float | None = None
    packet_loss_pct: float = 100.0
    error: str | None = None

def _build_command(target: str, count: int, timeout: int) -> list[str]:
    """Összeállítja a ping parancsot a rendszernek megfelelően."""
    if platform.system() == "Windows":
        return ["ping", "-n", str(count), "-w", str(timeout * 1000), target]
    return ["ping", "-c", str(count), "-W", str(timeout), target]


def _parse_rtt(output: str) -> float | None:
    """Kiolvassa az első RTT értéket miliszekundumban."""
    match = re.search(r"time\s*[=<]\s*([\d.]+)\s*ms", output, re.IGNORECASE)
    if match is None:
        return None
    return float(match.group(1))


def _parse_loss(output: str) -> float | None:
    """Kiolvassa a csomagvesztés százalékát."""
    match = re.search(r"([\d.]+)%\s*(?:packet\s*)?loss", output, re.IGNORECASE)
    if match is None:
        return None
    return float(match.group(1))


def ping_host(
    target: str,
    count: int = DEFAULT_COUNT,
    timeout: int = DEFAULT_TIMEOUT,
) -> PingResult:
    """Pingeli a megadott címet és értelmes eredménnyel tér vissza."""

    """Soha nem dob kivételt: hibánál success=False és error üzenet lesz az eredmény."""
    command = _build_command(target, count, timeout)
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=count * timeout + 2,
            check=False,
        )
    except FileNotFoundError:
        return PingResult(
            target=target,
            success=False,
            error="A ping program nem található.",
    )
    except subprocess.TimeoutExpired:
        return PingResult(
            target=target,
            success=False,
            error=f"Nincs válasz időben: {target}",
        )
    except OSError as exc:
        return PingResult(
            target=target,
            success=False,
            error=f"A ping nem indítható: {exc}",
        )

    output = f"{completed.stdout}\n{completed.stderr}"
    loss = _parse_loss(output)
    rtt = _parse_rtt(output)
    success = completed.returncode == 0 and (loss is None or loss < 100.0)

    if success:
        return PingResult(
            target=target,
            success=True,
            rtt_ms=rtt,
            packet_loss_pct=loss if loss is not None else 0.0,
            error=None,
        )

    return PingResult(
        target=target,
        success=False,
        rtt_ms=rtt,
        packet_loss_pct=loss if loss is not None else 100.0,
        error=f"Nincs válasz: {target}."
    )