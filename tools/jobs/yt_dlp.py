#!/usr/bin/env python3
"""yt_dlp.py — the wired job for yt-dlp.

yt-dlp is the source-intake tool behind almost every other lane: reels for fact-checks,
clips for B-roll, reference video for edits. The daily artifact is a licence-safe 12 s
720p section plus its metadata JSON and a poster frame, so the day leaves a real,
publishable clip on disk instead of a printed capability.

Only CC-BY / public-domain sources are in the cycle — an artifact of ours must stay
publishable.

    python3 tools/jobs/yt_dlp.py --out out/ytdlp-2026-12-04.mp4 [--url URL] [--start 60]

The last stdout line is a JSON evidence record: yt-dlp version, source, licence,
measured duration/size/format, poster path.
"""
import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys

YTDLP = shutil.which("yt-dlp") or "/opt/data/home/.local/bin/yt-dlp"
FFPROBE = shutil.which("ffprobe") or "ffprobe"

# licence-safe references only (Blender Foundation open movies, CC-BY 3.0 / CC-BY 4.0)
SOURCES = [
    ("aqz-KE-bpKQ", "Big Buck Bunny 60fps 4K", "CC-BY 3.0", "Blender Foundation"),
    ("eRsGyueVLvQ", "Sintel", "CC-BY 3.0", "Blender Foundation"),
    ("R6MlUcmOul8", "Tears of Steel", "CC-BY 3.0", "Blender Foundation"),
    ("Y-rmzh0PI3c", "Cosmos Laundromat", "CC-BY 4.0", "Blender Foundation"),
]


def probe(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-print_format", "json",
                        "-show_format", "-show_streams", path],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return {}
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--url", default=None)
    ap.add_argument("--start", type=int, default=None)
    ap.add_argument("--seconds", type=int, default=12)
    a = ap.parse_args()

    if not os.path.exists(YTDLP):
        print(f"yt-dlp not found at {YTDLP}", file=sys.stderr)
        return 2

    day = dt.date.fromisoformat(a.date)
    if a.url:
        url, title, lic, owner = a.url, a.url, "given", "-"
    else:
        vid, title, lic, owner = SOURCES[day.toordinal() % len(SOURCES)]
        url = f"https://www.youtube.com/watch?v={vid}"
    # rotate the segment so the daily clip is not the same 12 s every time
    start = a.start if a.start is not None else 40 + (day.toordinal() % 6) * 20
    end = start + a.seconds

    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    stem = os.path.splitext(out)[0]

    ver = subprocess.run([YTDLP, "--version"], capture_output=True, text=True).stdout.strip()
    cmd = [YTDLP, "--no-warnings", "--no-playlist", "--no-mtime",
           "-f", "bv*[height<=720]+ba/b[height<=720]/b",
           "--merge-output-format", "mp4",
           "--download-sections", f"*{start}-{end}",
           "--write-info-json",
           "-o", stem + ".%(ext)s", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print((r.stdout + r.stderr).strip()[-700:], file=sys.stderr)
        return r.returncode

    # yt-dlp may keep the container it downloaded; find whatever mp4 landed
    mp4 = next((stem + e for e in (".mp4", ".mkv", ".webm") if os.path.exists(stem + e)), None)
    if not mp4:
        print("yt-dlp reported success but no media file was written", file=sys.stderr)
        return 3
    if mp4 != out:
        os.replace(mp4, out)
    info_path = stem + ".info.json"

    doc = probe(out)
    fmt = doc.get("format") or {}
    vstream = next((s for s in doc.get("streams", []) if s.get("codec_type") == "video"), {})
    astream = next((s for s in doc.get("streams", []) if s.get("codec_type") == "audio"), {})

    poster = stem + "-poster.jpg"
    pr = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1", "-i", out,
                         "-frames:v", "1", "-q:v", "3", poster],
                        capture_output=True, text=True)
    if pr.returncode != 0 or not os.path.exists(poster):
        poster = None

    src_meta = {}
    if os.path.exists(info_path):
        try:
            j = json.load(open(info_path, encoding="utf-8"))
            src_meta = {k: j.get(k) for k in ("id", "title", "uploader", "upload_date",
                                              "license", "duration", "view_count")}
        except (ValueError, OSError):
            pass

    rec = {
        "tool": "yt-dlp",
        "version": ver,
        "out": out,
        "source_url": url,
        "source_title": src_meta.get("title") or title,
        "licence": src_meta.get("license") or lic,
        "owner": src_meta.get("uploader") or owner,
        "section": f"{start}-{end}s",
        "duration": round(float(fmt.get("duration") or 0), 2),
        "bytes": int(fmt.get("size") or os.path.getsize(out)),
        "size": [vstream.get("width"), vstream.get("height")],
        "vcodec": vstream.get("codec_name"),
        "acodec": astream.get("codec_name"),
        "info_json": info_path if os.path.exists(info_path) else None,
        "poster": poster,
    }
    print(json.dumps(rec))
    return 0


if __name__ == "__main__":
    sys.exit(main())
