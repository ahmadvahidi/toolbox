#!/usr/bin/env python3
"""dnstm_health.py — daily end-to-end check of the DNSTM DNS tunnel on DE1.

What it proves: the vaydns-server on DE1 answers a real client on :53/udp, the SOCKS5
backend hands out an exit, and traffic actually leaves through the server (egress IP),
plus one measured 1 MB download. The tunnel is the last-resort path when only DNS gets
through, so the thing worth monitoring is the live session, not the unit state.

    python3 tools/jobs/dnstm_health.py --out out/dnstm-health-YYYY-MM-DD.json

Config (host, domain, pubkey, SOCKS user/password, client path) lives OUTSIDE this public
repo at /opt/data/workspace/vpn-iran/dnstm.json (env DNSTM_CFG overrides).

Lessons:
  * The password goes in the environment (all_proxy=...), never in argv — `ps` shows argv.
  * Querying the server IP directly bypasses recursive resolvers: this check says the
    protocol and the server work, NOT that the NS delegation resolves (that is Ahmad's
    two IONOS records; a resolver-side test needs dig @1.1.1.1 <label>.<domain>).
  * Kill the client in a finally block and reap it, or the port stays bound and the next
    run's curl talks to a dead process.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import time
from datetime import date, datetime, timezone

CFG = os.environ.get("DNSTM_CFG", "/opt/data/workspace/vpn-iran/dnstm.json")


def free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


def wait_port(port: int, timeout: float = 12.0) -> bool:
    end = time.time() + timeout
    while time.time() < end:
        with socket.socket() as s:
            s.settimeout(0.5)
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return True
        time.sleep(0.2)
    return False


def curl(args: list[str], proxy: str, timeout: int) -> tuple[subprocess.CompletedProcess, float]:
    env = dict(os.environ, all_proxy=proxy, ALL_PROXY=proxy)
    t0 = time.time()
    r = subprocess.run(["curl", "-sS", "--max-time", str(timeout), *args],
                       capture_output=True, text=True, env=env)
    return r, time.time() - t0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=f"out/dnstm-health-{date.today().isoformat()}.json")
    a = ap.parse_args()

    cfg = json.load(open(CFG))
    client = cfg.get("client") or shutil.which("vaydns-client")
    if not client or not os.path.exists(client):
        print(f"missing vaydns-client ({client})", file=sys.stderr)
        return 1

    port = free_port()
    proxy = f"socks5h://{cfg['socks_user']}:{cfg['socks_password']}@127.0.0.1:{port}"
    proc = subprocess.Popen(
        [client, "-udp", f"{cfg['host']}:{cfg['port']}", "-pubkey", cfg["pubkey"],
         "-domain", cfg["domain"], "-listen", f"127.0.0.1:{port}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    res: dict = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                 "tunnel": cfg.get("tunnel"), "domain": cfg["domain"], "ok": False}
    try:
        if not wait_port(port):
            res["error"] = "client did not open its local SOCKS port"
        else:
            r, dt = curl(["--max-time", "30", "https://api.ipify.org"], proxy, 40)
            res["egress"] = (r.stdout or "").strip()
            res["egress_seconds"] = round(dt, 2)
            res["egress_matches_server"] = res["egress"] == cfg["host"]
            r2, dt2 = curl(["-o", "/dev/null", "-w", "%{size_download} %{http_code}",
                            "https://speed.cloudflare.com/__down?bytes=1000000"], proxy, 60)
            parts = (r2.stdout or "").split()
            if len(parts) == 2 and parts[0].isdigit():
                res["bytes"] = int(parts[0])
                res["seconds"] = round(dt2, 2)
                res["bytes_per_s"] = round(int(parts[0]) / dt2) if dt2 else None
                res["http"] = int(parts[1])
            res["ok"] = bool(res.get("egress_matches_server") and res.get("bytes", 0) >= 1_000_000)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()

    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps({"job": "dnstm_health", "out": a.out, **res}))
    return 0 if res["ok"] else 2


if __name__ == "__main__":
    sys.exit(main())
