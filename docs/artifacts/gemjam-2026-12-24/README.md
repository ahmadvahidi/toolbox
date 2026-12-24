# GemJam (googlecreativelab/agent-skills) — run evidence, 2026-12-24

Source: https://github.com/googlecreativelab/agent-skills → `gemjam/` (Apache-2.0).
8 agent skills + 5 Next.js example apps. Local checkout: `/opt/data/workspace/gemjam/src`.

## What ran here

- `npm ci` in `gemjam/examples` (Node 26.12.1, npm 12.2.2) — ok (install-scripts postinstalls
  were skipped by npm's default policy; nothing needed them).
- `npm test` → **22 tests, 22 pass, 0 fail**, ~0.6 s (`tests.txt`).
- All 8 skills installed as symlinks under `/opt/data/skills/creative/<skill>/` and loaded with
  `skill_view` (`audio-harmonic-analysis`, `symbolic-midi-and-theory`, `web-audio-synth-transport`,
  `interactive-piano-keyboard`, `piano-roll-visualization`, `sheet-music-engraving`,
  `midi-capture-and-assessment`, `llm-symbolic-music-generation`).
- `validate-clip.mjs` (skill script): accepts the 204-note `after-hours` clip (exit 0) and rejects
  planted `bpm=999` + `pitch=200` (exit 1, both issues listed) — `validate-clip.txt`.
- `next dev` for `jazz-trio` on :3022 → HTTP 200, canvas 780x380, Jukebox lists the three
  presets (`jazz-trio-jukebox.png`).
- Offline audio render: `after-hours.wav` — 17.045 s, 44.1 kHz stereo s16, peak 0.3212,
  RMS −26.36 dBFS, 0 clipped samples (`render-report.json`).

## Gates hit (recorded, not hidden)

- **In-browser audio unverified:** headless Chrome reports `AudioContext.state = suspended`
  (no audio device / no user activation), so the Jukebox play button could not be measured.
- **`node-web-audio-api` not usable:** its native addon needs `libpipewire-0.3.so.0`; the container
  is non-root with no apt lists, so the package could not be installed. The offline render is a
  numpy mixer that copies the repo's own `pitched.ts` / `drums.ts` / `transport.ts` gain, rate and
  envelope rules and reads the repo's own preset dump (`out/tracks.json`, produced from
  `presets.ts` with `tsx`) and sample banks (`public/samples/*.mp3`).
- **LLM-backed examples untouched:** music-chat, harmony-coach and "Arrange with Gemini" need
  `GEMINI_API_KEY`; the box has none.

## Daily job

`tools/jobs/gemjam_render.py --out out/gemjam-{date}.wav` renders one of the three presets per day
(`after-hours`, `window-light`, `side-street`), wired into `toolbox_daily_use.py` JOBS as `GemJam`.
