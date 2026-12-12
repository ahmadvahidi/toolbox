#!/usr/bin/env python3
"""pixi_cross_section.py — one still from the layered cross-section explainer, per day.

The explainer (workspace/anatomy-lock) is a PixiJS page where every frame is a pure function of t, so a still
is a URL: index.html?t=SECONDS. Chrome headless renders it with SwiftShader and screenshots the 540x960
canvas; the moment rotates by date so consecutive days show different phases of the cycle.

    python3 tools/jobs/pixi_cross_section.py --out out/xsection-YYYY-MM-DD.png [--t 3.4]
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time

CHROME = "/opt/hermes/tools/chromium-1248/chrome-linux64/chrome"
PAGE = "/opt/data/workspace/anatomy-lock/index.html"

# the engine cycle is 4 s per revolution; these moments land on the four phases
MOMENTS = [0.4, 1.3, 2.3, 3.3]          # power, exhaust, transfer, compression


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--t", type=float, default=None)
    a = ap.parse_args()

    if not os.path.exists(CHROME) or not os.path.exists(PAGE):
        print(json.dumps({"ok": False, "error": "chrome or page missing", "chrome": CHROME, "page": PAGE}))
        return 2

    today = dt.date.today()
    t = a.t if a.t is not None else MOMENTS[today.toordinal() % len(MOMENTS)]
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)

    t0 = time.time()
    r = subprocess.run(
        [CHROME, "--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
         "--use-gl=angle", "--use-angle=swiftshader", "--hide-scrollbars",
         "--window-size=540,960", f"--screenshot={out}", f"file://{PAGE}?t={t}"],
        capture_output=True, text=True, timeout=180,
    )
    ms = round((time.time() - t0) * 1000)
    ok = os.path.exists(out) and os.path.getsize(out) > 15000
    ev = {
        "ok": ok,
        "t": t,
        "phase": ["power", "exhaust", "transfer", "compression"][MOMENTS.index(t)] if t in MOMENTS else "custom",
        "out": out,
        "bytes": os.path.getsize(out) if os.path.exists(out) else 0,
        "render_ms": ms,
        "date": today.isoformat(),
        "chrome_tail": (r.stderr or "").strip().splitlines()[-1:] if not ok else [],
    }
    print(json.dumps(ev, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
