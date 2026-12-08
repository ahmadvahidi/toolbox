#!/usr/bin/env python3
"""ffmpeg_encode.py — the wired job for FFmpeg itself (not the ffmpeg-skill wrapper).

Answer the question every render on this box depends on: how fast can this CPU encode one
1080x1920 short, and what does a slower preset actually buy?  Take a real vertical clip that
already exists in out/, encode the same window twice with the ffmpeg binary (libx264 -preset
veryfast and -preset medium, same CRF), measure wall time / encode fps / bitrate / size, and
measure the quality delta with libvmaf (medium as reference, veryfast as distorted).

Deliverables: the medium-rung MP4, a poster frame, and one JSON evidence line on stdout.

    python3 tools/jobs/ffmpeg_encode.py --out out/ffmpeg-encode-2026-12-08.mp4
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "out")


def ff(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, **kw)


def probe(path):
    r = ff(["ffprobe", "-v", "error", "-print_format", "json",
            "-show_format", "-show_streams", path])
    return json.loads(r.stdout or "{}")


def vertical_seconds(path):
    d = probe(path)
    vs = [s for s in d.get("streams", []) if s.get("codec_type") == "video"]
    if not vs:
        return None
    v = vs[0]
    dur = float(d.get("format", {}).get("duration") or v.get("duration") or 0)
    return {"w": v.get("width"), "h": v.get("height"), "dur": dur,
            "audio": any(s.get("codec_type") == "audio" for s in d.get("streams", []))}


def pick_source(explicit, today):
    if explicit:
        return os.path.abspath(explicit)
    cands = []
    for p in glob.glob(os.path.join(OUT, "*.mp4")):
        base = os.path.basename(p)
        if today in base or "-trim" in base:
            continue
        try:
            info = vertical_seconds(p)
        except Exception:  # noqa: BLE001
            continue
        if not info or not info["w"] or info["h"] <= info["w"] or info["dur"] < 4:
            continue
        cands.append((os.path.getmtime(p), p, info))
    if not cands:
        return None
    cands.sort(reverse=True)
    return cands[0][1]


def encode(src, dst, preset, crf, seconds, audio):
    cmd = ["ffmpeg", "-y", "-hide_banner", "-nostdin",
           "-t", str(seconds), "-i", src,
           "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
           "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
           "-movflags", "+faststart"]
    cmd += ["-c:a", "aac", "-b:a", "128k"] if audio else ["-an"]
    cmd += [dst]
    t0 = time.monotonic()
    r = ff(cmd)
    wall = time.monotonic() - t0
    frames = [int(x) for x in re.findall(r"frame=\s*(\d+)", r.stderr or "")]
    if r.returncode != 0:
        raise RuntimeError((r.stderr or "")[-800:])
    info = probe(dst)
    fmt = info.get("format", {})
    out_secs = float(fmt.get("duration") or 0)
    nframes = max(frames) if frames else None
    return {"preset": preset, "crf": crf, "path": dst,
            "wall_s": round(wall, 2),
            "frames": nframes,
            "encode_fps": round(nframes / wall, 1) if nframes and wall else None,
            "seconds": round(out_secs, 3),
            "bytes": int(fmt.get("size") or os.path.getsize(dst)),
            "video_kbps": round(int(fmt.get("bit_rate") or 0) / 1000, 1),
            "x_realtime": round(out_secs / wall, 2) if wall else None}


def vmaf(ref, dist):
    """libvmaf on the same clip: medium is the reference, veryfast the distorted encode."""
    r = ff(["ffmpeg", "-hide_banner", "-nostdin", "-i", dist, "-i", ref,
            "-lavfi", "[0:v][1:v]libvmaf=log_fmt=json:log_path=-",
            "-f", "null", "-"])
    txt = (r.stdout or "") + (r.stderr or "")
    m = re.search(r'"vmaf"\s*:\s*([0-9.]+)', txt)
    if not m:
        m = re.search(r"VMAF score:\s*([0-9.]+)", txt)
    return round(float(m.group(1)), 2) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--source", default=None)
    ap.add_argument("--seconds", type=float, default=15.0)
    ap.add_argument("--crf", type=int, default=20)
    ap.add_argument("--no-vmaf", action="store_true")
    a = ap.parse_args()

    today = dt.date.today().isoformat()
    src = pick_source(a.source, today)
    if not src:
        print("no vertical source clip in out/", file=sys.stderr)
        return 2
    sinfo = vertical_seconds(src)
    if not sinfo or not sinfo.get("dur"):
        print(f"cannot read video streams from {src}", file=sys.stderr)
        return 2
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    stem = os.path.splitext(out)[0]
    fast = stem + "-veryfast.mp4"
    poster = stem + "-poster.jpg"

    secs = min(a.seconds, sinfo["dur"])
    try:
        rung_fast = encode(src, fast, "veryfast", a.crf, secs, sinfo["audio"])
        rung_slow = encode(src, out, "medium", a.crf, secs, sinfo["audio"])
    except RuntimeError as e:
        print(str(e), file=sys.stderr)
        return 1

    p = ff(["ffmpeg", "-y", "-hide_banner", "-nostdin", "-ss", "1", "-i", out,
            "-frames:v", "1", "-q:v", "3", poster])
    poster_ok = p.returncode == 0 and os.path.exists(poster)

    score = None if a.no_vmaf else vmaf(out, fast)

    rec = {
        "tool": "FFmpeg",
        "ffmpeg": ff(["ffmpeg", "-version"]).stdout.splitlines()[0].split(" Copyright")[0],
        "source": src,
        "source_size": [sinfo["w"], sinfo["h"]],
        "seconds": round(secs, 2),
        "crf": a.crf,
        "veryfast": rung_fast,
        "medium": rung_slow,
        "speed_ratio_medium_vs_veryfast": (round(rung_slow["wall_s"] / rung_fast["wall_s"], 2)
                                           if rung_fast["wall_s"] else None),
        "size_saving_medium_pct": (round(100 * (1 - rung_slow["bytes"] / rung_fast["bytes"]), 1)
                                   if rung_fast["bytes"] else None),
        "vmaf_veryfast_vs_medium": score,
        "poster": poster if poster_ok else None,
        "out": out,
    }
    print(json.dumps(rec))
    return 0


if __name__ == "__main__":
    sys.exit(main())
