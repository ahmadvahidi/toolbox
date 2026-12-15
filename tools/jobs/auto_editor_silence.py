#!/usr/bin/env python3
"""Daily auto-editor proof on real footage with measured injected silence.

Adds two seconds of silence at each end of a real clip, lets auto-editor find and
remove it, and measures the cut. The padded input is a test harness; the output is
not published automatically.
"""
import argparse
import datetime as dt
import glob
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

AUTO_EDITOR = "/opt/data/home/.local/bin/auto-editor"
PATTERNS = [
    "/opt/data/workspace/downloads/DgVRtLTN3s_/*.mp4",
    "/opt/data/workspace/downloads/DguV01GhUj-/*.mp4",
    "/opt/data/workspace/toolbox-repo/out/livliv-2026-12-13.mp4",
    "/opt/data/workspace/downloads/Dg3T9rrNehN/*.mp4",
    "/opt/data/workspace/toolbox-repo/out/openmontage-test.mp4",
]


def duration(path: Path) -> float:
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)
    ], text=True).strip())


def pick_source(day: dt.date) -> Path:
    sources = []
    for pattern in PATTERNS:
        sources.extend(sorted(glob.glob(pattern)))
    sources = [Path(p) for p in sources if Path(p).is_file()]
    if not sources:
        raise SystemExit("no real source clips available for auto-editor")
    return sources[day.toordinal() % len(sources)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args()
    day = dt.date.fromisoformat(args.date)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if not Path(AUTO_EDITOR).exists():
        raise SystemExit(f"auto-editor is not installed at {AUTO_EDITOR}")
    source = pick_source(day)
    stem = f"auto-editor-{args.date}"
    padded = out.with_name(stem + "-source.mp4")
    src_duration = duration(source)
    target = src_duration + 4.0

    ffmpeg = [
        "ffmpeg", "-y", "-v", "error", "-i", str(source),
        "-vf", "tpad=start_mode=clone:start_duration=2:stop_mode=clone:stop_duration=2",
        "-af", "adelay=delays=2000:all=1,apad=pad_dur=2",
        "-t", f"{target:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "160k", str(padded)
    ]
    subprocess.run(ffmpeg, check=True)
    started = time.time()
    run = subprocess.run([
        AUTO_EDITOR, str(padded), "--edit", "audio", "--margin", "0.2s",
        "--smooth", "0.2s,0.1s", "--output", str(out), "--progress", "none"
    ], text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    elapsed = round(time.time() - started, 3)
    padded_duration = duration(padded)
    out_duration = duration(out)
    removed = round(padded_duration - out_duration, 3)
    ok = removed >= 3.0 and 0.5 * src_duration <= out_duration <= padded_duration - 3.0
    result = {
        "out": str(out), "tool": "auto-editor", "source": str(source),
        "source_duration": round(src_duration, 3), "padded_duration": round(padded_duration, 3),
        "output_duration": round(out_duration, 3), "removed_seconds": removed,
        "elapsed_seconds": elapsed, "size_bytes": out.stat().st_size,
        "auto_editor_version": subprocess.check_output([AUTO_EDITOR, "--version"], text=True).strip(),
        "ok": ok, "test_harness_padded_input": True,
    }
    if not ok:
        raise SystemExit(json.dumps(result))
    print(json.dumps(result))


if __name__ == "__main__":
    main()