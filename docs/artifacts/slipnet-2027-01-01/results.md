# SlipNet — local run evidence (2027-01-01)

Repo: anonvector/SlipNet · AGPL-3.0 · 1,651★ · created 2026-02-01 · pushed 2026-11-03 · release v2.5.6 (APKs), v2.5.3 (last release with CLI binaries).

## What was run (all on this box, WSL2 Ubuntu, 127.0.0.1 only)

| Component | Source | Result |
|---|---|---|
| slipnet CLI (Windows) | release v2.5.3 `slipnet-windows-amd64.exe`, 11,692,032 B, sha256 cfac92a6…a912 | `--version` → `slipnet v2.5.3`, rc=0 |
| slipnet CLI (Linux) | release v2.5.3 `slipnet-linux-amd64`, 2,967,336 B | connects, runs scanner |
| dnstt-server | SlipGate v1.6.8 `dnstt-server-linux-amd64`, 5,111,992 B | listens `127.0.0.1:5353/udp`, effective MTU 932 |
| upstream | `socks5_upstream.py` (minimal no-auth SOCKS5, 127.0.0.1:1080) | relays CONNECT |

Keypair generated with `./dnstt-server -gen-key` (private key stayed in WSL home, not in this repo).
Profile URI built per `cli/main.go parseURI` field order: `1|dnstt|localtest|t.example.com||0|0|bbr|1081|127.0.0.1|0|<pubkey>` base64.

## End-to-end tunnel (DNSTT over UDP, direct/authoritative mode)

```
./dnstt-server -privkey-file server.key t.example.com 127.0.0.1:5353 127.0.0.1:1080
./slipnet --direct --dns 127.0.0.1:5353 --port 1081 'slipnet://…'
curl --socks5-hostname 127.0.0.1:1081 https://ifconfig.me/ip      → 92.209.42.104  (rc=0)
curl --socks5-hostname 127.0.0.1:1081 https://example.com/         → http=200 577 bytes time=0.186s
```

## Throughput (100 KB from speed.cloudflare.com through the tunnel, loopback)

```
run 1: http=200 bytes=100000 time=0.245s  speed=407,832 B/s   (~400 KB/s)
run 2: http=200 bytes=100000 time=2.361s  speed= 42,351 B/s
run 3: http=200 bytes=100000 time=15.262s speed=  6,552 B/s
512 KB: http=200 bytes=524288 time=13.607s speed= 38,531 B/s   (~300 kbit/s)
```
Wide spread on loopback; a real path through an ISP recursive resolver will be lower.

## Built-in scanner

```
slipnet scan --domain t.example.com --ip 127.0.0.1 --port 5353 --timeout 800
  127.0.0.1   5/6   0ms   NS→A✗ TXT✓ RND✓ DPI✓ EDNS✓(1232) NXD✓
slipnet scan --domain t.example.com --ip 127.0.0.1 --port 5353 --pubkey <pub> --e2e-only --e2e-url https://example.com/
  127.0.0.1  TUNNEL 51ms  HTTP 0ms  20000ms  FAIL timeout
```
The E2E failure is ours, not the product's: the scanner opens a tunnel stream and speaks HTTP
to the upstream, while our upstream is a SOCKS5 proxy. With a SOCKS5-aware connect path the same
tunnel passes (above). NS→A✗ is expected — no delegation exists for t.example.com.

## Claims checked against the repo

- "Android + CLI": true — `app/` (Kotlin/Compose) and `cli/` (Go, 6,553 LOC).
- "DNSTT, VayDNS, Slipstream": true on Android. The **CLI** rejects `slipstream*`, `naive`,
  `snowflake`, `ss` (`main.go` switch → "not supported by the CLI"); it supports dnstt, noizdns
  (`sayedns`), vaydns, ssh, socks5, vless, doh.
- "Persian guide": true — `docs/SlipNet_User_Guide_FA.pdf`, 18 pages, 559,292 B (EN: 835,563 B).
- Server side: `anonvector/slipgate` (AGPL-3.0, 464★) — Linux installer, DNSTT/NoizDNS/VayDNS/
  Soar/Slipstream/NaiveProxy; requires domain A record + ports 53/udp,tcp; emits `slipnet://` URIs.

## Gate for us

No delegable DNS zone: localhost1203.de is on IONOS nameservers (ns10xx.ui-dns.*) and we hold no
IONOS API credentials. Unlock = one subdomain delegated (NS) to a server running SlipGate, then
SlipNet becomes a DNS-tunnel fallback for when VLESS/REALITY is blocked.

## Reproduce

Scripts in this folder: `run_local_tunnel.sh`, `bench_throughput.sh`, `run_scanner.sh`, `socks5_upstream.py`.
```
wsl bash <path>/run_local_tunnel.sh
```

## Live test against our own DE1 tunnel (same day, 2027-01-01)

DE1 runs `dnstm` v0.9.3 with tunnel `dns1` (VayDNS + SOCKS, domain `t.localhost1203.de`,
listening :53; NS delegation on IONOS is still pending, so the client queries DE1:53 directly).
SlipNet CLI v2.5.3 (Linux build in WSL) was given a `slipnet://` profile built in the app's field
order (tunnel `vaydns`, domain, pubkey, SOCKS user/pass from `dnstm tunnel share`):

```
./slipnet --dns <de1>:53 --port 1081 'slipnet://…'
curl --socks5-hostname 127.0.0.1:1081 https://api.ipify.org   → 94.176.237.174   (DE1 egress, rc=0)
curl --socks5-hostname 127.0.0.1:1081 https://example.com/    → http=200 577 B  time=0.523 s
512 KB from speed.cloudflare.com                             → http=200 524,288 B time=1.262 s (415 KB/s ≈ 3.3 Mbit/s)
```
Client log: `client_de1.log`. Script: `run_de1_vaydns_wsl.sh` (SOCKS password read from a
local file, not stored here). The Windows v2.5.3 exe also connects to the same tunnel.
