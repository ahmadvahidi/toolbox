#!/usr/bin/env python3
"""Google Flow style-suffix lab.

The ten names in the owner's reference are prompt suffixes, not ten video models.
This job keeps the exact Flow prompt and renders a local, labelled style study for
each one. It is a fallback while Flow/Veo generation is unavailable: the MP4s are
code-rendered studies, not Veo output and not for direct channel upload.
"""
import argparse
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = ROOT / "docs/artifacts/google-flow-styles-2026-12-15/base-fox.png"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
W, H, FPS, SECONDS = 960, 540, 24, 4
BASE_PROMPT = (
    "A red fox with a blue-tipped tail and yellow scarf sits on a rock beside a "
    "glowing forest pond at night; fireflies drift, water ripples, and the fox "
    "turns its head toward camera."
)
STYLES = [
    "Pop Comic", "Claymation", "8-Bit Retro", "Needle Felt", "Rubber Hose",
    "Brick Builder", "Sketchbook", "Sand Animation", "Crayon Drawing", "Neon Lines",
]
SLOW_MOTION = {"Claymation", "8-Bit Retro", "Rubber Hose", "Brick Builder",
               "Sketchbook", "Sand Animation", "Crayon Drawing"}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def quantize(frame, levels):
    x = frame.astype(np.float32) / 255.0 * (levels - 1)
    return np.rint(x).astype(np.uint8) * (255 // (levels - 1))


def add_noise(frame, amount, seed):
    rng = np.random.default_rng(seed)
    noise = rng.normal(0, amount, frame.shape).astype(np.float32)
    return np.clip(frame.astype(np.float32) + noise, 0, 255).astype(np.uint8)


class StyleLab:
    def __init__(self, source):
        src = cv2.imread(str(source), cv2.IMREAD_COLOR)
        if src is None:
            raise RuntimeError(f"cannot read source image: {source}")
        # Centre-crop the 544x295 reference to exact 16:9, then scale once.
        h, w = src.shape[:2]
        target_w = int(h * 16 / 9)
        x0 = max(0, (w - target_w) // 2)
        src = src[:, x0:x0 + target_w]
        self.source = cv2.resize(src, (W, H), interpolation=cv2.INTER_LANCZOS4)
        self.yy, self.xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.halftone = self._halftone_mask()
        self.studs = self._stud_overlay()
        self.paper = self._paper_texture()
        self.vignette = self._vignette()
        rgb = cv2.cvtColor(self.source, cv2.COLOR_BGR2RGB)
        self.palette = Image.fromarray(rgb).quantize(colors=16, method=Image.Quantize.MEDIANCUT)

    def _halftone_mask(self):
        mask = np.zeros((H, W), np.uint8)
        gray = cv2.cvtColor(self.source, cv2.COLOR_BGR2GRAY)
        for y in range(4, H, 9):
            for x in range(4, W, 9):
                darkness = 1.0 - float(gray[y, x]) / 255.0
                radius = int(round(darkness * 3.2))
                if radius > 0:
                    cv2.circle(mask, (x, y), radius, 255, -1, cv2.LINE_AA)
        return cv2.GaussianBlur(mask, (3, 3), 0)

    def _stud_overlay(self):
        overlay = np.full((H, W, 3), 128, np.uint8)
        for y in np.linspace(4, H - 4, 68):
            for x in np.linspace(4, W - 4, 120):
                p = (int(round(x)), int(round(y)))
                cv2.circle(overlay, (p[0] - 1, p[1] - 1), 2, (230, 230, 230), -1, cv2.LINE_AA)
                cv2.circle(overlay, (p[0] + 1, p[1] + 1), 2, (60, 60, 60), -1, cv2.LINE_AA)
        return overlay

    def _paper_texture(self):
        rng = np.random.default_rng(41)
        fine = rng.normal(0, 7, (H, W, 1)).astype(np.float32)
        coarse = cv2.resize(rng.normal(0, 10, (H // 12, W // 12)).astype(np.float32),
                            (W, H), interpolation=cv2.INTER_CUBIC)
        return fine + coarse[..., None]

    def _vignette(self):
        x = (self.xx / W - 0.5) * 2
        y = (self.yy / H - 0.5) * 2
        return np.clip(1.0 - 0.30 * (x * x + y * y), 0.55, 1.0).astype(np.float32)

    def base(self, t):
        zoom = 1.0 + 0.055 * t
        matrix = cv2.getRotationMatrix2D((W / 2, H / 2), 0, zoom)
        matrix[0, 2] += 7 * np.sin(t * np.pi)
        matrix[1, 2] += 3 * np.cos(t * np.pi)
        frame = cv2.warpAffine(self.source, matrix, (W, H),
                               flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # A shallow water ripple in the lower third.
        mask = np.clip((self.yy - H * 0.58) / (H * 0.42), 0, 1)
        map_x = self.xx + mask * 2.2 * np.sin(self.yy / 18.0 + t * 7.0)
        map_y = self.yy + mask * 1.2 * np.cos(self.xx / 26.0 + t * 6.0)
        frame = cv2.remap(frame, map_x, map_y, cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REFLECT)
        # Fireflies are part of the source scene, so the style filters transform them too.
        glow = frame.copy()
        for i in range(9):
            fx = int(W * (0.08 + 0.095 * i) + 12 * np.sin(t * 3.1 + i))
            fy = int(H * (0.20 + 0.045 * (i % 5)) + 8 * np.cos(t * 2.7 + i * 0.8))
            cv2.circle(glow, (fx, fy), 3, (150, 245, 255), -1, cv2.LINE_AA)
            cv2.circle(glow, (fx, fy), 9, (80, 170, 220), -1, cv2.LINE_AA)
        return cv2.addWeighted(glow, 0.28, frame, 0.72, 0)

    def apply(self, style, frame, t, seed):
        if style == "Pop Comic":
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[..., 1] = np.clip(hsv[..., 1] * 1.45, 0, 255)
            out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
            out = quantize(out, 5)
            gray = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)
            edges = cv2.dilate(cv2.Canny(gray, 70, 150), np.ones((2, 2), np.uint8))
            out[edges > 0] = (out[edges > 0] * 0.16).astype(np.uint8)
            out[:, :, 0] = np.roll(out[:, :, 0], -1, axis=1)
            out[:, :, 2] = np.roll(out[:, :, 2], 1, axis=1)
            dots = self.halftone.astype(np.float32) / 255.0
            out = (out.astype(np.float32) * (1 - 0.42 * dots[..., None])).astype(np.uint8)
            return out

        if style == "Claymation":
            out = cv2.bilateralFilter(frame, 9, 72, 72)
            out = quantize(out, 7)
            fingerprint = cv2.resize(self.paper, (W, H))
            out = np.clip(out.astype(np.float32) + fingerprint[..., None] * 0.24, 0, 255)
            return add_noise(out.astype(np.uint8), 4.0, seed)

        if style == "8-Bit Retro":
            small = cv2.resize(frame, (160, 90), interpolation=cv2.INTER_AREA)
            rgb = Image.fromarray(cv2.cvtColor(small, cv2.COLOR_BGR2RGB))
            indexed = rgb.quantize(palette=self.palette, dither=Image.Dither.NONE)
            out = cv2.cvtColor(np.array(indexed.convert("RGB")), cv2.COLOR_RGB2BGR)
            out = cv2.resize(out, (W, H), interpolation=cv2.INTER_NEAREST)
            out[1::4, :, :] = (out[1::4, :, :].astype(np.float32) * 0.80).astype(np.uint8)
            return out

        if style == "Needle Felt":
            out = cv2.edgePreservingFilter(frame, flags=1, sigma_s=48, sigma_r=0.34)
            out = cv2.bilateralFilter(out, 7, 45, 45)
            fiber = self.paper * 0.65
            out = np.clip(out.astype(np.float32) + fiber, 0, 255).astype(np.uint8)
            gray = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)
            fuzz = cv2.GaussianBlur(cv2.Canny(gray, 55, 120), (5, 5), 0).astype(np.float32) / 255.0
            rng = np.random.default_rng(seed)
            wool = rng.normal(0, 25, (H, W, 1)).astype(np.float32)
            out = np.clip(out.astype(np.float32) + wool * fuzz[..., None], 0, 255).astype(np.uint8)
            hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[..., 1] = np.clip(hsv[..., 1] * 1.16, 0, 255)
            return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

        if style == "Rubber Hose":
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (3, 3), 0)
            gray = np.power(gray.astype(np.float32) / 255.0, 0.58) * 255.0
            gray = np.clip((gray - 128) * 1.15 + 128, 0, 255).astype(np.uint8)
            ink = quantize(gray[..., None], 4)[..., 0]
            edges = cv2.dilate(cv2.Canny(gray, 60, 135), np.ones((2, 2), np.uint8))
            ink[edges > 0] = 42
            out = cv2.merge([(ink * 0.80).astype(np.uint8),
                             (ink * 0.93).astype(np.uint8), ink])
            out = add_noise(out, 6.0, seed)
            out = (out.astype(np.float32) * (0.85 + 0.15 * self.vignette[..., None])).astype(np.uint8)
            # Old-film vertical weave and slight barrel wobble.
            map_x = self.xx + 1.8 * np.sin(self.yy / 52.0 + t * 8.0)
            map_y = self.yy + 1.3 * np.sin(self.xx / 70.0 + t * 5.0)
            return cv2.remap(out, map_x, map_y, cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_REFLECT)

        if style == "Brick Builder":
            small = cv2.resize(frame, (120, 68), interpolation=cv2.INTER_AREA)
            mosaic = cv2.resize(quantize(small, 10), (W, H), interpolation=cv2.INTER_NEAREST)
            out = cv2.addWeighted(mosaic, 0.86, self.studs, 0.14, 0)
            return add_noise(out, 2.4, seed)

        if style == "Sketchbook":
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            inv = 255 - gray
            blur = cv2.GaussianBlur(inv, (21, 21), 0)
            sketch = cv2.divide(gray, 255 - blur, scale=256)
            sketch = np.clip((sketch.astype(np.float32) - 8) * 1.08, 0, 255)
            paper_color = np.array([224, 239, 246], np.float32)
            out = sketch[..., None].astype(np.float32) / 255.0 * paper_color
            out += self.paper * 0.45
            # Sparse graphite hatching follows the dark side of the scene.
            hatch = ((self.xx + self.yy * 0.65) % 11 < 1.2).astype(np.float32)
            dark = np.clip((150 - sketch) / 150, 0, 1)
            out *= 1 - (0.16 * hatch * dark)[..., None]
            return np.clip(out, 0, 255).astype(np.uint8)

        if style == "Sand Animation":
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(gray)
            b = np.interp(gray, [0, 128, 255], [20, 75, 158])
            g = np.interp(gray, [0, 128, 255], [32, 126, 211])
            r = np.interp(gray, [0, 128, 255], [52, 176, 246])
            out = cv2.merge([b, g, r]).astype(np.float32)
            grain = self.paper * 0.8 + np.random.default_rng(seed).normal(0, 7, (H, W, 1))
            out += grain
            return np.clip(out, 0, 255).astype(np.uint8)

        if style == "Crayon Drawing":
            out = cv2.edgePreservingFilter(frame, flags=1, sigma_s=42, sigma_r=0.40)
            out = quantize(out, 8)
            hsv = cv2.cvtColor(out, cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[..., 1] = np.clip(hsv[..., 1] * 1.30, 0, 255)
            out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
            out = np.clip(out.astype(np.float32) + self.paper * 1.15, 0, 255).astype(np.uint8)
            gray = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 65, 135)
            edges = cv2.dilate(edges, np.ones((2, 2), np.uint8))
            out[edges > 0] = (out[edges > 0] * 0.52).astype(np.uint8)
            return out

        if style == "Neon Lines":
            dark = (frame.astype(np.float32) * 0.075).astype(np.uint8)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (3, 3), 0)
            edges = cv2.Canny(gray, 55, 135)
            edges = cv2.dilate(edges, np.ones((2, 2), np.uint8))
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            hsv[..., 1] = 255
            hsv[..., 2] = 255
            neon_color = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
            neon = cv2.bitwise_and(neon_color, neon_color, mask=edges)
            bloom = cv2.GaussianBlur(neon, (0, 0), 5)
            out = cv2.add(dark, neon)
            out = cv2.addWeighted(out, 1.0, bloom, 0.85, 0)
            return out

        raise ValueError(f"unknown style: {style}")


def _ffmpeg_bin() -> str:
    """Resolve ffmpeg for cron (PATH is not inherited by a Windows scheduled job).

    Measured 2026-12-30: the 06:00 job died with FileNotFoundError on bare
    "ffmpeg" because the cron environment has no ffmpeg on PATH. Honour
    FFMPEG_BIN, then the Hermes bin dir, then whatever PATH has.
    """
    import os
    import shutil
    cand = os.environ.get("FFMPEG_BIN", "")
    if cand and Path(cand).exists():
        return cand
    here = Path(__file__).resolve()
    for base in (here.parents[4] / "bin", here.parents[3] / "workspace" / "team" / "bin"):
        for name in ("ffmpeg.exe", "ffmpeg"):
            p = base / name
            if p.exists():
                return str(p)
    found = shutil.which("ffmpeg")
    if found:
        return found
    raise RuntimeError("ffmpeg not found: set FFMPEG_BIN or install ffmpeg on PATH")


def encode_frames(frames, out_path, width=W, height=H):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [_ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{width}x{height}",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264",
           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(out_path)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for rgb in frames:
            proc.stdin.write(rgb.tobytes())
        proc.stdin.close()
        err = proc.stderr.read()
        rc = proc.wait()
    except Exception:
        proc.kill()
        raise
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed rc={rc}: {err.decode(errors='replace')[-800:]}")


def render_style(lab, style, out_path):
    count = FPS * SECONDS

    def frames():
        for i in range(count):
            tick = (i // 2) if style in SLOW_MOTION else i
            t = tick / FPS
            base = lab.base(t)
            yield cv2.cvtColor(lab.apply(style, base, t, seed=1000 + i), cv2.COLOR_BGR2RGB)

    encode_frames(frames(), out_path)
    evidence = {
        "style": style,
        "prompt": f"{BASE_PROMPT} Style: {style}",
        "out": str(out_path),
        "frames": count,
        "fps": FPS,
        "seconds": SECONDS,
        "resolution": f"{W}x{H}",
        "bytes": out_path.stat().st_size,
        "render": "local code study, not Veo/Flow output",
    }
    out_path.with_suffix(".json").write_text(json.dumps(evidence, indent=2) + "\n")
    out_path.with_suffix(".prompt.txt").write_text(evidence["prompt"] + "\n")
    return evidence


def read_mid_frame(path):
    cap = cv2.VideoCapture(str(path))
    cap.set(cv2.CAP_PROP_POS_FRAMES, FPS * SECONDS // 2)
    ok, frame = cap.read()
    cap.release()
    if not ok:
        raise RuntimeError(f"cannot read rendered clip: {path}")
    return frame


def label_tile(frame, text, width=480, height=270):
    tile = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)
    image = Image.fromarray(cv2.cvtColor(tile, cv2.COLOR_BGR2RGB)).convert("RGBA")
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.rounded_rectangle((8, height - 43, width - 8, height - 8), radius=8, fill=(0, 0, 0, 185))
    font = ImageFont.truetype(FONT_BOLD, 21)
    box = draw.textbbox((0, 0), text, font=font)
    draw.text(((width - (box[2] - box[0])) / 2, height - 38), text, font=font, fill="white")
    return cv2.cvtColor(np.array(Image.alpha_composite(image, overlay).convert("RGB")), cv2.COLOR_RGB2BGR)


def contact_sheet(clips, out_path):
    cols, rows, tw, th = 3, 4, 480, 270
    canvas = np.full((rows * th, cols * tw, 3), 18, np.uint8)
    for i, (style, clip) in enumerate(zip(STYLES, clips)):
        tile = label_tile(read_mid_frame(clip), style, tw, th)
        r, c = divmod(i, cols)
        canvas[r * th:(r + 1) * th, c * tw:(c + 1) * tw] = tile
    # Use the last two cells for the claim boundary and the exact prompt syntax.
    panel = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(panel)
    x0, y0 = 2 * tw + 24, 3 * th + 22
    draw.text((x0, y0), "Google Flow style lab", font=ImageFont.truetype(FONT_BOLD, 28), fill="white")
    notes = [
        "Same fox, same 4 s motion.",
        "Only the Style: suffix changes.",
        "Local code studies — not Veo renders.",
        "Flow/Veo generation needs an account",
        "and credits; this box has no consumer API.",
    ]
    font = ImageFont.truetype(FONT_REG, 18)
    for j, line in enumerate(notes):
        draw.text((x0, y0 + 48 + j * 27), line, font=font, fill=(210, 215, 225))
    canvas = cv2.cvtColor(np.array(panel), cv2.COLOR_RGB2BGR)
    cv2.imwrite(str(out_path), canvas)
    return out_path


def render_atlas(clips, out_path):
    count = FPS * SECONDS
    caps = [cv2.VideoCapture(str(p)) for p in clips]

    def frames():
        for _ in range(count):
            tiles = []
            for style, cap in zip(STYLES, caps):
                ok, frame = cap.read()
                if not ok:
                    frame = np.zeros((H, W, 3), np.uint8)
                tiles.append(label_tile(frame, style))
            rows = [np.hstack(tiles[i:i + 2]) for i in range(0, 10, 2)]
            yield cv2.cvtColor(np.vstack(rows), cv2.COLOR_BGR2RGB)

    try:
        encode_frames(frames(), out_path, width=960, height=1350)
    finally:
        for cap in caps:
            cap.release()
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(DEFAULT_SOURCE))
    ap.add_argument("--style", choices=STYLES)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--daily", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--out-dir")
    args = ap.parse_args()
    lab = StyleLab(args.source)

    if args.all:
        if not args.out_dir:
            ap.error("--all requires --out-dir")
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        clips = []
        results = []
        for style in STYLES:
            clip = out_dir / f"{slug(style)}.mp4"
            print(f"rendering {style} -> {clip}", flush=True)
            results.append(render_style(lab, style, clip))
            clips.append(clip)
        sheet = contact_sheet(clips, out_dir / "contact-sheet.png")
        atlas = render_atlas(clips, out_dir / "style-atlas.mp4")
        prompts = {s: f"{BASE_PROMPT} Style: {s}" for s in STYLES}
        (out_dir / "prompts.json").write_text(json.dumps(prompts, indent=2) + "\n")
        summary = {"date": dt.date.today().isoformat(), "styles": results,
                   "contact_sheet": str(sheet), "atlas": str(atlas),
                   "atlas_bytes": atlas.stat().st_size}
        (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps({"out": str(atlas), "styles": len(results),
                          "contact_sheet": str(sheet), "atlas_bytes": atlas.stat().st_size}))
        return 0

    style = args.style
    if args.daily:
        style = STYLES[dt.date.today().toordinal() % len(STYLES)]
    if not style:
        ap.error("choose --style, --all, or --daily")
    if args.daily and args.out_dir:
        out_path = Path(args.out_dir) / f"{slug(style)}.mp4"
    elif args.out:
        out_path = Path(args.out)
    else:
        ap.error("single-style render requires --out or --daily --out-dir")
    result = render_style(lab, style, out_path)
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())