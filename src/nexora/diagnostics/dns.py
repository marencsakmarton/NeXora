from dataclasses import dataclass, field
import time
import ipaddress
import re

_DOMAIN_RE = re.compile(
    r"^(?=.{1,253}$)(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$"
)

import dns.resolver

@dataclass
class DnsResult:

    domain: str
    success: bool
    resolved_ips: list[str] = field(default_factory=list)
    server: str | None = None
    response_time_ms: float | None = None
    error_code: str | None = None
    error_message: str | None = None


def resolve_domain(domain: str, server: str | None = None, timeout: float = 2.0) -> DnsResult:

    if not domain or not _DOMAIN_RE.match(domain):
        return DnsResult(
            domain=domain,
            success=False,
            server=server,
            error_code="INVALID_DOMAIN",
            error_message="Invalid domain name",
        )

    if server is not None:
        try:
            ipaddress.ip_address(server)
        except ValueError:
            return DnsResult(
                domain=domain,
                success=False,
                server=server,
                error_code="INVALID_SERVER",
                error_message="Invalid server or IP address",
            )

    resolver = dns.resolver.Resolver()
    resolver.lifetime = timeout
    resolver.timeout = timeout
    if server:
        resolver.nameservers = [server]

    start = time.perf_counter()
    try:
        answers = resolver.resolve(domain, "A")
    except dns.resolver.NXDOMAIN:
        elapsed_ms = (time.perf_counter() - start) * 1000
        return DnsResult(
            domain=domain,
            success=False,
            server=server,
            response_time_ms=elapsed_ms,
            error_code="NXDOMAIN",
            error_message="Domain does not exist"
        )
    
    except dns.resolver.NoAnswer:
        elapsed_ms = (time.perf_counter() - start) * 1000
        return DnsResult(
            domain=domain,
            success=False,
            server=server,
            response_time_ms=elapsed_ms,
            error_code="NO_ANSWER",
            error_message="No A record found"
        )

    except dns.resolver.LifetimeTimeout:
        elapsed_ms = (time.perf_counter() - start) * 1000
        return DnsResult(
            domain=domain,
            success=False,
            server=server,
            response_time_ms=elapsed_ms,
            error_code="TIMEOUT",
            error_message="Query timed out"
        )

    except dns.resolver.NoNameservers:
        elapsed_ms = (time.perf_counter() - start) * 1000
        return DnsResult(
            domain=domain,
            success=False,
            server=server,
            response_time_ms=elapsed_ms,
            error_code="NO_NAMESERVERS",
            error_message="No nameservers available"
        )

    elapsed_ms = (time.perf_counter() - start) * 1000
    return DnsResult(
        domain=domain,
        success=True,
        resolved_ips=[r.address for r in answers],
        server=server,
        response_time_ms=elapsed_ms,
    )


