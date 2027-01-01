#!/bin/bash
# Throughput measurement through the local SlipNet DNSTT tunnel (loopback).
set -u
D=~/slipnet-test
cd "$D" || exit 1
PUB=$(cat server.pub)
URI="slipnet://$(printf '1|dnstt|localtest|t.example.com||0|0|bbr|1081|127.0.0.1|0|%s' "$PUB" | base64 -w0)"

pkill -f socks5_upstream.py 2>/dev/null; pkill -f 'dnstt-server' 2>/dev/null; pkill -f 'slipnet --direct' 2>/dev/null
sleep 1
python3 /mnt/c/Users/Administrator/AppData/Local/hermes/workspace/slipnet/test/socks5_upstream.py 1080 > upstream.log 2>&1 &
./dnstt-server -privkey-file server.key t.example.com 127.0.0.1:5353 127.0.0.1:1080 > dnstt.log 2>&1 &
sleep 2
./slipnet --direct --dns 127.0.0.1:5353 --port 1081 "$URI" > client.log 2>&1 &
for i in $(seq 1 20); do (echo > /dev/tcp/127.0.0.1/1081) >/dev/null 2>&1 && break; sleep 1; done

echo "--- 1 MB download through tunnel (speed.cloudflare.com, 5 tries x 100KB) ---"
for i in 1 2 3; do
  timeout 90 curl -s --max-time 85 --socks5-hostname 127.0.0.1:1081 \
    -o /tmp/dl.bin -w 'run '"$i"': http=%{http_code} bytes=%{size_download} time=%{time_total}s speed=%{speed_download}B/s\n' \
    'https://speed.cloudflare.com/__down?bytes=100000'
done
echo "--- 512 KB ---"
timeout 120 curl -s --max-time 110 --socks5-hostname 127.0.0.1:1081 \
  -o /tmp/dl2.bin -w 'http=%{http_code} bytes=%{size_download} time=%{time_total}s speed=%{speed_download}B/s\n' \
  'https://speed.cloudflare.com/__down?bytes=524288'
kill %1 %2 %3 2>/dev/null
