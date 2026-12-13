#!/usr/bin/env python3
"""Daily LivLiv proof: a short, deterministic PNGTuber clip with the owner's own avatar."""
import argparse
import datetime as dt
import json
import math
from pathlib import Path
import subprocess

from PIL import Image

ROOT = Path("/opt/data/workspace/avatar-gabimaru")
CHAR = ROOT / "web/characters/gabimaru"
ENV = json.loads((ROOT / "web/env.json").read_text())
W, H, FPS = 720, 1280, 30
STARTS = [4, 18, 35, 55, 80, 105, 125]


def load(name: str) -> Image.Image:
    return Image.open(CHAR / f"{name}.png").convert("RGB")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    start = STARTS[dt.date.today().toordinal() % len(STARTS)]
    n = FPS * 3
    closed = load("closed")
    shots = {"open": load("open"), "blink": load("blink"), "blink_open": load("blink_open")}
    cmd = [
        "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", str(start), "-t", "3",
        "-i", str(ROOT / "audio/gab-de-long.mp3"), "-vf", "format=yuv420p",
        "-af", "loudnorm=I=-16:TP=-1.5", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out)
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    open_frames = 0
    for local_i in range(n):
        i = start * FPS + local_i
        level = ENV[i] if i < len(ENV) else 0.0
        is_open = level >= 0.30
        open_frames += int(is_open)
        blink = (i % int(3.9 * FPS)) in (0, 1, 2)
        img = shots["blink_open"] if blink and is_open else shots["blink"] if blink else shots["open"] if is_open else closed
        t = i / FPS
        angle = 0.30 * math.sin(2 * math.pi * t / 6.5 + 0.6)
        dx = 2.2 * math.sin(2 * math.pi * t / 8.0 + 1.2)
        dy = 1.6 * math.sin(2 * math.pi * t / 4.0)
        frame = img.rotate(angle, resample=Image.Resampling.BICUBIC, fillcolor=(12, 9, 18), translate=(round(dx), round(dy)))
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg failed")
    meta = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,codec_type,width,height",
        "-of", "json", str(out)
    ], text=True))
    video = next(s for s in meta["streams"] if s["codec_type"] == "video")
    audio = next(s for s in meta["streams"] if s["codec_type"] == "audio")
    print(json.dumps({"out": str(out), "tool": "LivLiv Player", "start_seconds": start,
                      "duration": float(meta["format"]["duration"]), "size_bytes": int(meta["format"]["size"]),
                      "width": video["width"], "height": video["height"], "video_codec": video["codec_name"],
                      "audio_codec": audio["codec_name"], "mouth_open_ratio": round(open_frames / n, 3),
                      "frames": n, "own_avatar": True}))


if __name__ == "__main__":
    main()