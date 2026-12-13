#!/usr/bin/env python3
"""Daily video-shotcraft proof: render a rotating 3 s window of the real Ink Press template."""
import argparse
import datetime as dt
import json
from pathlib import Path
import subprocess
import time

TEMPLATE = Path("/opt/data/workspace/downloads/DguV01GhUj-/checkouts/video-shotcraft/template")
STARTS = [0, 220, 400, 600, 800, 995]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    if not (TEMPLATE / "node_modules").exists():
        subprocess.run(["npm", "ci", "--no-audit", "--no-fund"], cwd=TEMPLATE, check=True)
    start = STARTS[dt.date.today().toordinal() % len(STARTS)]
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    started = time.time()
    run = subprocess.run(["npx", "remotion", "render", "src/index.ts", "AiflPromo", str(out),
                          f"--frames={start}-{start + 89}", "--concurrency=1", "--log=error"],
                         cwd=TEMPLATE, text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    meta = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height",
        "-of", "json", str(out)
    ], text=True))
    video = next(s for s in meta["streams"] if s.get("width"))
    print(json.dumps({"out": str(out), "tool": "video-shotcraft", "frames": [start, start + 89],
                      "elapsed_seconds": round(time.time() - started, 2),
                      "duration": float(meta["format"]["duration"]),
                      "size_bytes": int(meta["format"]["size"]),
                      "width": video["width"], "height": video["height"], "codec": video["codec_name"]}))


if __name__ == "__main__":
    main()