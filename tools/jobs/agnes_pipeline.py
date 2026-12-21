#!/usr/bin/env python3
"""agnes_pipeline.py — drive lcy362/agnes-video-generator's manuscript pipeline for real.

What is real here: Edge TTS narration (free, no key), word-cue subtitle alignment, subtitle
burn-in, per-scene video assembly and the final concat — all of the repo's own code on ffmpeg.

What is served by the repo's own mock: the three paid/billed API boundaries (screenwriter chat,
image, video). The mock's "generated shot" is not a testsrc pattern here — we hand it a real
vertical clip from our own out/ folder, so the picture in the artifact is real footage.

Run:
    /opt/data/home/.venvs/agnes/bin/python tools/jobs/agnes_pipeline.py \
        --out out/agnes-2026-12-21.mp4
"""
import argparse
import asyncio
import datetime as dt
import json
import os
import shutil
import subprocess
import sys

REPO = "/opt/data/workspace/tools/agnes-video-generator"
WORKROOT = "/opt/data/cache/scratch/agnes-run"

# German narration, one paragraph per scene. Rotates by day so the daily job is not a rerun.
TOPICS = [
    ("Zahnradgetriebe",
     "Ein Zahnradgetriebe überträgt Kraft über die Zähne zweier Räder. "
     "Das kleine Rad dreht sich schneller, das große langsamer.\n\n"
     "Das Verhältnis der Zähnezahlen bestimmt die Übersetzung. "
     "Bei zwanzig zu vierzig Zähnen halbiert sich die Drehzahl.\n\n"
     "Das Drehmoment verdoppelt sich dabei. "
     "Deshalb setzt jedes Fahrzeuggetriebe auf diesen Tausch von Drehzahl gegen Kraft."),
    ("TCP-Handshake",
     "Bevor zwei Rechner Daten senden, bauen sie eine Verbindung auf. "
     "Der Client schickt ein SYN-Paket mit einer zufälligen Sequenznummer.\n\n"
     "Der Server antwortet mit SYN-ACK und bestätigt damit den Empfang. "
     "Zugleich nennt er seine eigene Sequenznummer.\n\n"
     "Der Client bestätigt mit ACK, und die Verbindung steht. "
     "Drei Pakete reichen, damit beide Seiten synchron sind."),
    ("Wasserschlag",
     "Fließt Wasser in einer Leitung und schließt ein Ventil plötzlich, "
     "staut sich die Bewegung. Der Druck steigt in Millisekunden stark an.\n\n"
     "Diese Druckwelle läuft mit Schallgeschwindigkeit durch das Rohr "
     "und prallt am anderen Ende zurück.\n\n"
     "Deshalb schließen große Anlagen ihre Ventile langsam. "
     "Ein Druckausgleichsgefäß nimmt die Spitze auf."),
]


def pick_shot(explicit: str | None = None) -> str:
    """A real clip from our own output, used as the mock's 'generated' shot."""
    stable = "/opt/data/workspace/toolbox-repo/data/shots/agnes-shot8s.mp4"
    for cand in (explicit, os.environ.get("AGNES_SHOT"), stable,
                 "/opt/data/workspace/techshort/out/sculta-1796720519.mp4",
                 "/opt/data/workspace/techshort/out/nvdriver-1796634097.mp4"):
        if cand and os.path.exists(cand):
            return cand
    raise SystemExit("no real shot clip found; set --shot or AGNES_SHOT")


