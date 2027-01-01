#!/bin/bash
# SlipNet CLI scanner against the local dnstt-server (DNS scan + E2E test).
set -u
D=~/slipnet-test
cd "$D" || exit 1
PUB=$(cat server.pub)
pkill -f socks5_upstream.py 2>/dev/null; pkill -f 'dnstt-server' 2>/dev/null
sleep 1
python3 /mnt/c/Users/Administrator/AppData/Local/hermes/workspace/slipnet/test/socks5_upstream.py 1080 > upstream.log 2>&1 &
./dnstt-server -privkey-file server.key t.example.com 127.0.0.1:5353 127.0.0.1:1080 > dnstt.log 2>&1 &
sleep 2
echo "=== DNS scan (single IP, local server :5353) ==="
timeout 60 ./slipnet scan --domain t.example.com --ip 127.0.0.1 --port 5353 --timeout 800 2>&1 | tail -15
echo "=== E2E only through local server ==="
timeout 90 ./slipnet scan --domain t.example.com --ip 127.0.0.1 --port 5353 --pubkey "$PUB" --e2e-only --e2e-timeout 20000 --e2e-url https://example.com/ 2>&1 | tail -20
kill %1 %2 2>/dev/null
