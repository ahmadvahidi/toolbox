#!/usr/bin/env python3
"""Daily Remotion Agent Skills proof: render the installed skill's own small composition."""
import argparse
import datetime as dt
import json
from pathlib import Path
import subprocess
import time

PROJECT = Path("/opt/data/workspace/downloads/DguV01GhUj-/artifacts/remotion-skills")
TOPICS = [
    ("DNS resolves the name", "#77f2c2"),
    ("HTTP cache, measured", "#8ab4ff"),
    ("Vector search, visually", "#ffd166"),
    ("TLS starts with keys", "#ff8fa3"),
    ("Git rebase, frame by frame", "#b8a1ff"),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    title, accent = TOPICS[dt.date.today().toordinal() % len(TOPICS)]
    props = PROJECT / "daily-props.json"
    props.write_text(json.dumps({"title": title, "accent": accent}))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    started = time.time()
    run = subprocess.run(["npx", "remotion", "render", "src/index.ts", "SkillTest", str(out),
                          "--props", str(props), "--license-key=free-license", "--is-production=false",
                          "--concurrency=1", "--log=error"], cwd=PROJECT, text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    meta = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height",
        "-of", "json", str(out)
    ], text=True))
    video = next(s for s in meta["streams"] if s.get("width"))
    print(json.dumps({"out": str(out), "tool": "remotion-skills", "topic": title,
                      "elapsed_seconds": round(time.time() - started, 2),
                      "duration": float(meta["format"]["duration"]),
                      "size_bytes": int(meta["format"]["size"]),
                      "width": video["width"], "height": video["height"], "codec": video["codec_name"]}))


if __name__ == "__main__":
    main()