async def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--voice", default="de-DE-KatjaNeural")
    ap.add_argument("--topic", default=None, help="topic name from the rotation")
    ap.add_argument("--shot", default=None, help="clip used as the mock's generated shot")
    ap.add_argument("--font", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    ap.add_argument("--keep", action="store_true", help="keep the work dir")
    args = ap.parse_args()

    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    if os.path.join(REPO, "tests") not in sys.path:
        sys.path.insert(0, os.path.join(REPO, "tests"))

    day = dt.date.today()
    name, text = next(t for i, t in enumerate(TOPICS) if i == day.toordinal() % len(TOPICS)) \
        if args.topic is None else next(t for t in TOPICS if t[0] == args.topic)

    workdir = os.path.join(WORKROOT, f"run-{day.isoformat()}")
    shutil.rmtree(workdir, ignore_errors=True)
    os.makedirs(workdir, exist_ok=True)
    os.environ["AGNES_REGRESSION_WORKING_DIR"] = os.path.realpath(workdir)
    os.environ.setdefault("AGNES_API_KEY", "no-key-needed-for-this-run")

    # ── patch only the three paid API boundaries + rate limiter (same set the repo's
    #    own mock regression uses); Edge TTS stays REAL ──
    from mock_regression import mock_apis as M
    from core.api import rate_limiter

    shot = pick_shot(args.shot)
    cover = os.path.join(REPO, "test_ref.png")
    M.get_test_video_path = lambda: shot
    M.get_test_image_path = lambda: cover

    patches = {
        "core.api.agnes_video": ("AgnesVideoAPI", M.MockAgnesVideoAPI),
        "core.pipelines.simple_video": ("AgnesVideoAPI", M.MockAgnesVideoAPI),
        "core.pipelines.creative.pipeline": ("AgnesVideoAPI", M.MockAgnesVideoAPI),
        "core.pipelines.manuscript_video": ("AgnesVideoAPI", M.MockAgnesVideoAPI),
        "core.pipelines.anchor_video": ("AgnesVideoAPI", M.MockAgnesVideoAPI),
        "core.pipelines.poetry_video": ("AgnesVideoAPI", M.MockAgnesVideoAPI),
        "core.api.agnes_image": ("AgnesImageAPI", M.MockAgnesImageAPI),
        "core.pipelines.creative.pipeline": ("AgnesImageAPI", M.MockAgnesImageAPI),
        "core.pipelines.anchor_video": ("AgnesImageAPI", M.MockAgnesImageAPI),
        "core.api.agnes_chat": ("AgnesChatAPI", M.MockAgnesChatAPI),
        "core.screenwriter": ("AgnesChatAPI", M.MockAgnesChatAPI),
    }
    import importlib
    seen = set()
    for mod_name, (attr, repl) in patches.items():
        if mod_name in seen:
            continue
        try:
            mod = importlib.import_module(mod_name)
        except Exception as exc:  # noqa: BLE001 - module set differs between versions
            print(f"[patch] skip {mod_name}: {exc}")
            continue
        if hasattr(mod, attr):
            setattr(mod, attr, repl)
    for m in ("core.api.rate_limiter", "core.api.agnes_video",
              "core.api.agnes_chat", "core.api.agnes_image"):
        try:
            importlib.import_module(m)
        except Exception:
            pass
    rate_limiter.get_rate_limiter = lambda: M.MockRateLimiter()
    for m in ("core.api.agnes_video", "core.api.agnes_chat", "core.api.agnes_image"):
        if m in sys.modules and hasattr(sys.modules[m], "get_rate_limiter"):
            setattr(sys.modules[m], "get_rate_limiter", lambda: M.MockRateLimiter())

    from models.task import (AudioConfig, ManuscriptVideoTask, SubtitleConfig,
                             SubtitleStyle)
    from core.pipelines.manuscript_video import ManuscriptVideoPipeline

    state = ManuscriptVideoTask(
        task_type="manuscript",
        creative_name=f"daily-{name.lower()}",
        manuscript_text=text,
        video_width=1080,
        video_height=1920,
        audio_config=AudioConfig(enabled=True, voice=args.voice, rate="+8%"),
        subtitle_config=SubtitleConfig(
            enabled=True,
            style=SubtitleStyle(font=args.font, fontsize=40,
                                position=("center", "bottom-160")),
        ),
    )

    pipeline = ManuscriptVideoPipeline(api_key="mock", task_id=f"agnes-{day.isoformat()}",
                                       dir_name=workdir)
    final = await pipeline.run(state)
    if not os.path.exists(final):
        raise SystemExit(f"pipeline returned a missing file: {final}")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    shutil.copy2(final, args.out)

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,size:stream=index,codec_type,codec_name,width,height",
         "-of", "json", args.out], capture_output=True, text=True).stdout
    info = json.loads(probe or "{}")
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), {})
    a = next((s for s in streams if s.get("codec_type") == "audio"), {})
    scenes = len([s for s in (state.scenes or []) ])
    srt = [f for f in os.listdir(workdir) if f.endswith(".srt")] if os.path.isdir(workdir) else []
    report = {
        "topic": name,
        "voice": args.voice,
        "shot": shot,
        "scenes": scenes,
        "final": os.path.abspath(args.out),
        "bytes": os.path.getsize(args.out),
        "duration_s": round(float(info.get("format", {}).get("duration", 0)), 3),
        "video": f"{v.get('codec_name')} {v.get('width')}x{v.get('height')}",
        "audio": a.get("codec_name"),
        "srt_files": srt,
    }
    print(json.dumps(report, indent=2))
    if not args.keep:
        shutil.rmtree(workdir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
