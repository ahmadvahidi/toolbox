# TOOL ROUTER — job → the tool that has earned it

Every daily job we actually run, the tool that does it **now**, and the exact command. Read this
before picking a library; read `index.md` when the question is "is this thing good?" — this file only
answers "what do I reach for, and in what order".

Rules:
- The first column is the tool that already **ships** output on this box. Anything marked `consider`
  in the index is *not* in the chain until its trigger fires — the trigger is in
  `docs/INSTALL-LEDGER.md`.
- One tool per job, one fallback. A combination is listed only when the two pieces are actually wired
  to each other (a real recipe, not a wish).
- If a run shows the first choice failing twice for the environment (no GPU, missing key), move the job
  to the fallback and write the reason into the index `why` the same day.

## The routing table

| Job | First choice (ships today) | Fallback / when | Command or path |
|---|---|---|---|
| Vertical short from a trend/topic (DOPEAK) | our trend-short lane | AI Video Factory once provider keys exist | `/opt/data/scripts/run_trend_short.sh` |
| CS/tech short, ALGORHYTHM + IG | `cs-videos` uploader | repo-short lane (cron Wed/Sat) | `workspace/cs-videos/yt_uploader.py` |
| Narrated slideshow long-form | `faceless-youtube` pipeline | — | `workspace/faceless-youtube/` |
| Motion-graphics film (HTML → MP4) | **motionmaxxing** | film-toolpromo format file | `workspace/motionmaxxing/` + `team/formats/tool-promo-40s.md` |
| Prompt-style study for AI video (10 named `Style:` suffixes) | **Google Flow** manually for real Veo output; **flow_style_lab** for local studies | `video_generate` only after credits exist (2026-12-15: 402) | `/opt/data/scripts/flow-style-daily.sh` · prompts: `/opt/data/workspace/toolbox-repo/docs/artifacts/google-flow-styles-2026-12-15/prompts.json` |
| 3D world / diorama plate (still or slow B-roll) | **Codevember 2026** scenes via our headless capturer (clean 1080x1920, ~4 s/still) | MuJoCo / physics-broll for physics-only shots; creator GIFs 260 px = reference only | `workspace/codevember-kit/codevember_capture.py` + `codevember_material.py` (format: `workspace/codevember-kit/FORMAT.md`) |
| Character body animation from footage | **RGB MoCap** `watch` — needs Windows + CUDA GPU, not runnable here | hand-keyed Manim / LivLiv (no body motion today) | repo: `toyxyz/toyxyz_RGBMocap` · trigger: a CUDA machine, then one clip → FBX → Blender |
| Exploded / cutaway view of a machine (mechanism short) | **cutaway** `consider` — 896 KB offline three.js HTML builds in 0.11 s, but capture is ~13 s/frame at 540x960 on SwiftShader | our scene_forge moving-object shorts for daily output; cutaway only for a special film or when a GPU host exists | `cd /opt/data/workspace/tools/cutaway && node sims/build.mjs piranha-film` · stills: `node sims/capture.mjs piranha-film --stills 0,5,10 --cols 3` (set `CHROMIUM=/opt/data/home/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome`) |
| Physics / 3D B-roll clip | **MuJoCo** (212k steps/s, CPU) | Blender headless (`bpy` wheel) for real geometry | `workspace/physics-broll/render.py` |
| 3D scene an agent builds inside a RUNNING Blender (typed calls, read back, one undo step) | **MifBlender** MCP — 1080x1920 Cycles/CPU still in ~18 s on this box, 15/15 calls per plate | hand-written `blender -b -P scene.py` when the scene is a one-off script and no agent loop is wanted | `/opt/data/workspace/mifblender-venv/bin/python tools/jobs/mifblender_plate.py --out out/mifblender-$(date -u +%F).png` · bridge: `blender -b --python-expr "import MifBlender; MifBlender.serve_forever()"` |
| Game-mechanic plate from a forwarded reel (spread / collapse / smoke causality) | **fire_spread.py** — 135x240 cellular automaton, 22 s, real numbers printed with the video | MuJoCo (`workspace/physics-broll`) when the claim is real rigid-body physics, pixelfx for the look only | `/opt/data/workspace/toolbox-repo/tools/jobs/fire_spread.py --out out/<name>-$(date -u +%F).mp4 --frames 660` |
| Pixel-art effect plate / sprite sheet | **pixelfx** (code-drawn, `--sheet` 1280x1152, MIT) | **Leira PixelFX** web build for the hand-made + CC0 half and a Unity-ready ZIP (MIT/CC0 effects only) | `cd /opt/data/workspace/pixelfx && node tools/render.mjs fire/campfire --sheet` · `/opt/data/workspace/leira-pixelfx/leira-web-1.7.31.html` in `browser_exec`, export → `/opt/data/workspace/toolbox-repo/tools/jobs/leira_pixelfx.py --out …` |
| ASCII bumper / intro sting | **ascii.rest** + headless Chrome | none needed | `workspace/ascii-rest-demo/ascii_bumper.mjs` |
| Topic → full episode with approvals, cost ledger, Short | **AI Video Factory** `consider` — render+package verified, generation needs `FAL_KEY`/`GEMINI_API_KEY` + `ELEVENLABS_API_KEY` + agent | our own pipeline above, which needs no keys | `workspace/ai-video-factory` → `pnpm tx render-demo` |
| Keyframes / stylised stills | **huashu-art-motion** `consider` (~40 s/frame) | ClaudeAnimationBase `use` (19 s/frame) for motion, not stills | — |
| Thumbnail | our render + `video-thumbnail-design` skill | ASCII/typographic variant | `workspace/team/formats/` |
| Persian voice-over | `edge-tts` (fa-IR-FaridNeural) | ElevenLabs when a key exists | `/opt/data/home/.local/bin/edge-tts` |
| Subtitle quality gate | **srt-subtitle-quality-checker** (stdlib) | manual cue count | `skills` copy; ran 120 cues / 0 HIGH on ep01 |
| Prompt or asset sourcing | **prompts.chat** MCP (17 tools, no key) | `prompts-cli/pmcp.py search` | `workspace/prompts-cli/pmcp.py` |
| Clone a web app clean-room | **Replica skill** (11 skills, stdlib tools) | `clone-website` skill for a single page | `workspace/booking-clone` is the reference build |
| Read a page the plain fetch cannot | `browser_exec` + page JSON | `blocked-page-recovery` (r.jina.ai reader) | skill `web/blocked-page-recovery` |
| Download a post/reel | `yt-dlp` → browser for carousels | Instagram page-JSON fast path | `workspace/downloads/<id>/` |
| Local LLM for batch text | **llama.cpp** (2B at usable speed) | **colibri** / **Edge0** for big MoE, 6-11 tok/s | see entry `why` for measured tok/s |
| PDF / DOCX deliverable | `pdf`, `docx`, `persian-rtl-documents` skills | `branded-pdf-presentation` | `img2pdf` for slide-per-page |
| UI/UX system, art direction and pre-ship design QA | **ui-ux-pro-max** + **design-taste-frontend**; **impeccable** (63 rules + Hermes hook) | `claude-design` for a one-off bespoke HTML artifact | `/opt/data/scripts/design-skills-daily.sh` · skills: `/opt/data/skills/creative/ui-ux-pro-max`, `/opt/data/skills/creative/design-taste-frontend`, `/opt/data/skills/impeccable` |
| Code work by another agent | `claude-code` / `codex` / `opencode` skills | ECC `consider` — only the missing phase checklists | — |
| Prove a gate can fail (mutation score on a small pure function) | **100x checker** `consider` — copy `<clone>/skills/100x/assets/property-checker.mjs`, model the block, `100x verify mutate` | hand-typed failing run; nothing else measures this | `/opt/data/workspace/100x-skill/bin/100x.mjs` (skill `mutation-score-gate`; example in `docs/examples/100x-quota-gate/`: 16 states exhaustive, 44/50 caught) |
| Network / VPN (Iran) | **usque** (WARP/MASQUE) | rVPN `consider` (needs a VPS) | skill `censorship-circumvention` |
| Remember / recall | `gabimaru-memory` SQLite+FTS5 | `toolbox` repo for tool verdicts | `workspace/gabimaru-memory/brief.py` |
| Narrated slideshow from stills (ffmpeg) | `slideshow-video` skill | `faceless-youtube` pipeline | skill `creative/slideshow-video`; ran 2026-12-29: 36.0 s 1080p, verifier 6/6 (workspace/skill2env-sample/run/out/reel.mp4) |
| One still photo + one spoken line → animated clip | `animated-photo-clip` skill (PIL envelope loop, mouth warp) | `kinetic-typography-reel` for meme-clip remakes | skill `creative/animated-photo-clip` |
| 9:16 kinetic type / HTML-timeline reel | `kinetic-typography-reel` | `hyperframes` (render contract) | skill `creative/kinetic-typography-reel` |
| HTML → MP4 | `hyperframes` + `hyperframes-cli` + `hyperframes-registry` (~450 blocks) | `motion-graphics-films` | skills at `skills/hyperframes*` |
| Code-rendered 2D short (PIL/numpy) | `procedural-video-shorts` + `procedural-2d-animation` | `manim-video` | skills |
| Pre-publish QA of a rendered clip | `ai-video-qa` checklist + `audio-editing` numbers | review_gate frames + volumedetect (what the Skill2Env verifier does) | `skills/hub-video/ai-video-qa` |
| Voice clone / cloned-TTS diagnosis on CPU | `local-voice-cloning` (OpenVoice v2) | edge-tts stock voice | numbers in `persian-video-shorts` "Keyless Persian voice cloning" |
| LAN/host service not reachable from the box | `local-service-connectivity` (status code → gateway route → prove one write) | cloudflared/ngrok fallback | skill `devops/local-service-connectivity` |
| Reference reel/short link → learn the format | `reference-video-teardown` skill (yt-dlp -J, faster-whisper, contact sheet, vision) | `reel-fact-check` for claims | skill `media/reference-video-teardown` |
| Meme clip remake / dub (Persian) | `meme-clip-recreation` + `kinetic-typography-reel` §9 | `animated-photo-clip` for a single still | skill `creative/meme-clip-recreation` |
| Voice clone / voice conversion (Seed-VC ONNX, ElevenLabs IVC) | `voice-cloning` (decision order: key first, else Seed-VC v2 ONNX) | `local-voice-cloning` (OpenVoice v2 numbers) | skill `media/voice-cloning`; scripts fixed for Windows (tempfile) |
| 30 s Persian reel from script | `workspace/persian-reel-pipeline` (tts→subs2→audio→shots→final→verify2) | `persian-video-shorts` skill + `procedural-video-shorts` | `workspace/persian-reel-pipeline/` |
| Pick a 3D/CAD/splat repo for an agent | `3d-repos-for-agents` skill (20 repos, verdicts in toolbox index) | `three_d_kit.py` (trimesh+manifold3d) for actual meshes | skill `creative/3d-repos-for-agents` |
| Parametric mesh / STL + GLB from code (bracket, gear, enclosure) | **trimesh 5.2.6 + manifold3d** in skills/.venv (needs scipy) | cadgen 0.7.14 lane for STEP/DXF, `skills/cad` | `skills/.venv python tools/jobs/three_d_kit.py --out out/3d-kit` (ran 2026-12-29: watertight, 19,681 mm3, genus 5) |

