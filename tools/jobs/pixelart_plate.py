#!/usr/bin/env python3
"""pixelart_plate.py — one vertical 1080x1920 pixel-art plate from pixelart-gaussiansplat.

The viewer stops its clock with `?capture=1`, so every frame is rendered on demand by
`window.viewer.renderAt(t)`; this script drives that in its own headless Chromium (Playwright,
software WebGL), saves the frames and encodes them with ffmpeg (nearest-neighbour 2x so the art
pixels stay square).

    /opt/data/skills/.venv/bin/python tools/jobs/pixelart_plate.py \
        --scene hello --out out/pixelart-2026-11-29.mp4

Lessons from the first real runs, all of them paid for:
  * Spark sorts splats asynchronously — the first renderAt calls return the bare background,
    so warm up with 5 calls before trusting a frame.
  * 1080x1920 (and 540x960 for ~19 frames) locks the page and kills the CDP socket under the
    software rasteriser; render at 480x854 and upscale 2x.
  * Do not drive this through the shared browser-harness daemon: it needs a Chrome the cron
    does not have ("chrome-not-running") and competes with an interactive session for the tab.
    A private Playwright browser is self-contained.
"""
from __future__ import annotations

import argparse
import base64
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

REPO = Path("/opt/data/workspace/pixelart-gaussiansplat")
PORT = 5199
W, H = 480, 854


def server_up() -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/", timeout=3) as r:
            return r.status == 200
    except Exception:
        return False


def ensure_server() -> subprocess.Popen | None:
    if server_up():
        return None
    proc = subprocess.Popen(
        ["npm", "run", "dev", "--", "--host", "127.0.0.1", "--port", str(PORT)],
        cwd=REPO, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(40):
        time.sleep(1)
        if server_up():
            return proc
    proc.terminate()
    raise SystemExit("vite dev server did not come up on 127.0.0.1:%d" % PORT)


def capture(scene: str, px: int, n: int, out_dir: Path) -> int:
    import os

    from playwright.sync_api import sync_playwright

    # the shell's PLAYWRIGHT_BROWSERS_PATH points at /opt/hermes/tools, which has no matching
    # build; the real cache is under the profile home.
    os.environ.pop("PLAYWRIGHT_BROWSERS_PATH", None)
    out_dir.mkdir(parents=True, exist_ok=True)
    url = f"http://127.0.0.1:{PORT}/?s={scene}&capture=1&px={px}"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=[
            "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader",
            "--disable-gpu-sandbox", "--no-sandbox"])
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        page.goto(url, wait_until="load", timeout=120_000)
        deadline = time.time() + 120
        while time.time() < deadline:
            if page.evaluate("!!window.viewer?.renderAt"):
                break
            page.wait_for_timeout(1000)
        else:
            browser.close()
            raise SystemExit("viewer.renderAt never appeared — the scene failed to load")

        for _ in range(5):
            page.evaluate("window.viewer.renderAt(0)")
            page.wait_for_timeout(300)

        for i in range(n):
            page.evaluate(f"window.viewer.renderAt({i / 24:.4f})")
            data = page.evaluate("document.querySelector('canvas').toDataURL('image/png')")
            (out_dir / f"f{i:03d}.png").write_bytes(base64.b64decode(data.split(",", 1)[1]))
        browser.close()
    return len(list(out_dir.glob("*.png")))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--scene", default="hello")
    ap.add_argument("--frames", type=int, default=48)
    ap.add_argument("--px", type=int, default=3)
    a = ap.parse_args()

    if not (REPO / "node_modules").exists():
        raise SystemExit("run `npm install` in %s first" % REPO)

    out = Path(a.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="pixelart-", dir="/opt/data/cache/scratch"))
    frames = work / "frames"

    proc = ensure_server()
    try:
        got = capture(a.scene, a.px, a.frames, frames)
        if got != a.frames:
            raise SystemExit("capture failed: %d of %d frames" % (got, a.frames))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", "24",
                        "-i", str(frames / "f%03d.png"),
                        "-vf", "scale=1080:1920:flags=neighbor",
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(out)],
                       check=True)
    finally:
        if proc is not None:
            proc.terminate()
        shutil.rmtree(work, ignore_errors=True)

    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration,size:stream=codec_name,width,height",
                            "-of", "default=noprint_wrappers=1", str(out)],
                           capture_output=True, text=True).stdout.strip()
    print(f"pixelart plate: {out}\n{probe}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
