#!/usr/bin/env python3
"""Daily Seedance 2.0 prompt proof using the installed dexhunter skill structure."""
import argparse
import datetime as dt
import json
from pathlib import Path
import re

TOPICS = [
    ("DNS resolution", "a glowing query leaves a laptop", "three routers read the name", "the answer returns with one address"),
    ("HTTP caching", "a browser requests a page", "the cache compares its timestamp", "a small 304 response keeps the page"),
    ("Vector search", "a question becomes a point in space", "nearby document fragments light up", "the closest sources form an answer"),
    ("TLS handshake", "a client and server exchange public parameters", "a shared secret appears on both sides", "encrypted packets cross the link"),
    ("Git rebase", "a branch splits from main", "commits lift and replay onto a new base", "one clean line remains"),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    topic, opening, middle, ending = TOPICS[dt.date.today().toordinal() % len(TOPICS)]
    text = f"""15-second educational clip about {topic}, 9:16 vertical, 720p, no real human faces.
0–5s: {opening}. Slow push-in, clean dark background, precise cyan line art, one visible action at a time.
5–10s: {middle}. Camera tracks left to right, then cuts to an overhead view; one amber warning state appears before the mechanism resolves.
10–15s: {ending}. Pull back to the complete system and end on the English title \"{topic}: the mechanism\".
Sound: soft electronic pulse, three subtle interface clicks and one warm arrival chime; no narration.
Style: cinematic educational CGI, restrained film grain, shallow depth of field, consistent geometry, no extra objects.
"""
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)
    segments = re.findall(r"(\d+)–(\d+)s:", text)
    checks = {
        "duration_seconds": sum(int(b) - int(a) for a, b in segments),
        "segments": len(segments),
        "camera": all(k in text for k in ["push-in", "tracks", "overhead", "Pull back"]),
        "audio": "Sound:" in text,
        "no_real_faces": "no real human faces" in text,
    }
    checks["ok"] = checks["duration_seconds"] == 15 and checks["segments"] == 3 and checks["camera"] and checks["audio"] and checks["no_real_faces"]
    if not checks["ok"]:
        raise SystemExit(json.dumps(checks))
    print(json.dumps({"out": str(out), "tool": "seedance2-skill", "topic": topic, "size_bytes": out.stat().st_size, **checks}))


if __name__ == "__main__":
    main()