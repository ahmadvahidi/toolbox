#!/bin/bash
# SlipNet CLI (Linux build, v2.5.3) in WSL against the live dnstm VayDNS tunnel
# `dns1` on DE1 (t.localhost1203.de, queried directly at DE1:53 - no NS delegation yet).
set -u
T=~/slipnet-test
cd "$T" || exit 1
PUB=7661db135a1a173ef9b76e71f703fb712663cb78f715ce869a84ab4cda8b404c
PW=$(cat /mnt/c/Users/Administrator/AppData/Local/hermes/workspace/slipnet/test/dc1_socks_pass.txt)

fields=("1" "vaydns" "dns1-de1" "t.localhost1203.de" "" "0" "2" "bbr" "1081" "127.0.0.1" "0" "$PUB" "dnstm" "$PW")
for i in $(seq 14 40); do fields+=(""); done
fields+=("0" "txt" "" "" "10" "2" "" "" "")
join=$(IFS='|'; echo "${fields[*]}")
URI="slipnet://$(printf '%s' "$join" | base64 -w0)"

pkill -f './slipnet --dns' 2>/dev/null; sleep 1
./slipnet --dns 94.176.237.174:53 --port 1081 "$URI" > client_de1.log 2>&1 &
sleep 3
for i in $(seq 1 15); do (echo > /dev/tcp/127.0.0.1/1081) >/dev/null 2>&1 && break; sleep 1; done
echo "--- client_de1.log ---"; head -22 client_de1.log
echo "--- ip via tunnel ---"
timeout 40 curl -s --max-time 35 --socks5-hostname 127.0.0.1:1081 https://api.ipify.org; echo " rc=$?"
echo "--- example.com ---"
timeout 30 curl -s --max-time 25 --socks5-hostname 127.0.0.1:1081 -o /dev/null -w 'http=%{http_code} bytes=%{size_download} time=%{time_total}\n' https://example.com/
echo "--- 512 KB ---"
timeout 120 curl -s --max-time 110 --socks5-hostname 127.0.0.1:1081 -o /dev/null -w 'http=%{http_code} bytes=%{size_download} time=%{time_total}s speed=%{speed_download}B/s\n' 'https://speed.cloudflare.com/__down?bytes=524288'
pkill -f './slipnet --dns' 2>/dev/null
