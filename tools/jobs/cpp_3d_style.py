#!/usr/bin/env python3
"""Render one C++ 3D style from petergpt/cpp-3d-styles as a real clip.

The library has two layouts:
  * styles 01..125  — `source/<NN>/{main.cpp,hpp,build.sh}`, raw RGB on stdout,
                      variant chosen by argv[1] (a..d).
  * styles 126..158 — `source/<NNx>/src/<NN>/build.sh` + `run.sh` -> tools/print_study.py,
                      which writes the MP4 itself (ffmpeg/libx264).

Rotation: index = date.toordinal() % 630 over the library's own index.sqlite
(`look` table; `id` is the style code, e.g. '126c'). Prints one JSON evidence line.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile

LIB = "/opt/data/workspace/cpp-3d-styles/skills/code-to-video-cpp/library"
DB = os.path.join(LIB, "index.sqlite")
SRC = os.path.join(LIB, "source")


def pick_style(day: dt.date, explicit: str | None) -> tuple[str, str, str]:
    con = sqlite3.connect(DB)
    if explicit:
        row = con.execute("select id, name, title from look where id = ?", (explicit,)).fetchone()
        if not row:
            sys.exit(f"unknown style id {explicit!r} (want e.g. 01a or 126c)")
        return row
    n = con.execute("select count(*) from look").fetchone()[0]
    row = con.execute("select id, name, title from look order by n limit 1 offset ?",
                      (day.toordinal() % n,)).fetchone()
    return row


def resolve(sid: str) -> tuple[str, str]:
    """Return (dir_name, layout) where layout is 'flat' or 'project'."""
    if os.path.isdir(os.path.join(SRC, sid)):
        return sid, "project"
    flat = sid[:-1]
    if os.path.isdir(os.path.join(SRC, flat)):
        return flat, "flat"
    sys.exit(f"no source dir for style {sid}")


def run(cmd, cwd, capture=True):
    return subprocess.run(cmd, cwd=cwd, capture_output=capture, text=capture)


def render_flat(dir_path: str, sid: str, out: str, w: int, h: int, frames: int, fps: int) -> str:
    variant = sid[-1]
    cxx = shutil.which("clang++") or shutil.which("g++")
    if not cxx:
        sys.exit("no C++ compiler on PATH")
    tmp = tempfile.mkdtemp(prefix="cpp3d-")
    try:
        binary = os.path.join(tmp, "render")
        r = run([cxx, "-std=c++20", "-O3", "-fno-math-errno", "-ffp-contract=fast",
                 "main.cpp", "-o", binary], dir_path)
        if r.returncode != 0:
            sys.exit(f"compile failed: {r.stderr[-800:]}")
        raw = os.path.join(tmp, "frames.raw")
        with open(raw, "wb") as fh:
            r = subprocess.run([binary, variant, str(w), str(h), "0", str(frames)],
                               cwd=dir_path, stdout=fh, stderr=subprocess.PIPE)
        if r.returncode != 0:
            sys.exit(f"render failed: {r.stderr.decode()[-500:]}")
        expect = w * h * 3 * frames
        if os.path.getsize(raw) != expect:
            sys.exit(f"short render: {os.path.getsize(raw)} != {expect} bytes")
        r = run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                 "-s", f"{w}x{h}", "-r", str(fps), "-i", raw, "-c:v", "libx264",
                 "-crf", "20", "-pix_fmt", "yuv420p", out], dir_path)
        if r.returncode != 0:
            sys.exit(f"ffmpeg failed: {r.stderr[-500:]}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return cxx


def render_project(dir_path: str, sid: str, out: str, w: int, frames: int) -> str:
    """Styles 126+ ship their own driver (run.sh -> tools/print_study.py)."""
    script = os.path.join(dir_path, "run.sh")
    if not os.path.isfile(script):
        sys.exit(f"missing run.sh in {dir_path}")
    env = dict(os.environ)
    # build.sh insists on clang++; g++ 14 compiles the same C++20, so shim it
    env["PATH"] = "/opt/data/bin:" + env.get("PATH", "")
    r = subprocess.run(["bash", script, "--width", str(w), "--frames", str(frames),
                        "--output", out], cwd=dir_path, capture_output=True,
                       text=True, env=env)
    if r.returncode != 0:
        sys.exit(f"run.sh failed: {(r.stderr or r.stdout)[-800:]}")
    return "run.sh/print_study.py"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="output mp4 path")
    ap.add_argument("--style", help="style id, e.g. 01a or 126c (default: rotate by date)")
    ap.add_argument("--w", type=int, default=640)
    ap.add_argument("--h", type=int, default=360)
    ap.add_argument("--frames", type=int, default=60)
    ap.add_argument("--fps", type=int, default=24)
    args = ap.parse_args()

    args.out = os.path.abspath(args.out)
    today = dt.date.today()
    sid, name, title = pick_style(today, args.style)
    dir_name, layout = resolve(sid)
    dir_path = os.path.join(SRC, dir_name)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    if layout == "flat":
        driver = render_flat(dir_path, sid, args.out, args.w, args.h, args.frames, args.fps)
        size = f"{args.w}x{args.h}"
    else:
        driver = render_project(dir_path, sid, args.out, args.w, args.frames)
        size = f"{args.w}x{args.w * 9 // 16}"

    print(json.dumps({
        "tool": "cpp-3d-styles",
        "style": sid,
        "name": name,
        "title": title,
        "source": f"source/{dir_name}",
        "driver": driver,
        "size": size,
        "frames": args.frames,
        "out": os.path.abspath(args.out),
        "out_bytes": os.path.getsize(args.out),
        "date": today.isoformat(),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
