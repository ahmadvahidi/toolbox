#!/usr/bin/env python3
"""fire_spread.py — the Scrapsody fire mechanic, rebuilt and measured on this CPU box.

The reel (DgbikL6J3sN, @mindstream.games) makes five claims about its world sim:
  fire spreads to the tree next to it · the wind carries embers AHEAD of the flames ·
  a wooden house burns until its beams give way · the smoke steals your air · water puts it out.

This is that system as a tile grid: heat advected downwind, ember particles that land and ignite,
a support check that drops unsupported beams, a smoke field with a player air meter, and a water
front. It writes a 1080x1920 plate and prints the numbers it measured.

    python3 fire_spread.py --out out/fire-spread.mp4 [--frames 180]
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 135, 240          # logical pixels; 8x nearest = 1080x1920
FPS = 30
FFMPEG = shutil.which("ffmpeg") or "/usr/local/bin/ffmpeg"

AIR, GRASS, TREE, WOOD, STONE = 0, 1, 2, 3, 4
GROUND_Y = 196
VW, VH = 45, 80       # camera window in logical cells (24x -> 1080x1920)


def build_world(rng: np.random.Generator):
    mat = np.zeros((H, W), np.uint8)
    # hillside: stone ground with a soft top
    ys = np.arange(H)
    mat[GROUND_Y:, :] = STONE
    hill = (np.sin(np.arange(W) / 23.0) * 5).astype(int)
    for x in range(W):
        mat[GROUND_Y + hill[x]:, x] = STONE
        mat[GROUND_Y + hill[x] - 1, x] = GRASS
        mat[GROUND_Y + hill[x] - 2, x] = GRASS      # dry brush: the fuel that carries fire between trees
    # trees: trunk + canopy, spaced so the fire has neighbours to jump to
    trees = [14, 24, 35, 47, 90, 96]
    for tx in trees:
        base = GROUND_Y + hill[tx] - 1
        for y in range(base - 7, base):
            mat[y, tx] = TREE
        for dy in range(-5, 1):
            for dx in range(-3, 4):
                y, x = base + dy - 5, tx + dx
                if 0 <= y < H and 0 <= x < W and mat[y, x] == AIR:
                    mat[y, x] = TREE
    # wooden house on the right: posts, floor beams, roof, a doorway gap
    hx0, hx1, hy0, hy1 = 58, 84, GROUND_Y - 30, GROUND_Y
    for x in range(hx0, hx1):
        mat[hy1 - 1, x] = WOOD               # floor beam
        mat[hy1 - 14, x] = WOOD              # mid beam
        mat[hy1 - 27, x] = WOOD              # top beam
    for y in range(hy0, hy1):
        mat[y, hx0] = WOOD                   # corner posts
        mat[y, hx1 - 1] = WOOD
    for x in range(hx0, hx1):                # planked walls (thin, so it can burn through)
        mat[hy1 - 7, x] = WOOD
        mat[hy1 - 20, x] = WOOD
    for x in range(hx0 + 2, hx1 - 1, 4):     # wall planks
        for y in range(hy0, hy1 - 1):
            if mat[y, x] == AIR:
                mat[y, x] = WOOD
    for y in range(hy0 - 6, hy0):            # roof
        for x in range(hx0 - 3, hx1 + 3):
            if 0 <= x < W:
                mat[y, x] = WOOD
    fuel = np.where(mat == TREE, 1.0, np.where(mat == WOOD, 1.2, np.where(mat == GRASS, 0.5, 0.0)))
    flammable = fuel > 0
    return mat, fuel.astype(np.float32), trees, flammable, (hx0, hx1)


def palette_frame(sky_t: float, mat, fuel, burning, heat, smoke, embers, water, player, puffs=()):
    img = np.zeros((H, W, 3), np.float32)
    # sky: dusk gradient with a dither, mountains, stars
    top = np.array([26, 16, 40], np.float32)
    hor = np.array([196, 108, 150], np.float32)
    grad = np.linspace(0, 1, GROUND_Y)[:, None]
    sky = top[None, None, :] * (1 - grad[:, :, None]) + hor[None, None, :] * grad[:, :, None]
    img[:GROUND_Y] = np.repeat(sky, W, axis=1)
    yy, xx = np.mgrid[0:GROUND_Y, 0:W]
    ridge = (120 + 18 * np.sin(xx / 17.0) + 9 * np.sin(xx / 6.3)).astype(int)
    mtn = (yy > ridge)
    img[:GROUND_Y][mtn] = (46, 30, 56)
    stars = (yy % 37 == 0) & (xx % 53 == 0) & (yy < 90)
    img[:GROUND_Y][stars] = (232, 226, 240)
    # ground + materials
    stone = mat == STONE
    img[stone] = (58, 54, 62)
    img[mat == GRASS] = (44, 74, 48)
    img[mat == TREE] = (46, 104, 64)
    fy, fx = np.mgrid[0:H, 0:W]
    trunky = (mat == TREE) & (fy > GROUND_Y - 12)
    img[trunky] = (86, 58, 40)
    img[mat == WOOD] = (132, 86, 48)
    # char
    charred = (mat != AIR) & (fuel <= 0.02)
    img[charred] = (30, 26, 28)
    # fire: white-hot core -> orange -> deep red by heat
    b = burning
    if b.any():
        ht = heat[b]
        cols = np.empty((ht.size, 3), np.float32)
        cold = ht < 1.2
        hot = ht >= 1.2
        cols[cold] = (226, 78, 24)          # deep orange: outer flame
        cols[hot] = (255, 168, 52)           # bright orange: main flame
        core = ht >= 2.2
        cols[core] = (255, 240, 190)         # near-white at the hottest cells
        img[b] = cols
        # flame tongues: a dimmer cell above every flame cell in open air
        up = np.zeros_like(b)
        up[:-1] = b[1:]
        tongue = up & (mat == AIR)
        if tongue.any():
            img[tongue] = (198, 96, 34)
        # glow: the light a fire throws on its surroundings is what makes it read at a distance
        glow = b.astype(np.float32)
        for _ in range(6):                  # cheap box blur -> halo
            glow = (glow + np.roll(glow, 1, 0) + np.roll(glow, -1, 0)
                    + np.roll(glow, 1, 1) + np.roll(glow, -1, 1)) / 5.0
        halo = np.clip(glow * 2.4, 0, 0.85)[..., None]
        warm = np.array([255, 140, 60], np.float32)
        img = img + halo * warm * 0.85
    # embers
    for (ex, ey, life, *_rest) in embers:
        x, y = int(ex), int(ey)
        if 0 <= x < W and 0 <= y < H:
            img[y, x] = (255, 226 - int(60 * (1 - life)), 120)
    # water
    img[water > 0.15] = (70, 150, 220)
    # smoke: drawn as puffs so it reads as a plume (the field below only drives the air meter)
    for (px_, py_, life, rad) in puffs:
        r = int(round(rad))
        if r < 1:
            continue
        y0s, y1s = max(0, int(py_) - r), min(H, int(py_) + r + 1)
        x0s, x1s = max(0, int(px_) - r), min(W, int(px_) + r + 1)
        if y0s >= y1s or x0s >= x1s:
            continue
        yy_, xx_ = np.mgrid[y0s:y1s, x0s:x1s]
        disc = ((yy_ - py_) ** 2 + (xx_ - px_) ** 2) <= r * r
        a = float(np.clip(0.30 * life, 0, 0.8))
        patch_img = img[y0s:y1s, x0s:x1s]
        patch_img[disc] = patch_img[disc] * (1 - a) + np.array([158, 154, 160], np.float32) * a
    s = np.clip(smoke, 0, 1.0)[..., None] * 0.18
    img = img * (1 - s) + np.array([150, 146, 154], np.float32) * s
    # player pip
    px, py = player
    img[py - 3:py + 1, px - 1:px + 2] = (240, 236, 240)
    return np.clip(img, 0, 255).astype(np.uint8)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--frames", type=int, default=180)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--keep-frames", default="")
    ap.add_argument("--debug", action="store_true")
    a = ap.parse_args()
    a_debug = a.debug

    rng = np.random.default_rng(a.seed)
    mat, fuel, trees, flammable, house = build_world(rng)
    hx0, hx1 = house
    burning = np.zeros((H, W), bool)
    heat = np.zeros((H, W), np.float32)
    smoke = np.zeros((H, W), np.float32)
    water = np.zeros((H, W), np.float32)
    embers: list[list[float]] = []
    puffs: list[list[float]] = []
    player = (52, GROUND_Y - 2)

    ignite_x = trees[1]                         # "light one tree"
    trunk = np.argwhere(mat[:, ignite_x] == TREE)
    if trunk.size == 0:
        raise SystemExit("ignition column has no tree")
    burning[int(trunk[-1][0]), ignite_x] = True

    wind0 = 2.0                                 # cells per second, blowing +x
    stats = {"ignite_t": 0.0, "front_x": [], "ember_ignitions": 0, "collapse_t": None,
             "air_zero_t": None, "extinguish_t": None, "burned_cells": 0}
    wood_initial = int((mat == WOOD).sum())
    frames_dir = tempfile.mkdtemp(prefix="firesim-")
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 62)
    except Exception:
        font = ImageFont.load_default()
    caption = "" 
    air = 1.0
    cam_x = float(ignite_x)
    smoke_carry = 0.0
    t = 0.0
    water_on = False
    burned_cols = np.zeros(W, bool)
    dt = 1.0 / FPS

    for f in range(a.frames):
        t = f * dt
        wind = wind0 * (1.0 + 0.35 * np.sin(t * 1.7))
        # ---- combustion: fuel burns down, heat is left behind
        b_idx = np.argwhere(burning)
        for y, x in b_idx:
            fuel[y, x] -= 0.60 * dt * (1.0 if mat[y, x] != WOOD else 0.95)
            heat[y, x] = min(3.0, heat[y, x] + 1.6 * dt)
            if fuel[y, x] <= 0:
                burning[y, x] = False
                heat[y, x] = max(heat[y, x], 0.35)
        # ---- heat field: what a burning cell hands to its neighbours, leaning downwind
        src = burning.astype(np.float32)
        right = np.roll(src, -1, axis=1)
        right[:, -1] = 0.0                     # np.roll wraps: kill the world-edge teleport
        left = np.roll(src, 1, axis=1)
        left[:, 0] = 0.0
        lead = 0.55 + 0.45 * min(1.0, abs(wind) / 2.0)     # stronger push when the wind blows
        # 8-neighbourhood: a hillside steps up and down, so 4-neighbour heat cannot climb it
        diag = (np.roll(right, 1, axis=0) + np.roll(right, -1, axis=0)) * 0.5
        diag[0, :] = 0.0
        diag[-1, :] = 0.0
        near = lead * right + (1.0 - lead) * left + 0.55 * diag
        rise = np.roll(heat, 1, axis=0)
        rise[-1, :] = 0.0
        heat = heat * 0.86 + 0.9 * src + 0.9 * near + 0.10 * rise
        # ---- ignition from heat, fuel only
        cand = (~burning) & (fuel > 0.05) & (heat > 1.5)
        if cand.any():
            burning |= cand
            stats["ember_ignitions"] += int(cand.sum())
        # ---- embers: spawn from burning cells, fly downwind, land and sometimes ignite
        if b_idx.size:
            for _ in range(max(1, int(b_idx.shape[0] * 0.06))):
                y, x = b_idx[rng.integers(0, b_idx.shape[0])]
                embers.append([float(x), float(y - 1), 1.0,
                               wind * 2.6 * rng.uniform(0.8, 1.2), -1.6 * rng.uniform(0.5, 1.0)])
        alive = []
        for e in embers:
            x, y, life, vx, vy = e
            x, y = x + vx * dt, y + vy * dt
            vy += 2.2 * dt                     # gravity
            life -= 0.9 * dt
            if 0 <= int(y) < H and 0 <= int(x) < W and life > 0:
                if mat[int(y), int(x)] in (TREE, WOOD, GRASS) and not burning[int(y), int(x)]:
                    if rng.random() < 0.35:
                        burning[int(y), int(x)] = True
                        fuel[int(y), int(x)] = max(fuel[int(y), int(x)], 0.8)
                        if x - ignite_x > 6:
                            stats["ember_sparked"] = stats.get("ember_sparked", 0) + 1
                        continue
                alive.append([x, y, life, vx, vy])
        embers = alive[:900]
        # ---- smoke: emitted above fire, drifts with the wind, decays
        if b_idx.size:
            for y, x in b_idx:
                if y > 1:
                    smoke[y - 1, x] = min(1.6, smoke[y - 1, x] + 1.5)
                    if y > 2:
                        smoke[y - 2, x] = min(1.6, smoke[y - 2, x] + 0.45)
        smoke *= 0.994
        # drift with the wind at N cells per SECOND, not per frame
        smoke_carry += wind * dt
        if smoke_carry >= 1.0:
            step = int(smoke_carry)
            smoke_carry -= step
            shifted_smoke = np.zeros_like(smoke)
            shifted_smoke[:, step:] = smoke[:, :-step]
            smoke = shifted_smoke
        smoke[:-1] = np.maximum(smoke[:-1] * 0.94, smoke[1:] * 0.55)
        # ---- structure: anything no longer connected to the ground falls
        wood = (mat == WOOD) & (fuel > 0.05)
        if wood.any():
            reach = np.zeros_like(wood)
            reach[GROUND_Y - 1, :] = (mat[GROUND_Y - 1, :] == WOOD)
            for _ in range(60):
                grow = np.zeros_like(reach)
                grow[1:] |= reach[:-1]
                grow[:-1] |= reach[1:]
                grow[:, 1:] |= reach[:, :-1]
                grow[:, :-1] |= reach[:, 1:]
                grow &= wood
                if (grow == reach).all():
                    break
                reach = grow | reach
            unsupported = wood & ~reach
            if unsupported.any():
                if stats["collapse_t"] is None and unsupported.sum() > 8:
                    stats["collapse_t"] = round(t, 2)
                # drop one cell; cells on the ground become rubble (charred stone)
                for y, x in np.argwhere(unsupported)[::-1]:
                    if y + 1 < H and not wood[y + 1, x]:
                        mat[y + 1, x] = WOOD
                        fuel[y + 1, x] = fuel[y, x]
                        burning[y + 1, x] = burning[y, x]
                        mat[y, x] = AIR
                        fuel[y, x] = 0
                    else:
                        mat[y, x] = STONE
        # ---- water front at the end: a jet from the left of the house
        if t > 15.4:
            water_on = True
        if water_on:
            wy = GROUND_Y - 18
            for k in range(6):
                water[wy + rng.integers(-1, 2), hx0 + 6 + k] = 1.0
        spread_w = np.roll(water, 1, axis=1) * 0.9
        spread_w[:, 0] = 0.0
        water = np.maximum(water * 0.85, spread_w)
        wet = water > 0.2
        if (wet & burning).any():
            burning[wet & burning] = False
            fuel[wet] = 0.0
            if stats["extinguish_t"] is None:
                stats["extinguish_t"] = round(t, 2)
        # ---- smoke puffs: born at the flame, rise, drift, fade
        if b_idx.size and len(puffs) < 420:
            for _ in range(max(1, int(b_idx.shape[0] * 0.25))):
                y, x = b_idx[rng.integers(0, b_idx.shape[0])]
                puffs.append([float(x), float(y - 1), 1.0, 1.2])
        live = []
        for pf in puffs:
            px_, py_, life, rad = pf
            py_ -= 1.1 * dt
            px_ += wind * 0.8 * dt
            life -= 0.30 * dt
            rad += 0.25 * dt
            if life > 0 and py_ > 4:
                live.append([px_, py_, life, rad])
        puffs = live

        # ---- what the frame says out loud (the reel's own format: one claim at a time)
        if water_on:
            caption = "water puts it out" if stats["extinguish_t"] else "water, if you are quick"
        elif air < 0.35:
            caption = "the smoke steals your air"
        elif stats["collapse_t"]:
            caption = "until the beams give way"
        elif (mat[GROUND_Y - 20:GROUND_Y, hx0:hx1] == WOOD).any() and burning[GROUND_Y - 25:GROUND_Y, hx0:hx1].any():
            caption = "a wooden house burns"
        elif stats.get("ember_sparked", 0) > 8 and t > 4:
            caption = "the wind carries embers ahead of the flames"
        else:
            caption = "fire spreads on its own"

        # ---- air: the player breathes the smoke that reaches him
        local = float(smoke[player[1] - 3:player[1], player[0] - 3:player[0] + 3].max())
        air = max(0.0, air - local * 0.55 * dt)
        if air <= 0 and stats["air_zero_t"] is None:
            stats["air_zero_t"] = round(t, 2)

        if burning.any():
            front = int(np.argwhere(burning)[:, 1].max())
            stats["front_x"].append(front)
            if f % 30 == 0:
                stats.setdefault("samples", []).append([round(t, 1), front, int(burning.sum())])

        if a_debug and f % 60 == 0:
            print("dbg f=%d smoke_max=%.2f cells>0.3=%d burning=%d" %
                  (f, float(smoke.max()), int((smoke > 0.3).sum()), int(burning.sum())), file=sys.stderr)
        img = palette_frame(t, mat, fuel, burning, heat, smoke, embers, water, player, puffs)
        # camera follows the flame front; 90x160 window at 12x = 1080x1920
        if burning.any():
            target = float(np.argwhere(burning)[:, 1].mean())
        else:
            target = cam_x
        cam_x += (target - cam_x) * 0.06
        x0 = int(np.clip(cam_x - VW / 2, 0, W - VW))
        y0 = int(np.clip(GROUND_Y - VH * 0.78, 0, H - VH))
        crop = img[y0:y0 + VH, x0:x0 + VW]
        big = Image.fromarray(crop).resize((VW * 24, VH * 24), Image.NEAREST)
        if caption:
            d = ImageDraw.Draw(big)
            lines, cur = [], ""
            for word in caption.split():
                trial = (cur + " " + word).strip()
                if d.textlength(trial, font=font) > 960 and cur:
                    lines.append(cur)
                    cur = word
                else:
                    cur = trial
            lines.append(cur)
            box_h = 96 * len(lines) + 48
            d.rectangle([0, 1920 - box_h, 1080, 1920], fill=(8, 6, 10))
            for i, line in enumerate(lines):
                w = d.textlength(line, font=font)
                d.text(((1080 - w) / 2, 1920 - box_h + 24 + i * 96), line, font=font,
                       fill=(238, 236, 242))
        big.save(os.path.join(frames_dir, "f%04d.png" % f))

    burned = int(((fuel <= 0.02) & flammable).sum())
    stats['flammable_cells'] = int(flammable.sum())
    front_series = stats.pop("front_x", [])
    stats.update({"front_start": front_series[0] if front_series else None,
                  "front_end": front_series[-1] if front_series else None,
                  "burned_cells": burned, "wood_cells_initial": wood_initial,
                  "wood_cells_left": int((mat == WOOD).sum()),
                  "front_speed_cells_per_s": round((front_series[-1] - ignite_x) /
                                                   max(1e-6, (len(front_series) - 1) / FPS), 2)
                  if len(front_series) > 1 else 0,
                  "max_ember_jump_cells": int(max([e[0] for e in embers], default=0) - ignite_x),
                  "air_left": round(air, 3)})

    if a.keep_frames:
        os.makedirs(a.keep_frames, exist_ok=True)
        for f in sorted(os.listdir(frames_dir)):
            shutil.copy(os.path.join(frames_dir, f), a.keep_frames)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-framerate", str(FPS),
                    "-i", os.path.join(frames_dir, "f%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19",
                    "-movflags", "+faststart", a.out], check=True)
    print(json.dumps({"ok": True, "tool": "fire-spread-sim", "out": a.out,
                      "frames": a.frames, "size_bytes": os.path.getsize(a.out),
                      **stats}, indent=1))
    shutil.rmtree(frames_dir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
