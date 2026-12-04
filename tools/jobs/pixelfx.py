#!/usr/bin/env python3
"""Render one pixelfx effect into a dated artifact for the daily toolbox rotation.

patch-gg/pixelfx lives at /opt/data/workspace/pixelfx (244 effects, MIT, Node only, no install step).
The effect rotates by day so the same one is not used twice in a cycle, and the run reports what it
measured (frames, wall seconds, output path) so the ledger keeps a number, not just a filename.

    python3 pixelfx.py --out /path/out.mp4 [--effect fire/campfire]
"""
import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import time

REPO = "/opt/data/workspace/pixelfx"
# one effect per category, all safe on a headless CPU box (no actor required)
CYCLE = [
    "fire/campfire",
    "water/geyser",
    "lightning/plasma-ball",
    "ice/frost-nova",
    "arcane/portal",
    "scifi/energy-core",
    "ice/blizzard-vortex",
    "weather/fireflies",
    "shadow/void-orb",
    "holy/sunburst",
    "status/poisoned",
    "transitions/blinds",
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--effect")
    a = ap.parse_args()

    effect = a.effect or CYCLE[dt.date.today().toordinal() % len(CYCLE)]
    cat, name = effect.split("/")
    t0 = time.time()
    r = subprocess.run(["node", "tools/render.mjs", effect, "--mp4", "--bg", "none"],
                       cwd=REPO, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr.strip()[-500:], file=sys.stderr)
        return 1
    # render.mjs exits 0 even for an unknown id ("no effect matches ..."), so the id is checked here
    if "no effect matches" in (r.stdout + r.stderr):
        print("unknown effect id: " + effect, file=sys.stderr)
        return 1
    src = os.path.join(REPO, "records", cat, name, "anim.mp4")
    if not os.path.exists(src):
        print("render said ok but no file at " + src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    shutil.copyfile(src, a.out)
    frames = 0
    for token in r.stdout.split():
        if token.isdigit():
            frames = int(token)
            break
    print(json.dumps({"out": a.out, "effect": effect,
                      "frames": frames, "seconds": round(time.time() - t0, 2),
                      "bytes": os.path.getsize(a.out)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
