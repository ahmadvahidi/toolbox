# Ten video skills from reel DguV01GhUj- — evidence, 2026-12-13

Source: https://www.instagram.com/reel/DguV01GhUj-/ (Julian Goldie, posted 2026-12-09).
Full reading: `/opt/data/workspace/downloads/DguV01GhUj-/NOTES.md`.
Machine: this CPU-only Linux box, no NVIDIA GPU, 7.7 GB RAM class.

## Artifacts here

- `contact_sheet.jpg` — one decoded frame from each of nine real video outputs. Vision QA found all
  nine non-black, meaningful and free of visible stretching/garbling.
- `video-use-timeline.png` — the real 1920x540 filmstrip/waveform composite from video-use.
- `ffmpeg-skill-export.json` — the full result of the 13.419 s Reels export, including
  `verified=true`, codec/size/fps checks and -13.77 LUFS / -0.99 dBTP loudness.
- `prompt_check.json` — the Seedance prompt's 15 s / 3-segment / camera / audio / face checks.
- `cartoon-shorts-qa-report.md` — measured frame QA from the claude-animated-shorts script.

## Produced media left on the box

| Tool | Real output | Measured result |
|---|---|---|
| HyperFrames | `downloads/DguV01GhUj-/artifacts/hyperframes/hyperframes_test.mp4` | 5.0 s, 1080x1920, H.264, 150 frames, 9.8 s render |
| OpenMontage | `downloads/DguV01GhUj-/artifacts/openmontage/world-in-numbers.mp4` | 23.061 s, 1920x1080, 690 frames, 4.4 MB |
| video-use | `downloads/DguV01GhUj-/artifacts/video-use/video_use_edit.mp4` | 6.421 s, 720x1280, H.264/AAC, 2.0 MB; 26 tests pass |
| video-shotcraft | `downloads/DguV01GhUj-/artifacts/video-shotcraft/aifl_promo.mp4` | 36.224 s, 1920x1080, 1085 frames, 20.5 MB |
| ffmpeg-skill | `downloads/DguV01GhUj-/artifacts/ffmpeg-skill/reel_export.mp4` | 13.419 s, 1080x1920, 402 frames, 5.84 MB, verified |
| stickman-video-director | `downloads/DguV01GhUj-/artifacts/stickman-video-director/stickman_demo.mp4` | 10.0 s, 1920x1080, 300 frames; second example 11.367 s |
| remotion-skills | `downloads/DguV01GhUj-/artifacts/remotion-skills/out/skill_test.mp4` | 3.0 s, 1280x720, 90 frames, 55,905 B |
| claude-animated-shorts | `downloads/DguV01GhUj-/artifacts/claude-animated-shorts/march.mp3` | 67.5 s stereo 48 kHz score, 17.88 s synthesis |
| seedance2-skill | `downloads/DguV01GhUj-/artifacts/seedance2-skill/dns_prompt.txt` | 15 s, three segments, all prompt constraints pass |
| anything2explainer | `downloads/DguV01GhUj-/artifacts/anything2explainer/g1_preview.mp4` | 3.051 s, 1280x720, 90 frames; private test only |
| LivLiv Player | `out/livliv-2026-12-13.mp4` | 3.0 s, 720x1280, H.264/AAC, 155,279 B, own avatar, 53.3% mouth-open frames |

The first ten paths are relative to `/opt/data/workspace`; the LivLiv output is in this repo's
gitignored `out/` directory. Full original reel, transcript attempt, frames and per-tool working
files are under `/opt/data/workspace/downloads/DguV01GhUj-/`.
