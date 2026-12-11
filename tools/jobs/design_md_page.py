#!/usr/bin/env python3
"""Daily job: one DESIGN.md from VoltAgent/awesome-design-md -> a real page.

    python3 tools/jobs/design_md_page.py --out out/designmd-{date}.html

Rotates through a fixed shortlist by date, fetches that brand's DESIGN.md from the
repo (raw), and renders the token page with tools/design_md.py. Prints the numbers
the index line needs: brand, token counts, bytes.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRANDS = ["linear.app", "superhuman", "vercel", "notion", "stripe", "anthropic",
          "raycast", "warp", "figma", "cursor", "replicate", "huggingface"]
RAW = "https://raw.githubusercontent.com/VoltAgent/awesome-design-md/main/design-md/{}/DESIGN.md"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "out" / "designmd-{date}.html"))
    a = ap.parse_args()
    today = dt.date.today()
    brand = BRANDS[today.toordinal() % len(BRANDS)]
    out = Path(a.out.replace("{date}", today.isoformat()).replace("{brand}", brand))
    md = Path("/opt/data/cache/scratch") / f"design-md-{brand}.md"
    md.parent.mkdir(parents=True, exist_ok=True)
    md.write_bytes(urllib.request.urlopen(RAW.format(brand), timeout=60).read())
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "design_md.py"), str(md),
                        "--out", str(out), "--title", brand],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:], file=sys.stderr)
        return r.returncode
    stats = json.loads(r.stdout)
    stats.update({"brand": brand, "design_md_lines": len(md.read_text().splitlines()),
                  "date": today.isoformat()})
    print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
