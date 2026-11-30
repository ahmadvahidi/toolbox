#!/usr/bin/env python3
"""pocket_tts.py — daily real artefact from Pocket TTS (kyutai-labs/pocket-tts).

Speaks one rotating German narration line with the local 100M CPU model and the cloned
"alba" prompt, writes an mp3, and prints evidence: text, sample rate, seconds of audio,
wall time, realtime factor. No network, no key, no quota.

    python3 tools/jobs/pocket_tts.py --out-dir out

Called by tools/toolbox_daily_use.py ("Pocket TTS" job). Uses the already-verified venv and
wrapper in workspace/pocket-tts-test so there is exactly one implementation to trust.
"""
import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time

WRAPPER = "/opt/data/workspace/pocket-tts-test/tts.py"
PTTS_PY = "/opt/data/workspace/pocket-tts-test/.venv/bin/python"

# One line per day, DOPEAK German lane — same register as the channel's voiceover script.
LINES = [
    "Der Aufbau ist einfach: erst die eine Szene, dann die Bewegung, am Ende der Ton.",
    "Kein Studio, keine Kamera. Nur ein Rechner, ein paar Zeilen Code und Geduld.",
    "Was heute noch Handarbeit ist, läuft morgen von selbst — genau darum geht es.",
    "Ich zeige jeden Schritt, auch die, die schiefgehen. Sonst lernt keiner etwas.",
    "Erst wenn man die Mechanik sieht, versteht man, warum es funktioniert.",
    "Zwölf Sekunden reichen, um eine Idee zu zeigen. Der Rest ist Wiederholung.",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="out")
    ap.add_argument("--text")
    ap.add_argument("--voice", default="alba")
    ap.add_argument("--lang", default="german")
    a = ap.parse_args()
    today = dt.date.today()
    text = a.text or LINES[today.toordinal() % len(LINES)]
    os.makedirs(a.out_dir, exist_ok=True)
    out = os.path.abspath(os.path.join(a.out_dir, f"pockettts-{today.isoformat()}.mp3"))
    if not (os.path.exists(PTTS_PY) and os.path.exists(WRAPPER)):
        print("pocket-tts venv or wrapper missing", file=sys.stderr)
        return 2
    t0 = time.monotonic()
    r = subprocess.run([PTTS_PY, WRAPPER, text, "--voice", a.voice,
                        "--lang", a.lang, "--out", out],
                       capture_output=True, text=True)
    wall = time.monotonic() - t0
    if r.returncode != 0 or not os.path.exists(out):
        print((r.stderr or r.stdout).strip()[-700:], file=sys.stderr)
        return r.returncode or 1
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", out],
                         capture_output=True, text=True).stdout.strip()
    secs = round(float(dur), 2) if dur else None
    print(json.dumps({"tool": "Pocket TTS", "text": text, "out": out,
                      "audio_s": secs, "wall_s": round(wall, 2),
                      "rtf": round(secs / wall, 2) if secs else None,
                      "bytes": os.path.getsize(out),
                      "cmd": "pocket-tts/wrapper " + a.lang + " " + a.voice},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