## Combinations that are actually wired

These are chains, not lists — each one has produced a file on this box:

1. **Short, end to end (no keys):** topic → script (LLM) → `edge-tts` Persian/German voice →
   stills or B-roll (`physics-broll/render.py`, `motionmaxxing`) → ffmpeg cut with real motion →
   `srt-subtitle-quality-checker` gate → `post_guard` → uploader. This is the default money path.
2. **Episode with gates:** AI Video Factory for script/shot-plan/art *structure* + its audit and cost
   ledger — but only after the keys land; today its render half is what we borrow (packaging, audit,
   9:16 cut from the horizontal master).
3. **Fact-check a reel:** `yt-dlp` → Whisper (Groq) → frames → GitHub/HF/release APIs → `toolbox`
   entry. Four API calls turn "the caption says" into a verdict.
4. **Thumbnail:** art direction from a style pack / `code-animation-prompts` vocabulary → render at
   1280×720 → contrast pass (`replica-test` imgdiff) before upload.

## The daily loop (what "use it every day" means here)

- **05:10 UTC** — `toolbox daily refresh` re-reads stars/licence/last-push for all entries and pushes
  any numeric change. Numbers older than a day are a bug, not a memory.
- **05:45 UTC** — `design-skills-daily.sh` runs UI UX Pro Max, Taste Skill and Impeccable against a
  rotating design brief/HTML surface and stores three artifacts in the dated directory under
  `out/design-skills/`. The Impeccable Hermes hook also checks ordinary UI edits during the day.
- **06:00 UTC** — `flow-style-daily.sh` renders one local Google Flow `Style:` suffix study and
  keeps the exact prompt + MP4 + JSON under `out/flow-styles/`; it is not a Veo render.
- **During the day** — every content cron picks its tool from the table above; a tool that fails twice
  in the environment moves to its fallback and the reason lands in the index `why`.
- **06:15 (local)** — the *Daily video skill slot* rotates one of the 24 skills installed 2026-12-29
  (`workspace/skills-daily/rotation.json`), applies it to that day's real render/QA and appends one
  measured line to `workspace/skills-daily/LOG.md`. First entries: slideshow-video + audio-editing on
  the Skill2Env run (reward 1.0, 6/6 metrics, 2026-12-29).
- **When a `consider` tool's trigger fires** (a key arrives, a GPU exists, a client deliverable needs
  it) — it moves into the first column the same day it produces its first real output, and
  `docs/INSTALL-LEDGER.md` gets the verdict change.
- **Weekly** — `Weekly freshness audit` (Sun 04:00) flags reference files that pin a stale number;
  the router rows it invalidates get fixed in the same session.
