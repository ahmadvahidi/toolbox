#!/usr/bin/env python3
"""ffmpeg_skill.py — the wired job for kajisho5/ffmpeg-skill.

Takes a real clip already on this box and puts it through the skill's own pipeline
(probe -> trim -> reels export -> delivery check -> contact sheet), because the point of
the toolbox is a delivered file, not a printed capability list.

    python3 tools/jobs/ffmpeg_skill.py --out out/reels-2026-12-03.mp4 [--source file.mp4]

The last stdout line is a JSON evidence record: sizes, duration, loudness, check rows, paths.
"""
import argparse
import json
import os
import subprocess
import sys

SKILL = os.environ.get(
    "FFMPEG_SKILL_DIR",
    "/opt/data/home/.npm/_npx/68061714b7cd6c40/node_modules/ffmpeg-skill",
)
PY = sys.executable
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# real vertical material this box already produced; newest wins
CANDIDATES = [
    os.path.join(ROOT, "out", "surface-wrap-demo-2026-12-01.mp4"),
    "/opt/data/workspace/codevember-kit/out/test-shatter-motion.mp4",
]


def run(script, *args):
    cmd = [PY, os.path.join(SKILL, "scripts", script), *args]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r


def parse_json(text):
    """ffmpeg-skill prints one JSON document per call; take the last balanced object."""
    text = text.strip()
    if not text:
        return {}
    try:
        return json.loads(text)
    except ValueError:
        pass
    start = text.find("{")
    while start != -1:
        depth = 0
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i + 1])
                    except ValueError:
                        break
        start = text.find("{", start + 1)
    return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--source", default=None)
    ap.add_argument("--seconds", type=float, default=15.0)
    ap.add_argument("--platform", default="reels")
    a = ap.parse_args()

    src = a.source or next((p for p in CANDIDATES if os.path.exists(p)), None)
    if not src:
        print("no source clip on this box", file=sys.stderr)
        return 2

    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    stem = os.path.splitext(out)[0]
    trim = stem + "-trim.mp4"
    sheet = stem + "-tiles.png"

    p = run("probe.py", src, "--json")
    probe = parse_json(p.stdout)
    if p.returncode != 0:
        print(p.stderr.strip()[-500:], file=sys.stderr)
        return p.returncode

    t = run("fit.py", src, "-o", trim, "--duration", str(a.seconds), "--method", "trim",
            "--fps", "30", "--overwrite", "--json-brief")
    if t.returncode != 0:
        print(t.stdout.strip()[-600:] or t.stderr.strip()[-600:], file=sys.stderr)
        return t.returncode
    trim_doc = parse_json(t.stdout)

    e = run("export.py", trim, "--preset", a.platform, "-o", out, "--overwrite", "--json-brief")
    if e.returncode != 0:
        print(e.stdout.strip()[-600:] or e.stderr.strip()[-600:], file=sys.stderr)
        return e.returncode
    export_doc = parse_json(e.stdout)

    c = run("check.py", out, "--platform", a.platform, "--json")
    check_doc = parse_json(c.stdout)

    sheet_ok = False
    if os.path.exists(out):
        lk = run("look.py", out, "--tiles", "3x2", "--width", "720", "-o", sheet,
                 "--overwrite", "--json-brief")
        sheet_ok = lk.returncode == 0 and os.path.exists(sheet)

    final = probe_of(out)
    rows = check_doc.get("rows") or check_doc.get("checks") or []
    fails = [r.get("name") for r in rows if str(r.get("status", "")).upper() == "FAIL"]
    by_name = {r.get("check"): r.get("value") for r in rows}
    rec = {
        "tool": "ffmpeg-skill",
        "source": src,
        "source_size": [probe.get("video", {}).get("width"), probe.get("video", {}).get("height")],
        "out": out,
        "out_size": [final.get("video", {}).get("width"), final.get("video", {}).get("height")],
        "duration": final.get("duration"),
        "bytes": final.get("size_bytes"),
        "fps": final.get("video", {}).get("fps"),
        "loudness_lufs": (final.get("audio") or {}).get("integrated_loudness") or by_name.get("loudness"),
        "true_peak": by_name.get("true peak"),
        "trim": trim_doc.get("wrote") or trim,
        "export": export_doc.get("wrote") or out,
        "check_status": check_doc.get("status"),
        "check_fails": fails,
        "check_rows": len(rows),
        "tiles": sheet if sheet_ok else None,
    }
    print(json.dumps(rec))
    return 0 if not fails else 1


def probe_of(path):
    r = run("probe.py", path, "--json")
    return parse_json(r.stdout)


if __name__ == "__main__":
    sys.exit(main())
