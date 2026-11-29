#!/usr/bin/env python3
"""sprite_normals.py — normal map for a sprite/scene frame, plus a lit comparison panel.

Wraps the Rust CLI from Hugo-Dz/spritefusion-sprite-normals (built at
/opt/data/workspace/tools/spritefusion-sprite-normals/target/release/), then relights the
source with the generated map so the output is a picture, not just a texture file:

    python tools/jobs/sprite_normals.py --sprite /path/sprite.png --out out/n.png
    python tools/jobs/sprite_normals.py              # newest diorama frame, if no sprite given

Lessons from the first runs:
  * A full scene render (no alpha) yields an edge-derived, mostly-flat map. The tool is built
    for per-sprite input with transparency, where silhouette shape carries the volume.
  * Transparency and pixel dimensions pass through untouched — verified on a 32x32 RGBA sprite.
  * --frame-size WxH is what makes a sprite SHEET work; without it a sheet is treated as one
    image and every cell bleeds into its neighbours.
"""
from __future__ import annotations

import argparse
import glob
import os
import subprocess
import sys
from datetime import date

BIN = "/opt/data/workspace/tools/spritefusion-sprite-normals/target/release/spritefusion-sprite-normals"
DIORAMA = "/opt/data/workspace/diorama-shorts"


def newest_frame() -> str | None:
    frames = glob.glob(os.path.join(DIORAMA, "*", "frames", "*.png"))
    return max(frames, key=os.path.getmtime) if frames else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sprite", default=None)
    ap.add_argument("--out", default=f"out/normals-{date.today().isoformat()}.jpg")
    ap.add_argument("--strength", default=None, help="overall normal strength (default 1.5)")
    args = ap.parse_args()

    sprite = args.sprite or newest_frame()
    if not sprite:
        print("no sprite and no diorama frame found", file=sys.stderr)
        return 1
    if not os.path.exists(BIN):
        print(f"missing binary, rebuild: cargo build --release --locked in "
              f"{os.path.dirname(BIN)}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    nrm = os.path.splitext(args.out)[0] + "-normal.png"
    cmd = [BIN, sprite, "-o", nrm, "--force"]
    if args.strength:
        cmd += ["--normal-strength", str(args.strength)]
    subprocess.run(cmd, check=True)

    import numpy as np
    from PIL import Image

    src = Image.open(sprite).convert("RGB")
    nm = Image.open(nrm).convert("RGB")
    n = np.asarray(nm).astype(np.float32) / 255.0 * 2 - 1
    n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-6)
    light = np.array([0.5, 0.6, 0.62])
    light /= np.linalg.norm(light)
    shade = np.clip((n * light).sum(2), 0.25, 1.25)[..., None]
    relit = np.clip(np.asarray(src).astype(np.float32) / 255.0 * shade * 1.05, 0, 1)

    panel = Image.new("RGB", (src.size[0] * 3, src.size[1]))
    panel.paste(src, (0, 0))
    panel.paste(nm, (src.size[0], 0))
    panel.paste(Image.fromarray((relit * 255).astype("uint8")), (src.size[0] * 2, 0))
    if panel.size[0] > 1920:
        panel = panel.resize((1920, int(panel.size[1] * 1920 / panel.size[0])))
    panel.save(args.out, quality=90)
    print(f"{sprite} -> {nrm} + {args.out} ({panel.size[0]}x{panel.size[1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
