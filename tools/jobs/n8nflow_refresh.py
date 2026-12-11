#!/usr/bin/env python3
"""n8nflow_refresh.py — daily-use job for Zie619/n8n-workflows.

Pulls the upstream repo, rebuilds the local index, reports what changed, and exports one clean
workflow for the day's topic. Output is a text report + one JSON in out/n8n-daily/.

    python3 tools/jobs/n8nflow_refresh.py --topic telegram --out out/n8n-refresh-2026-12-11.txt
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = Path("/opt/data/workspace/repo-cache/n8n-workflows")
sys.path.insert(0, str(ROOT / "tools"))
import n8nflow  # noqa: E402


def sync() -> str:
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    if not (CACHE / ".git").exists():
        subprocess.run(["git", "clone", "--depth", "1",
                        "https://github.com/Zie619/n8n-workflows.git", str(CACHE)],
                       check=True, capture_output=True, timeout=900)
        return "cloned"
    r = subprocess.run(["git", "-C", str(CACHE), "pull", "--ff-only"],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return f"pull failed: {r.stderr.strip()[:200]}"
    return "pulled" if "Already up to date" not in r.stdout else "up to date"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", default="telegram")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    before = set()
    if n8nflow.INDEX.exists():
        before = {r["file"] for r in n8nflow.load()["rows"]}

    state = sync()
    n8nflow.build(CACHE / "workflows")
    doc = n8nflow.load()
    after = {r["file"] for r in doc["rows"]}
    new = sorted(after - before)

    src = CACHE / "workflows"
    picked, clean = None, 0
    cands = []
    for row in doc["rows"]:
        s = n8nflow.score(row, [a.topic])
        if s <= 0:
            continue
        f = next(src.rglob(row["file"]), None)
        if f is None or n8nflow.validate(f):
            continue
        clean += 1
        cands.append((s, row["nodes"], row))
    cands.sort(key=lambda x: (-x[0], -x[1]))
    outdir = ROOT / "out" / "n8n-daily"
    outdir.mkdir(parents=True, exist_ok=True)
    if cands:
        row = cands[0][2]
        dst = outdir / f"{dt.date.today()}-{a.topic}-{n8nflow.slug(row['name'])}.json"
        f = next(src.rglob(row["file"]))
        dst.write_bytes(f.read_bytes())
        picked = f"{row['name']} ({row['nodes']} nodes, creds: {', '.join(row['credentials']) or '-'}) -> {dst}"

    lines = [
        f"# n8n-workflows refresh {dt.date.today()}",
        f"repo sync: {state}",
        f"workflows indexed: {len(after)} (new since last index: {len(new)})",
        f"topic: {a.topic} -> importable candidates: {clean}",
        f"exported: {picked or 'none'}",
    ]
    if new:
        lines.append("new files: " + ", ".join(new[:15]))
    out = ROOT / a.out if not Path(a.out).is_absolute() else Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
