#!/usr/bin/env python3
"""ink_splat.py — one vertical pixel-art Gaussian-splat clip, rendered entirely on the CPU.

Uses siliconjungle/shapeshift-labs-ink-studio's own Node renderer: no browser, no WebGL, no CDP
socket, so nothing here can collide with an interactive session. The look is the one from the
@foto3d.ia reel (Df0lfaNAn7z): hard discs, small palette, silhouette outline, pixel grid pinned
to the screen.

    /opt/data/skills/.venv/bin/python tools/jobs/ink_splat.py \
        --scene watcher --out out/inksplat-2026-12-05.mp4

Measured on this box (6 CPU, 7 GB, no GPU): 900x620 still = 2.0 s, 8-angle sheet = 3.4 s,
1080x1920 portrait clip at 12 fps = 1.38 s per frame measured, so 72 frames ≈ 1.7 min
(600x420 runs at 1.24 s/frame).

Two things the first runs taught:
  * The CLI writes an APNG, not an mp4 — encode with ffmpeg and keep `flags=neighbor`, a
    bilinear resize turns the hard pixels into mush.
  * The portrait canvas keeps the scene's landscape camera, so a 1080x1920 clip leaves the top
    half empty. It reads as a deliberate void on `watcher`/`idol` (dark scenes); do not use it
    behind a caption that needs the top third.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path("/opt/data/workspace/pixel-splat/shapeshift-labs-ink-studio")
CLONE = "https://github.com/siliconjungle/shapeshift-labs-ink-studio.git"
SCENES = ["watcher", "idol", "bench", "stuff", "cabinet", "burn"]


def ensure_repo() -> None:
    if (REPO / "cli" / "ink-studio.js").exists():
        return
    REPO.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "--depth", "1", CLONE, str(REPO)], check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scene", default="watcher", help=f"one of {', '.join(SCENES)} or a path to a scene .js")
    ap.add_argument("--to", type=float, default=4.0, help="seconds of animation to render")
    ap.add_argument("--fps", type=int, default=12)
    ap.add_argument("--w", type=int, default=1080)
    ap.add_argument("--h", type=int, default=1920)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    ensure_repo()
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as td:
        apng = Path(td) / "clip.png"
        cmd = ["node", "cli/ink-studio.js", "clip", a.scene,
               "--from", "0", "--to", str(a.to), "--fps", str(a.fps),
               "--w", str(a.w), "--h", str(a.h), "--colored", "--out", str(apng)]
        r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True, timeout=1800)
        sys.stdout.write(r.stdout[-600:])
        if r.returncode != 0 or not apng.exists():
            sys.stderr.write(r.stderr[-1200:])
            return 1
        # keep the pixel grid hard: nearest neighbour, and even dimensions for yuv420p
        scale = f"scale={a.w - (a.w % 2)}:{a.h - (a.h % 2)}:flags=neighbor"
        enc = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(apng),
                              "-vf", scale, "-c:v", "libx264", "-preset", "veryfast",
                              "-crf", "18", "-pix_fmt", "yuv420p", str(out)],
                             capture_output=True, text=True)
        if enc.returncode != 0:
            sys.stderr.write(enc.stderr[-1200:])
            return 1

    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                            "-show_entries", "stream=width,height,nb_frames",
                            "-of", "default=noprint_wrappers=1", str(out)],
                           capture_output=True, text=True)
    print(probe.stdout.strip())
    print(f"wrote {out} ({out.stat().st_size / 1e6:.2f} MB, scene {a.scene}, "
          f"{a.to:g}s @ {a.fps} fps, {a.w}x{a.h})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
