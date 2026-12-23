#!/usr/bin/env python3
"""One 1080x1920 Code Animation Prompts plate per day, from the mirrored style library.

    python3 tools/jobs/animation_style.py --out out/animstyle-2026-12-22.mp4

Uses workspace/animation-styles/render_style.py (Canvas 2D + chrome-headless-shell, no GPU).
Only the styles verified to render on this box are in the rotation; the prompt-only and
broken ones (PARENT missing, drawImage-before-load, S.<id> not a function) and G1, which
needs minutes for a single 720p chunk, are excluded — see the run log in data/notes.
"""
import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import time

REPO = "/opt/data/workspace/animation-styles"
RENDER = os.path.join(REPO, "render_style.py")
LEDGER = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                      "data", "animstyle-ledger.json")

# rendered end-to-end on this box (24 frames @720x1280, 0-10 s each) before wiring
RUNNABLE = ["A2", "A3", "A4", "A5", "B2", "B4", "B5", "C2", "C3", "C4", "D2", "D3", "D4",
            "E1", "E3", "F1", "F2", "F3", "G2"]


def chrome_bin():
    if os.environ.get("CHROME_BIN"):
        return os.environ["CHROME_BIN"]
    base = "/opt/data/home/.cache/ms-playwright"
    if os.path.isdir(base):
        for d in sorted(os.listdir(base), reverse=True):
            p = os.path.join(base, d, "chrome-headless-shell-linux64", "chrome-headless-shell")
            if os.path.exists(p):
                return p
    return None


def pick(today, ledger):
    used = [r["style"] for r in ledger.get("used", [])]
    last = used[-1] if used else None
    idx = today.toordinal() % len(RUNNABLE)
    style = RUNNABLE[idx]
    if style == last:                      # never the same style twice in a row
        style = RUNNABLE[(idx + 1) % len(RUNNABLE)]
    return style


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=f"out/animstyle-{dt.date.today().isoformat()}.mp4")
    ap.add_argument("--frames", type=int, default=72)
    ap.add_argument("--duration", type=float, default=3.0)
    ap.add_argument("--size", default="1080x1920")
    a = ap.parse_args()

    if not os.path.exists(RENDER):
        print(f"missing mirror: {REPO}", file=sys.stderr)
        return 2
    ch = chrome_bin()
    if not ch:
        print("no chrome-headless-shell found", file=sys.stderr)
        return 2

    today = dt.date.today()
    ledger = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {"used": []}
    style = pick(today, ledger)
    index = {r["id"]: r for r in json.load(open(os.path.join(REPO, "index.json"), encoding="utf-8"))}
    meta = index.get(style, {})

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    env = dict(os.environ, CHROME_BIN=ch)
    cmd = [sys.executable, RENDER, style, "--out", os.path.abspath(a.out),
           "--frames", str(a.frames), "--size", a.size, "--duration", str(a.duration)]
    t0 = time.monotonic()
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=600)
    wall = round(time.monotonic() - t0, 1)
    if r.returncode != 0 or not os.path.exists(a.out):
        print((r.stderr or r.stdout).strip()[-700:], file=sys.stderr)
        return r.returncode or 1

    from PIL import Image, ImageStat
    # pull one frame back out of the clip: a clip of a blank canvas is not an artifact
    still = a.out + ".frame.png"
    p = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.5", "-i", a.out,
                        "-frames:v", "1", still], capture_output=True, text=True)
    if p.returncode != 0 or not os.path.exists(still):
        print((p.stderr or "").strip()[-400:], file=sys.stderr)
        return 1
    im = Image.open(still).convert("L")
    st = ImageStat.Stat(im)
    mean, std = round(st.mean[0], 1), round(st.stddev[0], 1)
    os.remove(still)
    if std < 3.0:
        print(f"blank frame (std {std}) — style {style} rendered nothing usable", file=sys.stderr)
        return 1

    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=width,height,nb_frames,r_frame_rate", "-of", "json", a.out],
                           capture_output=True, text=True)
    vs = json.loads(probe.stdout)["streams"][0] if probe.returncode == 0 else {}

    ledger["used"] = ledger.get("used", []) + [
        {"style": style, "date": today.isoformat(), "where": os.path.basename(a.out)}]
    ledger["updated"] = today.isoformat()
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    json.dump(ledger, open(LEDGER, "w"), indent=1)

    print(json.dumps({"out": os.path.abspath(a.out), "style": style, "title": meta.get("title", ""),
                      "look": meta.get("look", ""), "fits": meta.get("fits", ""),
                      "frames": int(vs.get("nb_frames", a.frames)),
                      "size": [int(vs.get("width", 0)), int(vs.get("height", 0))],
                      "fps": vs.get("r_frame_rate", ""), "luma_mean": mean, "luma_std": std,
                      "wall_s": wall, "bytes": os.path.getsize(a.out)},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
