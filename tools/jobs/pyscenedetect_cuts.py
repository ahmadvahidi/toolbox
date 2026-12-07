#!/usr/bin/env python3
"""pyscenedetect_cuts.py — the wired job for PySceneDetect.

Why this tool earns a slot: every other lane renders or downloads clips, but nothing
measured where the cuts actually are. PySceneDetect gives a cut map (scene list) of real
clips plus a contact sheet of the first frame of every shot — the input an edit decision
list (yt-edit), a Short cut-down (yt-shorts) or a B-roll pick needs.

Daily artifact: cut map of the newest clips in out/ (up to 4, or one file via --clip) —
one contact-sheet PNG and one JSON with shot starts, shot lengths and mean shot length.
A single continuous render is reported as one shot with a measured length, not as an
invented cut. AV1 sources are measured through an h264 proxy (cv2 here cannot decode AV1).

    python3 tools/jobs/pyscenedetect_cuts.py --clip auto --out out/cuts-2026-12-07.jpg

The last stdout line is a JSON evidence record.
"""
import argparse
import glob
import json
import os
import subprocess
import sys

import cv2
import numpy as np
from scenedetect import ContentDetector, SceneManager, open_video

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FFPROBE = "ffprobe"


def clip_pool(limit):
    # skip our own cut sheets and throwaway -test renders: measure what would ship
    cands = [p for p in glob.glob(os.path.join(ROOT, "out", "*.mp4"))
             if not os.path.basename(p).startswith("cuts-")
             and "-test" not in os.path.basename(p)]
    return sorted(cands, key=os.path.getmtime, reverse=True)[:limit]


def probe(path):
    r = subprocess.run([FFPROBE, "-v", "error", "-print_format", "json",
                        "-show_format", "-show_streams", path],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffprobe failed: " + r.stderr[-300:])
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    num, den = v["r_frame_rate"].split("/")
    fps = float(num) / float(den or 1)
    return {"duration_s": round(float(d["format"]["duration"]), 3),
            "fps": round(fps, 3),
            "size": [int(v["width"]), int(v["height"])],
            "codec": v.get("codec_name", "?")}


def needs_proxy(codec):
    """cv2 in this venv decodes h264/hevc/vp9 but not AV1 — measure AV1 through a proxy."""
    return codec not in ("h264", "hevc", "vp8", "vp9", "mpeg4", "prores", "mjpeg")


def make_proxy(clip):
    dst = os.path.join("/opt/data/cache/scratch", "pysd-" + os.path.basename(clip))
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", dst],
                       capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(dst):
        sys.exit("proxy transcode failed: " + r.stderr[-300:])
    return dst


def detect(clip, meta, threshold):
    src, proxy = clip, None
    if needs_proxy(meta["codec"]):
        proxy = make_proxy(clip)
        src = proxy
    sm = SceneManager()
    sm.add_detector(ContentDetector(threshold=threshold,
                                    min_scene_len=max(1, int(meta["fps"] * 0.4))))
    sm.detect_scenes(open_video(src), show_progress=False)
    scenes = sm.get_scene_list()
    shots = ([(s.seconds, e.seconds) for s, e in scenes]
             if scenes else [(0.0, meta["duration_s"])])
    return src, shots, proxy


def sheet(items, out_path, cols=4, thumb_w=340):
    """items: list of (label, clip_path, start_seconds) — first frame of every shot."""
    thumbs, caps = [], {}
    for label, clip, start in items:
        cap = caps.get(clip)
        if cap is None:
            cap = caps[clip] = cv2.VideoCapture(clip)
        cap.set(cv2.CAP_PROP_POS_MSEC, start * 1000.0)
        ok, frame = cap.read()
        if not ok:
            continue
        h, w = frame.shape[:2]
        frame = cv2.resize(frame, (thumb_w, int(h * thumb_w / w)), interpolation=cv2.INTER_AREA)
        cv2.rectangle(frame, (0, 0), (frame.shape[1], 30), (16, 16, 16), -1)
        cv2.putText(frame, label, (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                    (255, 255, 255), 1, cv2.LINE_AA)
        thumbs.append(frame)
    for cap in caps.values():
        cap.release()
    if not thumbs:
        sys.exit("could not read frames for the contact sheet")
    th, tw = thumbs[0].shape[:2]
    rows = (len(thumbs) + cols - 1) // cols
    canvas = np.full((rows * th, cols * tw, 3), 22, np.uint8)
    for i, t in enumerate(thumbs):
        r, c = divmod(i, cols)
        canvas[r * th:r * th + t.shape[0], c * tw:c * tw + t.shape[1]] = t
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    cv2.imwrite(out_path, canvas, [cv2.IMWRITE_JPEG_QUALITY, 92])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clip", default="auto", help="video path, or 'auto' = newest clips in out/")
    ap.add_argument("--max-clips", type=int, default=4)
    ap.add_argument("--out", required=True, help="contact-sheet jpg path")
    ap.add_argument("--threshold", type=float, default=27.0, help="ContentDetector threshold")
    a = ap.parse_args()

    clips = clip_pool(a.max_clips) if a.clip == "auto" else [a.clip]
    if not clips:
        sys.exit("no clip in out/ to analyse — run a render lane first")

    items, per_clip, total_shots = [], [], 0
    for clip in clips:
        meta = probe(clip)
        src, shots, proxy = detect(clip, meta, a.threshold)
        for s, e in shots:
            # a shot often opens on a fade: sample just inside it, never the black first frame
            t = min(s + 0.2, max(s, e - 0.05))
            items.append((f"{os.path.basename(clip)[:12]} #{len(items) + 1} {s:.2f}s", src, t))
        lens = [round(b - a_, 2) for a_, b in shots]
        per_clip.append({"clip": clip, "codec": meta["codec"], "duration_s": meta["duration_s"],
                         "size": meta["size"], "cuts": len(shots) - 1, "proxy": proxy,
                         "shot_starts_s": [round(s, 2) for s, _ in shots],
                         "shot_lens_s": lens})
        total_shots += len(shots)
        print(f"{os.path.basename(clip):34s} {meta['size'][0]}x{meta['size'][1]}  "
              f"{meta['duration_s']:6.2f}s  shots={len(shots):2d}  lens={lens}")

    sheet(items[:12], a.out)
    json_path = os.path.splitext(a.out)[0] + ".json"
    all_lens = [x for c in per_clip for x in c["shot_lens_s"]]
    rec = {"clips": per_clip, "n_clips": len(per_clip), "n_shots": total_shots,
           "cuts": total_shots - len(per_clip),
           "mean_shot_s": round(sum(all_lens) / len(all_lens), 2),
           "threshold": a.threshold, "sheet_frames": min(len(items), 12),
           "out": a.out, "cut_map": json_path,
           "cmd": "scenedetect ContentDetector + cv2 contact sheet"}
    json.dump(rec, open(json_path, "w"), indent=1)
    print("sheet:", a.out)
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
