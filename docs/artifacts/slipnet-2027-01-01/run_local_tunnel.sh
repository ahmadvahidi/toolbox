#!/bin/bash
# Local end-to-end proof of the SlipNet CLI: dnstt-server (SlipGate build) on
# 127.0.0.1:5353/udp -> SOCKS5 upstream -> real HTTPS via the SlipNet SOCKS5.
set -u
D=~/slipnet-test
cd "$D" || exit 1

[ -f server.key ] || ./dnstt-server -gen-key -privkey-file server.key -pubkey-file server.pub
PUB=$(cat server.pub)
echo "pubkey=$PUB"

# slipnet:// URI: v|dnstt|name|domain|resolvers|auth|keepalive|cc|port|host|gso|pubkey
URI="slipnet://$(printf '1|dnstt|localtest|t.example.com||0|0|bbr|1081|127.0.0.1|0|%s' "$PUB" | base64 -w0)"
echo "$URI" > uri.txt
echo "uri_len=${#URI}"

pkill -f socks5_upstream.py 2>/dev/null
pkill -f 'dnstt-server' 2>/dev/null
pkill -f 'slipnet --direct' 2>/dev/null
sleep 1

python3 /mnt/c/Users/Administrator/AppData/Local/hermes/workspace/slipnet/test/socks5_upstream.py 1080 > upstream.log 2>&1 &
UP=$!
./dnstt-server -privkey-file server.key t.example.com 127.0.0.1:5353 127.0.0.1:1080 > dnstt.log 2>&1 &
SRV=$!
sleep 2

./slipnet --direct --dns 127.0.0.1:5353 --port 1081 "$URI" > client.log 2>&1 &
CLI=$!
for i in $(seq 1 20); do
  (echo > /dev/tcp/127.0.0.1/1081) >/dev/null 2>&1 && break
  sleep 1
done

echo "--- client.log ---"; head -25 client.log
echo "--- curl via slipnet socks5 ---"
timeout 40 curl -s --max-time 35 --socks5-hostname 127.0.0.1:1081 https://ifconfig.me/ip; echo " curl_rc=$?"
echo "--- small payload test ---"
timeout 20 curl -s --max-time 15 --socks5-hostname 127.0.0.1:1081 -o /tmp/slipnet_probe.html -w 'http=%{http_code} bytes=%{size_download} time=%{time_total}\n' https://example.com/
echo "--- dnstt.log ---"; tail -5 dnstt.log
echo "--- upstream.log ---"; tail -5 upstream.log

kill $CLI $SRV $UP 2>/dev/null
