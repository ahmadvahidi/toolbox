#!/usr/bin/env python3
"""Daily HyperFrames proof: author a portrait composition, check and render it."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

ROOT = Path("/opt/data/workspace/toolbox-repo")
CLI = ["node", "/opt/data/skills/hyperframes/scripts/plugin-cli.mjs", "--cli-version", "0.10.40"]
TOPICS = [
    ("HTML to MP4", "Ten video skills, tested in code.", "#77f2c2"),
    ("DNS in five seconds", "Name in, address out.", "#8ab4ff"),
    ("RAG, visually", "Retrieve, ground, answer.", "#ffd166"),
    ("TLS handshake", "Keys first, data second.", "#ff8fa3"),
    ("HTTP 304", "The cache already had it.", "#b8a1ff"),
]


def page(title: str, subtitle: str, accent: str) -> str:
    bars = "".join('<div class="bar"></div>' for _ in range(10))
    return f'''<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
:root {{ --ground:#080b14; --ink:#f7f8ff; --muted:#a9b2d0; --accent:{accent}; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1920px; overflow:hidden; background:var(--ground); }}
#root {{ width:100%; height:100%; position:relative; font-family:Arial,sans-serif; color:var(--ink); }}
#heading {{ position:absolute; left:90px; top:260px; font-size:92px; line-height:1.02; font-weight:800; letter-spacing:-4px; }}
#sub {{ position:absolute; left:94px; top:500px; color:var(--muted); font-size:38px; }}
#chart {{ position:absolute; left:95px; right:95px; bottom:300px; height:650px; display:flex; align-items:flex-end; gap:22px; }}
.bar {{ flex:1; height:650px; transform-origin:bottom; background:linear-gradient(180deg,var(--accent),#278b78); border-radius:18px 18px 4px 4px; }}
#footer {{ position:absolute; left:94px; bottom:190px; color:var(--muted); font-size:28px; letter-spacing:2px; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="5" data-width="1080" data-height="1920">
  <h1 id="heading" class="clip" data-start="0" data-duration="5" data-track-index="0">{title}</h1>
  <p id="sub" class="clip" data-start="0" data-duration="5" data-track-index="1">{subtitle}</p>
  <div id="chart" class="clip" data-start="0" data-duration="5" data-track-index="2">{bars}</div>
  <p id="footer" class="clip" data-start="0" data-duration="5" data-track-index="3">HYPERFRAMES · REAL RUN</p>
</div>
<script>
const tl = gsap.timeline({{paused:true}});
tl.fromTo("#heading", {{y:70,opacity:0}}, {{y:0,opacity:1,duration:.8,ease:"power3.out"}}, 0);
tl.fromTo("#sub", {{y:35,opacity:0}}, {{y:0,opacity:1,duration:.7,ease:"power2.out"}}, .25);
tl.fromTo(".bar", {{scaleY:.04,opacity:.35}}, {{scaleY:1,opacity:1,duration:.8,stagger:.28,ease:"power3.out"}}, .5);
tl.to("#heading", {{color:"{accent}",duration:.5}}, 3.7);
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>'''


def probe(path: Path) -> dict:
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=width,height,codec_name",
        "-of", "json", str(path)
    ], text=True)
    data = json.loads(raw)
    video = next(s for s in data["streams"] if s.get("width"))
    return {"duration": float(data["format"]["duration"]), "size_bytes": int(data["format"]["size"]),
            "width": video["width"], "height": video["height"], "codec": video["codec_name"]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    args = ap.parse_args()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    day = dt.date.fromisoformat(args.date)
    title, subtitle, accent = TOPICS[day.toordinal() % len(TOPICS)]
    project = ROOT / "out" / f"hyperframes-src-{args.date}"
    if project.exists():
        shutil.rmtree(project)
    project.mkdir(parents=True)
    (project / "index.html").write_text(page(title, subtitle, accent))
    (project / "hyperframes.json").write_text('{"skill":"hyperframes"}\n')
    started = time.time()
    check = subprocess.run(CLI + ["check", "--json"], cwd=project, text=True, capture_output=True)
    (project / "check.stdout").write_text(check.stdout)
    (project / "check.stderr").write_text(check.stderr)
    if check.returncode:
        raise SystemExit(check.stderr[-1500:] or check.stdout[-1500:])
    rendered = subprocess.run(CLI + ["render", "--quality", "draft", "--workers", "1", "-o", str(out)],
                              cwd=project, text=True, capture_output=True)
    (project / "render.stdout").write_text(rendered.stdout)
    (project / "render.stderr").write_text(rendered.stderr)
    if rendered.returncode:
        raise SystemExit(rendered.stderr[-1500:] or rendered.stdout[-1500:])
    result = {"out": str(out), "tool": "hyperframes", "topic": title, "elapsed_seconds": round(time.time() - started, 2), **probe(out)}
    print(json.dumps(result))


if __name__ == "__main__":
    main()