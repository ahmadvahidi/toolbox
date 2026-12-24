#!/usr/bin/env python3
"""Daily job: one rendered jazz-trio preset from GemJam (googlecreativelab/agent-skills).

    python3 tools/jobs/gemjam_render.py --out out/gemjam-{date}.wav

GemJam ships an LLM-free jazz trio preset bank (3 arrangements, 8 bars each) plus its sample
banks and the gain/rate envelope rules of jazz-trio/src/lib/audio/*.ts. This job renders one
preset per day, rotating by date, offline (numpy mixer at /opt/data/workspace/gemjam/render_jazz.py)
because the repo only plays in a browser and node-web-audio-api needs libpipewire (absent here).

Prints the evidence line: track, seconds, peak, rms, bytes, out.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

GEMJAM = Path("/opt/data/workspace/gemjam")
RENDER = GEMJAM / "render_jazz.py"
TRACKS = ["after-hours", "window-light", "side-street"]
PY = "/opt/data/skills/.venv/bin/python"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(GEMJAM / "out" / "gemjam-{date}.wav"))
    ap.add_argument("--date", default="")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    track = TRACKS[today.toordinal() % len(TRACKS)]
    out = Path(a.out.replace("{date}", today.isoformat()).replace("{track}", track))
    out.parent.mkdir(parents=True, exist_ok=True)
    if not (GEMJAM / "out" / "tracks.json").exists():
        print("tracks.json missing — run dump-tracks.mjs in the gemjam checkout", file=sys.stderr)
        return 2
    r = subprocess.run([PY, str(RENDER), "--only", track, "--out", str(out)],
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-800:], file=sys.stderr)
        return r.returncode
    stats = json.loads(r.stdout.strip().splitlines()[-1])
    stats["date"] = today.isoformat()
    stats["out"] = str(out)
    print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
