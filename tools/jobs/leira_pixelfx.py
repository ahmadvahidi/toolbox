#!/usr/bin/env python3
"""leira_pixelfx.py — one vertical plate from a Leira PixelFX sprite export.

The app (leira.studio/projects/leira-pixelfx, web build 1.7.31) exports a ZIP per effect:
PNG frames + an Aseprite-style sheet JSON + a Unity importer. This job turns one export into a
1080x1920 B-roll plate (nearest-neighbour upscale, dark backdrop, loop repeated to ~6 s) so the
library produces something we can actually cut into a short instead of sitting in a folder.

Only MIT/CC0 sources are eligible: Leira's own effects are (c) Leira Studio and are skipped.

    python3 leira_pixelfx.py --out /path/plate-YYYY-MM-DD.mp4 [--pick campfire]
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
import tempfile

ROOT = "/opt/data/workspace/leira-pixelfx"
EXPORTS = os.path.join(ROOT, "exports")
CATALOG = os.path.join(ROOT, "effects.json")
FFMPEG = shutil.which("ffmpeg") or "/usr/local/bin/ffmpeg"


def licences() -> dict[str, str]:
    """slug -> licence, from the app's own catalogue (source of truth, not a file name)."""
    try:
        data = json.load(open(CATALOG))
    except Exception:
        return {}
    out = {}
    for e in data.get("effects", []):
        slug = e["slug"].lower()
        parts = slug.split("-")
        for key in (slug, parts[-1], "-".join(parts[-2:])):
            out.setdefault(key, e.get("license", ""))
    return out


def candidates() -> list[tuple[str, str, int]]:
    """(slug, frames_dir, count) for every export whose licence is MIT or CC0."""
    lic = licences()
    found = []
    for d in sorted(glob.glob(os.path.join(EXPORTS, "*"))):
        frames = sorted(glob.glob(os.path.join(d, "frames", "*.png")))
        if not frames:
            inner = sorted(glob.glob(os.path.join(d, "*", "frames", "*.png")))
            if not inner:
                continue
            frames = inner
        slug = os.path.basename(d).replace("_1x", "")
        l = lic.get(slug.lower(), "")
        if not (l.startswith("MIT") or l.startswith("CC0")):
            continue
        found.append((slug, os.path.dirname(frames[0]), len(frames)))
    return found


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--pick", default="")
    ap.add_argument("--loop", type=int, default=2, help="how many passes of the clip (default 2)")
    a = ap.parse_args()

    cands = candidates()
    if not cands:
        print(json.dumps({"ok": False, "error": "no MIT/CC0 export under %s" % EXPORTS}))
        return 1
    if a.pick:
        cands = [c for c in cands if c[0] == a.pick] or cands
    # rotate by date so consecutive days differ
    slug, fdir, n = cands[dt.date.today().toordinal() % len(cands)]

    work = tempfile.mkdtemp(prefix="leira-")
    seq = os.path.join(work, "seq")
    os.makedirs(seq)
    frames = sorted(glob.glob(os.path.join(fdir, "*.png")))
    for i, f in enumerate(frames):
        shutil.copy(f, os.path.join(seq, "f%04d.png" % i))

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    vf = ("scale=1080:1920:force_original_aspect_ratio=decrease:flags=neighbor,"
          "pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=0x101018")
    cmd = [FFMPEG, "-y", "-loglevel", "error", "-framerate", "30",
           "-stream_loop", str(max(0, a.loop - 1)),
           "-i", os.path.join(seq, "f%04d.png"),
           "-vf", vf, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-movflags", "+faststart", a.out]
    subprocess.run(cmd, check=True)

    dur = subprocess.run([FFMPEG.replace("ffmpeg", "ffprobe"), "-v", "error", "-show_entries",
                          "format=duration", "-of", "default=nw=1:nk=1", a.out],
                         capture_output=True, text=True).stdout.strip()
    print(json.dumps({"ok": True, "tool": "leira-pixelfx", "effect": slug, "frames": n,
                      "licence": licences().get(slug.lower(), ""), "out": a.out,
                      "duration_s": float(dur or 0), "size_bytes": os.path.getsize(a.out)}))
    shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
