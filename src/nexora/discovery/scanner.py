import concurrent.futures
from ipaddress import IPv4Network
from nexora.diagnostics.ping import ping_host

def ping_sweep(network: IPv4Network, workers: int = 32) -> list[str]:
    futures = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        for ip in network.hosts():
            f = executor.submit(ping_host, str(ip))
            futures.append((f, str(ip)))
    
    alive = []

    for f, ip in futures:
        result = f.result()
        if result.success:
            alive.append(ip)
    
    return sorted(alive)

    
