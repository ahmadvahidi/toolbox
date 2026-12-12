# Cross-section explainers — the anatomy-channel method, rebuilt in code

Two reels, one method. Read 2026-12-12.

- **DgxIehcgd_v** — @piyush… ("Piyush Singh"), 54.87 s, 1080×1918, 347 likes / 736 comments, posted 2026-12-10.
  Claims: an anatomy channel with **11.7 M views from 12 videos** (its page reads 9.33 M subscribers), made with
  Claude + Krita + PixiJS + Blender-MCP + UE5-MCP + ElevenLabs + FFmpeg.
- **Dg0U8RfnWE7** — @tudormorari.ai, 10 clips × 8 s, 1080×1350, 2,206 likes / 1,097 comments, posted 2026-12-11.
  Eight 2D style pairs (look + motion) for looping character walk cycles; the sixteen prompts are transcribed in
  `skills/media/seedance-prompts/references/style-loops-8.md`.

## What the first reel actually teaches

Not "use Claude". The transferable part is the **shot contract**: every shot is a range of the cycle plus a
name the viewer can read (`POWER`, `DAY 3`, `2 MIN`). Once shots are named and timed, a 12-video channel can be
produced by one person because each shot is a small, separately fixable unit in code — "because every shot is
code, you can fix any label or move with one sentence" is the reel's own summary, and it is the true part.

The tools are interchangeable: Krita can be replaced by generated layers, Blender-MCP by any 3D source, UE5 by
a camera push-in done in 2D. What cannot be replaced is the layer discipline.

## The pilot built here

`/opt/data/workspace/anatomy-lock` — **"HOW A 2-STROKE ENGINE WORKS"**, 16 s, 1080×1920, 30 fps, 1.7 MB.

- Layered PixiJS scene at 540×960: block, bore, gas, piston, rod, crank, two ports + transfer channel, flow
  arrows, phase chips, caption. 480 frames, every frame a pure function of `t`.
- **Capture 72 ms/frame → 480 frames in 35 s** (CDP `captureScreenshot` with a 1:1 clip). Realtime canvas
  recording measured ~2.5 s/frame in the earlier pixelcore intake, i.e. 35× slower for the same result.
- Encode: `ffmpeg -framerate 30 -i frames/%04d.png -vf scale=1080:1920:flags=lanczos … crf 18 … +faststart`.
- Artifacts: `docs/artifacts/cross-section-pilot-2026-12-12/` (mp4, 16-frame sheet, TDC still).

### The four faults the render caught (each cost one re-render, 35 s each)

1. **A 2-stroke fires once per revolution.** The first cut used `theta % 720` and sparked twice per two turns —
   a 4-stroke rhythm inside a 2-stroke diagram. Fixed to `% 360`; the phase sequence
   (`"".join(phases[::10])`) now repeats `000011222333` every 4 s instead of every 8 s.
2. **Port state must come from the piston, not the label.** `open = pistonTop > portTop` computed from the same
   slider-crank that moves the piston; the caption and chip follow the port state.
3. **Real slider-crank, not `cos(theta)`.** Constant rod length `L=260`, crank `r=65`, pin on a circle,
   `yPin = pinY − sqrt(L² − dx²)`. A cosine piston silently changes rod length and every mechanically literate
   viewer catches it.
4. **Draw order is the joint.** Rod above the piston skirt, wrist-pin dot above the rod. With the rod behind
   the piston, three reviewers independently called it a "floating rod" — a z-order bug, not geometry.

## What it costs and what is still missing

A 16 s pilot is ~2 h of scene code plus four 35 s renders. Voice is the missing half: the reel's ElevenLabs step
is the one piece not reproduced here, so the pilot is silent and is not publishable as-is. Next build gets a
6-line script, the same 8 shots at 2 s each, and a voice track cut to the phase changes.

## Fit with the channels

DOPEAK's "how it works" lane is exactly this shape, and a cross-section is the only way to show what a gear,
port or valve *does* rather than what it looks like. Style 2 (angular shapes), 6 (paper cutout) and 7
(painterly) from the second reel can carry a mechanism without a character, so the two reels compose: this
method supplies the motion and the camera, the style cards supply the look.
