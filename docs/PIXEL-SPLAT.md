# Pixel-art Gaussian splats — two repos from the @foto3d.ia reel, both run here

Source reel: `instagram.com/reel/Df0lfaNAn7z/` (2026-11-16, 52.8 s, 1080x1920, 4,555 likes /
38 comments). Read 2026-12-05: audio transcribed (whisper-large-v3, pt), contact sheet of 30
frames, both repos cloned and executed on this box (6 CPU, 7 GB RAM, no GPU).

The reel names two projects, and both are honest: free, MIT, and they do the thing the caption
says they do.

## 1. `siliconjungle/shapeshift-labs-ink-studio` — 1,562 stars, MIT, zero runtime deps

Sculpt signed-distance solids → bake to pixel-art Gaussian splats → animate/physics/particles.
**It renders PNG and animated PNG on the CPU from Node**, which is the whole reason it matters
here: no GPU, no browser, no CUDA.

```bash
git clone --depth 1 https://github.com/siliconjungle/shapeshift-labs-ink-studio
cd shapeshift-labs-ink-studio          # no npm install; README says "no declared runtime dependencies"
node cli/ink-studio.js scenes          # 7 dioramas: watcher, burn, idol, bench, stuff, cabinet, rehearsal
node cli/ink-studio.js render watcher --t 2.6 --colored --out shot.png
node cli/ink-studio.js turn   watcher --n 8
node cli/ink-studio.js clip   watcher --from 0 --to 6 --fps 12 --w 1080 --h 1920 --out vert.png
node cli/ink-studio.js stats  watcher
```

Measured 2026-12-05:

| command | result | wall time |
|---|---|---|
| `render watcher --t 2.6 --colored` | 900x620 PNG, 112,465 splats, 14-colour palette, 225x155 art pixels at 4 screen px each | 2.0 s draw / 5.2 s total |
| `render examples/sculpt.js --colored` | 900x620 PNG from our own JS scene | 0.3 s |
| `turn watcher --n 8` | 2400x840 sheet, 8 consistent angles | 3.4 s |
| `clip watcher --from 0 --to 6 --fps 12` | 72-frame animated PNG (600x420) | 1 m 29 s total = 1.24 s/frame |
| `clip ... --w 1080 --h 1920` | 36-frame portrait APNG -> mp4 | 49.7 s total = 1.38 s/frame |
| `stats watcher` | 112,465 splats, 1.7 ms/frame animation work, 1.1 MB/frame to the GPU | instant |

Authoring is one JS module returning `{ id, name, seed, build(seed) }`; the API is
`S.box / S.ball / S.ground / S.bake` with `res` = surface sampling spacing. That is the cheapest
route we have to an original 3D-looking scene without Blender.

## 2. `cobanov/pixelart-gaussiansplat` — 180 stars, MIT, three.js + Spark

The look layer from the reel, as a browser viewer: splats drawn as hard discs at 2x the art
resolution, palette chosen by vote per pixel, silhouette shaded darker, optional ordered dither,
pixel grid fixed to the screen. Also has a GLB converter that keeps rigged animations, and scenes
written as code (`src/authoring/scenes/hello.js`, ~60 lines).

```bash
git clone --depth 1 https://github.com/cobanov/pixelart-gaussiansplat
cd pixelart-gaussiansplat && npm install          # 38 packages, 1 s
npm run scene hello                                # Node/CPU: 61,638 surfels + 3,043 free splats in 3.3 s
npm run dev -- --host 127.0.0.1 --port 5199        # Vite viewer, needs WebGL 2
npm run convert path/to/model.glb mymodel         # model → splats, `/?m=mymodel`
```

Measured on this box through headless Chrome (software WebGL 2, no GPU): the viewer **renders
correctly** — Hello island 64,681 splats, Lighthouse 143,376, Minotaur 267,850 — but at **0–1 fps**.
Stills are fine; recording video in the browser here is not viable. Use ink-studio's CPU renderer
for motion, or the browser path on a machine with a GPU.

## What to take from it

- The pixel-art look is a *draw pass*, not a model. Any splat cloud (including a converted GLB or
  an AI-generated mesh) gets it for free — this is the cheap way to make our 3D segments look
  hand-made instead of AI-smooth.
- Integer pixel alignment is what sells it: 225x155 art pixels at exactly 4 screen px. A
  non-integer scale blurs the grid; keep `scale=…:flags=neighbor` if resizing.
- Palette by majority vote per pixel is the trick that stops two materials blending into mud.
  Same idea works on 2D renders with Pillow if we ever need a still.
- Nothing here needs a subscription. Both repos MIT; ink-studio's npm package is `private` but
  installable from GitHub.

## Evidence left on disk

`/opt/data/workspace/pixel-splat/evidence/` — `viewer_lighthouse.png`, `viewer_minotaur.png`
(real browser frames), `ink_watcher_colored.png`, `ink_sculpt_colored.png`, `ink_watcher_6s.mp4`,
and the vertical clips. Source reel + transcript:
`/opt/data/workspace/downloads/Df0lfaNAn7z/`.
