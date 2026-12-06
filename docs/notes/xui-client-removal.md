# Removing one client from a 3x-ui panel (and actually revoking it) — filed 2026-12-06

Context: a 3x-ui (v3.8.5) instance serving VLESS-REALITY, Trojan, VLESS-WS and VMess-WS inbounds, plus a
standalone Hysteria2 service and a small subscription server (JSON file → base64 list). One client had to
be deleted *completely*, not just hidden.

## What "delete" actually means

The panel's SQLite store (`/etc/x-ui/x-ui.db`) keeps a client in several places, and the running Xray
config is **regenerated from the tables on restart** — deleting one row is not enough:

```
clients               — the identity itself (uuid / password)
client_inbounds       — one row per inbound the client is attached to
client_traffics       — per-inbound counters (unique on email)
client_external_links — panel-side links
client_change_logs, client_hwids, inbound_client_ips, node_client_ips, client_traffic_windows
```

Procedure that worked:

1. Copy the DB somewhere (`/root/x-ui-before-delete-<ts>.db`). Always.
2. Ship the statements as a **file** and run `sqlite3 /etc/x-ui/x-ui.db < file.sql`. Do not build the SQL
   inside a nested `ssh '…'` heredoc: the outer quotes strip the inner ones and `email='user4'` silently
   becomes a column reference. (Learned the loud way.)
3. `x-ui restart`. This rewrites the live Xray config (`/usr/local/x-ui/bin/config.json`).
4. Verify against the **live config**, not the DB: `grep -o '"email": *"[^"]*"' config.json | sort | uniq -c`.

## Two traps that survive the SQL delete

- **`inbounds.settings` JSON can be stale.** In this build the `settings.clients` blob did not contain the
  client at all while the generated config did (the `clients` table was authoritative). Trust the live
  config and a real handshake, never the panel screen or the JSON column alone.
- **Shared-password protocols keep the deleted user alive.** Hysteria2 here used a single password for
  everybody: the person you just deleted still connects with the link he saved. Deleting a client is only
  a real revocation if the shared secret is **rotated** and every remaining user gets the new link.
- The subscription server stores links per token in its own JSON; drop the token separately or the
  deleted identity keeps serving a 200 with live credentials.

## Verification that actually proves it

Do not stop at "services are active". Two concrete tests:

**Xray legs** — build a client config for the link, expose a local SOCKS port, and try to fetch through it:

```bash
xray run -c client.json   # inbound: socks on 127.0.0.1:<free port>, outbound: parsed from the link
curl -s --max-time 10 --socks5-hostname 127.0.0.1:<port> https://api.ipify.org
# expect the server's exit IP for a live identity, and a hard failure for the deleted one
```

**Hysteria2** — the official client binary works the same way:

```yaml
# hy-client.yaml
server: hysteria2://<password>@<host>:443/?sni=<host>
socks5:
  listen: 127.0.0.1:<port>
```
```bash
hysteria client -c hy-client.yaml &
curl -s --socks5-hostname 127.0.0.1:<port> https://api.ipify.org
```

Result on 2026-12-06: deleted identity → REALITY, Trojan and VLESS-WS all failed; kept identity → exit IP
in 0.29 s; old Hysteria2 password failed, new one returned the exit IP; subscription token returned 404
while the surviving token still returned the full 5-link list.

## Checklist

- [ ] DB backup taken
- [ ] rows removed from all client-referencing tables
- [ ] `x-ui restart` and live config grep shows only the intended identities
- [ ] subscription token removed → 404
- [ ] shared secrets rotated (Hysteria2, WireGuard, anything with one global password)
- [ ] real handshake test: kept identity works, deleted one fails
- [ ] local copies of the deleted user's links/QRs removed
