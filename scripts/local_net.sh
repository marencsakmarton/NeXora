#!/usr/bin/env bash
# NeXora - helyi hálózat gyors felmérés (IP, alhálózat, gateway).
# Használat: bash scripts/local_net.sh

set -euo pipefail

echo "===  IPv4 Címek ==="
ip -4 addr show | grep -w inet || true

echo
echo "=== Alampértelmezett útvonal (gateway) ==="
ip route | grep default || true

echo
echo "=== Tipp ==="
echo "A saját IP-t és az alhálózatot (pl. 192.168.1.42/24 -> 192.168.1.0/24)"
echo "írd be a config/config.yaml network.allowed_cidrs listába."

