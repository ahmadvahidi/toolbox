#!/usr/bin/env python3
"""claude_anim.py — daily still from JohnHeibel/ClaudeAnimationBase (p5.brush Clawd kit).

The kit's own render.mjs drives headless Chrome; on this GPU-less box it must run with
--soft-gl (SwiftShader) or the p5.brush WebGL canvas stays blank. A full-res still costs
~17 s of wall clock here, the video path ~19 s per frame — so the daily slot takes a still.

    python tools/jobs/claude_anim.py --out out/claude-anim-2026-12-12.png

Prints one JSON line: path, size, mean/std (proves the frame is not blank), wall seconds.
Called by tools/toolbox_daily_use.py ("ClaudeAnimationBase" job).
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import shutil
import subprocess
import sys
import time

REPO = "/opt/data/workspace/claude-anim-base"
NODE = shutil.which("node") or "node"

# Acted emotions land at different moments of the 11 s demo; rotate so days differ.
TIMES = ["1.6", "2.4", "3.0", "4.2", "5.1", "6.3", "7.2", "8.1", "9.4"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=f"out/claude-anim-{dt.date.today().isoformat()}.png")
    ap.add_argument("--t", default=None, help="seconds into the demo (default: rotates by date)")
    ap.add_argument("--width", default="1080")
    a = ap.parse_args()

    if not os.path.isdir(REPO):
        print(f"missing clone: {REPO}", file=sys.stderr)
        return 2
    t = a.t or TIMES[dt.date.today().toordinal() % len(TIMES)]
    stage = os.path.join(os.path.dirname(os.path.abspath(a.out)), f".claude-anim-{os.getpid()}")
    os.makedirs(stage, exist_ok=True)
    cmd = [NODE, "render.mjs", f"--stills={t}", f"--w={a.width}", "--soft-gl", f"--out={stage}"]
    t0 = time.monotonic()
    r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    wall = round(time.monotonic() - t0, 1)
    pngs = sorted(glob.glob(os.path.join(stage, "*.png")), key=os.path.getmtime)
    if r.returncode != 0 or not pngs:
        print((r.stderr or r.stdout).strip()[-900:], file=sys.stderr)
        shutil.rmtree(stage, ignore_errors=True)
        return r.returncode or 1
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    shutil.move(pngs[-1], a.out)
    shutil.rmtree(stage, ignore_errors=True)

    from PIL import Image, ImageStat
    im = Image.open(a.out)
    g = im.convert("L")
    st = ImageStat.Stat(g)
    mean, std = round(st.mean[0], 1), round(st.stddev[0], 1)
    if std < 3.0:                      # a blank canvas renders as one flat colour
        print(f"blank frame (std {std}) — render failed silently", file=sys.stderr)
        return 1
    print(json.dumps({"out": os.path.abspath(a.out), "size": list(im.size),
                      "luma_mean": mean, "luma_std": std,
                      "moment_s": float(t), "wall_s": wall, "cmd": " ".join(cmd)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
