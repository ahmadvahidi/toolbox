#!/usr/bin/env python3
"""Daily cartoon-3d-short proof: alternate synthesized score and real-video QA."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path("/opt/data/workspace/toolbox-repo")
SKILL = Path("/opt/data/workspace/downloads/DguV01GhUj-/checkouts/claude-animated-shorts")
AUDIO = SKILL / "templates/audio"
QA = SKILL / "templates/scripts/short_qa.py"
FALLBACK = Path("/opt/data/workspace/downloads/DguV01GhUj-/artifacts/video-use/video_use_edit.mp4")


def audio_job(out: Path) -> dict:
    wav = out.with_suffix(".wav")
    code = (
        "import sys; sys.path.insert(0, sys.argv[1]); import music; from dsp import write_wav; "
        "b=music.build(); data,_=music.render(b); write_wav(sys.argv[2], data); print(data.shape)"
    )
    started = time.time()
    run = subprocess.run([sys.executable, "-c", code, str(AUDIO), str(wav)], text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-codec:a", "libmp3lame", "-b:a", "192k", str(out)], check=True)
    wav.unlink()
    meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "json", str(out)], text=True))
    return {"out": str(out), "tool": "claude-animated-shorts", "mode": "score",
            "elapsed_seconds": round(time.time() - started, 2),
            "duration": float(meta["format"]["duration"]), "size_bytes": int(meta["format"]["size"])}


def qa_job(out: Path, date: str) -> dict:
    clips = sorted((ROOT / "out").glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    source = clips[0] if clips else FALLBACK
    qa_dir = ROOT / "out" / f"cartoon-qa-{date}"
    if qa_dir.exists():
        shutil.rmtree(qa_dir)
    started = time.time()
    run = subprocess.run([sys.executable, str(QA), str(source), str(qa_dir)], text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    shutil.copy2(qa_dir / "report.md", out)
    report = out.read_text()
    motion = next((line for line in report.splitlines() if line.startswith("MOTION")), "")
    return {"out": str(out), "tool": "claude-animated-shorts", "mode": "qa", "source": str(source),
            "qa_dir": str(qa_dir), "elapsed_seconds": round(time.time() - started, 2),
            "size_bytes": out.stat().st_size, "motion": motion}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    day = dt.date.fromisoformat(args.date)
    if day.toordinal() % 2 == 0:
        out = out.with_suffix(".mp3")
        result = audio_job(out)
    else:
        out = out.with_suffix(".md")
        result = qa_job(out, args.date)
    print(json.dumps(result))


if __name__ == "__main__":
    main()