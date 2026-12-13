#!/usr/bin/env python3
"""Daily Stickman Director proof: rotate the two code-engine examples."""
import argparse
import datetime as dt
import json
from pathlib import Path
import subprocess
import time

SKILL = Path("/opt/data/workspace/downloads/DguV01GhUj-/checkouts/stickman-video-director/skills/directing-stickman-videos")
MEI = Path("/opt/data/workspace/toolbox-repo/tools/jobs/stickman_mei_render.cjs")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args()
    day = dt.date.fromisoformat(args.date)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    example = "causal" if day.toordinal() % 2 == 0 else "mei"
    if example == "causal":
        cmd = ["node", str(SKILL / "examples/b5-causal-interruption/render-demo.cjs"), "--output", str(out)]
    else:
        cmd = ["node", str(MEI), "--output", str(out)]
    started = time.time()
    run = subprocess.run(cmd, cwd=SKILL, text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    meta = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate",
        "-of", "json", str(out)
    ], text=True))
    video = next(s for s in meta["streams"] if s.get("width"))
    print(json.dumps({"out": str(out), "tool": "stickman-video-director", "example": example,
                      "elapsed_seconds": round(time.time() - started, 2),
                      "duration": float(meta["format"]["duration"]),
                      "size_bytes": int(meta["format"]["size"]),
                      "width": video["width"], "height": video["height"],
                      "fps": video["r_frame_rate"], "codec": video["codec_name"]}))


if __name__ == "__main__":
    main()