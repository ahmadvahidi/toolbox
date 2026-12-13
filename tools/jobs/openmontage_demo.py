#!/usr/bin/env python3
"""Daily OpenMontage proof: render one checked-in zero-key demo."""
import argparse
import datetime as dt
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path("/opt/data/workspace/downloads/DguV01GhUj-/checkouts/OpenMontage")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    props = sorted((ROOT / "remotion-composer/public/demo-props").glob("*.json"))
    names = [p.stem for p in props]
    if not names:
        raise SystemExit("no OpenMontage demo props found")
    name = names[dt.date.today().toordinal() % len(names)]
    started = time.time()
    run = subprocess.run([sys.executable, "render_demo.py", name], cwd=ROOT, text=True, capture_output=True)
    if run.returncode:
        raise SystemExit((run.stderr or run.stdout)[-2000:])
    src = ROOT / "projects/demos/renders" / f"{name}.mp4"
    if not src.exists():
        raise SystemExit(f"expected render missing: {src}")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, out)
    meta = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height",
        "-of", "json", str(out)
    ], text=True))
    video = next(s for s in meta["streams"] if s.get("width"))
    print(json.dumps({"out": str(out), "tool": "OpenMontage", "demo": name,
                      "elapsed_seconds": round(time.time() - started, 2),
                      "duration": float(meta["format"]["duration"]),
                      "size_bytes": int(meta["format"]["size"]),
                      "width": video["width"], "height": video["height"], "codec": video["codec_name"]}))


if __name__ == "__main__":
    main()