# Google Flow style suffixes — 2026-12-15

The ten names in Ahmad's reference are **prompt suffixes**, not ten separate models:

`Pop Comic`, `Claymation`, `8-Bit Retro`, `Needle Felt`, `Rubber Hose`,
`Brick Builder`, `Sketchbook`, `Sand Animation`, `Crayon Drawing`, `Neon Lines`.

Exact usage: append `Style: <name>` to the same scene prompt. All ten prompts are in
`prompts.json`.

## Real output

- `style-atlas.mp4` — 4.0 s, 96 frames at 24 fps, 960x1350, 3,591,548 B; ten labelled
  clips in a 2x5 grid, H.264/yuv420p, full decode passed.
- `contact-sheet.png` — mid-frame of all ten styles; vision QA found ten distinct,
  legible, correctly labelled treatments and no broken tile.
- `verification.json` — per-clip sizes and frame-difference motion measurements.
- The ten individual 960x540 MP4s are at `/opt/data/workspace/flow-style-lab/out/`.
- `base-fox.png` is the user-supplied reference illustration, cropped for the study.

**Claim boundary:** these are local code studies of the style grammar, not Veo/Flow
renders. The configured `video_generate` route returned HTTP 402 (no OpenRouter
credits), and Flow has no consumer API. The exact prompts are ready to paste into
Flow when an account with credits is available.

## Daily wiring

`tools/jobs/flow_style_lab.py` rotates one suffix per day and writes prompt + JSON +
4 s MP4. `tools/toolbox_daily_use.py` has the `Google Flow` job; cron
`flow-style-daily.sh` runs at 06:00 UTC. `--all --out-dir <dir>` rebuilds all ten,
the atlas and the contact sheet.
