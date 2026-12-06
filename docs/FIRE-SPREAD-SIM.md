# Fire spread on a tile grid — SCRAPSODY's mechanic, rebuilt and measured

Source: reel `DgbikL6J3sN` (@mindstream.games, 2026-12-02, 30 s), for **SCRAPSODY** — a
"every pixel is simulated" post-apocalyptic roguelite, Steam app **5562400**, launch **2027-01-29**,
€9.99. The game cannot be run here (unreleased), so the mechanic was rebuilt to the reel's five claims
and measured. Script: `tools/jobs/fire_spread.py`.

## The five claims and the rule that reproduces each

| reel claim | rule in the sim |
|---|---|
| fire spreads to the tree next to it | burning cell hands heat to its **8 neighbours**, biased downwind (`lead = 0.55 + 0.45·min(1, wind/2)`); a cell ignites when `heat > 1.5` and it has fuel |
| the wind carries embers ahead of the flames | ember particles leave burning cells, `vx = wind·2.6`, gravity 2.2, life 1.1 s, **35 %** ignition chance on a flammable landing |
| a wooden house burns until its beams give way | wood loses fuel at `0.60·dt` (0.95× for wood); every frame a flood fill from the ground marks supported wood, and anything unsupported **falls one cell per frame** |
| the smoke steals your air | smoke field emitted over the flame, drifts at `wind` cells **per second**, decays 0.994/frame; the player's air drains by the local smoke density |
| water puts it out | a water field that spreads one cell per frame and zeroes any burning cell it touches |

Two bugs that cost the most time and are worth remembering: `np.roll` **wraps at the world edge**, so
heat and water teleported across the map until every shift was edge-zeroed; and smoke advection applied
`wind` cells **per frame** (60 cells/s at 30 fps) instead of per second, which zeroed the air meter in
2 s and flattened the frame to grey (`alpha` above 1 in the blend).

## Measured on this box (2026-12-06, seed 7, 660 frames, 22 s)

| metric | value |
|---|---|
| grid | 135 × 240 cells, 1036 flammable cells |
| flame front | 24 → 92 in 22 s ≈ **3.1 cells/s** |
| cells burned | **596 of 1036** (57 %) |
| ember-sparked ignitions | **393**, furthest ember travel **70 cells** ahead of the start |
| house | 517 wood cells → **77** (85 % consumed) |
| collapse ("beams give way") | **t = 16.7 s** |
| air reaches zero | **t = 10.4 s** |
| water extinguishes | **t = 16.67 s** |
| render | 660 frames @30 fps, 1080×1920, 22.0 s, 1.73 MB, ~25 s of CPU |

The plate is `docs/artifacts/scrapsody-fire-sim-2026-12-06.mp4`; the side-by-side against the reel's own
frame is `docs/artifacts/scrapsody-fire-sim-vs-reel-2026-12-06.jpg`.

## Run it

```bash
/opt/data/skills/.venv/bin/python /opt/data/workspace/toolbox-repo/tools/jobs/fire_spread.py \
  --out /opt/data/workspace/toolbox-repo/out/fire-spread-$(date -u +%F).mp4 --frames 660 [--debug]
```

`--keep-frames DIR` dumps the logical frames if you want to re-grade them. Wiring: `JOBS["SCRAPSODY"]`
in `tools/toolbox_daily_use.py`.

## Why this is not a game

It is a 1-cell-per-pixel cellular automaton: no sprites, no physics bodies, no player. It reproduces the
*causality* the reel sells (spread, embers, structural failure, smoke, water) and gives numbers you can
put on screen. The look is a flat gradient sky plus cell art — good enough to read the mechanic in a
vertical plate, not good enough to pass as an indie-game capture. Do not publish it as gameplay footage.
