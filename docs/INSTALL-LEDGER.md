# Installed vs. recommended — 2026-11-22

Ahmad's rule: **take what we actually need and install/use it; whatever cannot be installed here goes on a
recommendation list, and it gets used once it can be.** This file is that ledger. `index.md` marks every
entry that is *not* installed with `[not installed]`; the verdict vocabulary is unchanged.

## Verdict → action

| Verdict | Meaning for this host | Action |
|---|---|---|
| `use` | installed and measured on a real box | nothing to do — this is the toolbox we run |
| `consider` | would pay, but needs a decision or a build step | install when a real use case shows up (see triggers) |
| `watch` | right tool, wrong hardware **here** | recommend only; use it on a GPU box when one exists |
| `park` / `skip` / `dead` | useless on a server / we do it better in code / gone | ignore |

## Ran and used today (2026-11-22)

- **Vork 0.6.1** — installed the Linux build at `/opt/data/workspace/vork-test`, `vork init` + `vork render --gpu cpu`
  produced a real still (61.5 s at 800x600 previs). Skill `media/vork-rendering`. Verdict moved to `watch`:
  one still is fine, but std/draft OOMs on 8 GB and the lavapipe image carries an artifact, so nothing
  watchable comes out of this host. **Trigger to revisit: a machine with an NVIDIA/AMD RTX-class GPU** (or the
  a CPU box with more RAM) — then it becomes the thumbnail/product-shot renderer.
- **AI-Youtube-Shorts-Generator** — already ran end to end on our own case-file ep01 (transcription 120
  segments in ~2 min, 2 shorts rendered, four breakages pinned). Moved to `use`: the reusable half is the
  highlight ranking, not its centre-crop.

## Ran and used today (2026-11-23)

- **AI Video Factory 0.6.8** (ersinkoc/AI-Video-Factory) — installed at `/opt/data/workspace/ai-video-factory`
  and ran the documented no-key path end to end: `render-demo` (3-shot synthetic episode) →
  `episode approve … preview` → `--only render` / `--only package` / `--only short`. Out came 1080p30
  9.8 s H.264+AAC, a 304 B `.srt`, a 1280x720 thumbnail and a 1080x1920 Short in ~2.5 min, with the
  repo's own video audit reporting 0 findings and $0.0000 agent cost. Verdict `consider`, **not** `use`:
  the generation stages need `FAL_KEY`/`GEMINI_API_KEY` + `ELEVENLABS_API_KEY` + a Claude/ACP agent and
  this box holds only `OPENROUTER_API_KEY`. **Trigger: one paid provider set + one episode we want to
  publish** — then run it against our faceless-youtube pipeline on the same topic and keep the cheaper
  per finished minute.

## Recommendation list — install when the trigger fires

| Tool | Verdict | Trigger / what installing it buys |
|---|---|---|
| Vork | `watch` | GPU box → code-deterministic 3D stills, thumbnails, product shots |
| ECC | `consider` | 314 skills; useful parts already imported (12 Hermes skills) — install only the missing phase checklists |
| awesome-llm-apps | `consider` | cloned already (163 MB); pick **one** app to productise with billing, not the collection |
| MoneyPrinterTurbo | `consider` | topic→9:16 video; needs provider keys, use for a client deliverable first |
| Cal.com (cal.diy) | `consider` | when IT work needs a booking link (domain + TLS + mail first) |
| huashu-art-motion | `consider` | hand-drawn/painterly keyframes; ~40 s/frame → keyframes only |
| anidoodle | `consider` | sketch illustration for shorts; install when a storyboard asks for it |
| Claude Blender Skills | `consider` | Blender via MCP; pairs with `blender-headless-render` on CPU |
| rVPN | `consider` | private VPN for the family; needs a VPS |
| Masque Config Generator | `consider` | WARP/MASQUE configs; the safe half (`usque`) is already in use |

## Rules that keep this honest

- A tool is `use` only after it ran on real input here — a README is not a verdict.
- Marking something `[not installed]` is not a downgrade: it is the difference between "we can" and "we do".
- Every new reel/repo gets a line in `index.md` **and** a row here if it is not installed.

## Ran and used today (2026-12-04)

Reel DgiCkN2A4un (@thedudecommits, "10 free game-dev tools", 42.8 s) — ten repos checked against the
GitHub API the same day, full reading in `downloads/DgiCkN2A4un/NOTES.md`.

- **Blockbench 5.2.4** — ran the web build in headless Chromium, built a cube through the app's JS API and
  exported it with the app's own OBJ codec: `downloads/DgiCkN2A4un/try/blockbench_cube.obj`, 690 B,
  8 vertices, 6 quad faces. Verdict `use`, no install needed. First asset-generation tool we can drive
  from the agent without a desktop.
- **Furnace v0.6.8.3 (Linux x86_64)** — downloaded and extracted 37.6 MB, exec fails with
  `libGL.so.1: cannot open shared object file`; no X server, no xvfb, GUI-only SDL app. Verdict `watch`.
- **Pixelorama / Material Maker / Dust3D** — `consider`: Linux builds exist (32.4 / 98.9 / 36.7 MB), all
  GUI-only, so none was run. Triggers recorded per entry in `index.md`.
- **Rigby2D** — `watch`: 450 stars, seven weeks old, but ships an `Rigby2D-AI.mcpb` MCP bundle and
  Godot/Pixi/Phaser/Unity/Defold/Ren'Py runtimes. Revisit when a 2D character short needs rigging.
- **LDtk / Goxel / Bfxr / Laigter** — `park`: game levels, voxels Blender already does, no binary and no
  licence (Bfxr), no Linux asset (Laigter).
- Measured claim: "over 40,000 stars between them" → 42,794, so the one quantitative claim in the reel holds.

## Ran and used today (2026-12-04, second item)

Reel DgTtfWuB5-a (@patch_gg, "pixel effects are all code", 38.5 s, 10.5k likes) -> **pixelfx** (patch-gg/pixelfx).

- Cloned to `/opt/data/workspace/pixelfx`; 244 effects / 21 categories, MIT, 11,175 stars.
- Real outputs, all on this headless box with no GPU: `fire/campfire` rendered 90 frames in 0.85 s
  (`contact.png`, `anim.gif`, `anim.mp4`), `check.mjs` clean, `--sheet` produced a 1280x1152 sprite sheet plus
  Aseprite-style JSON, and a 12-effect 4x3 montage encoded to 1182x744 H.264 in 4.1 s.
- Adopted: the repo's own Claude skill became `creative/pixel-fx` in the skill library (adapted frontmatter +
  local-path block). Trigger for further work: the next pixel-diorama short needs particles, fire or a
  sprite-sheet overlay — then it is a five-line call, not a new pipeline.
- Verdict `use`. Notes: `downloads/DgTtfWuB5-a/NOTES.md`.

- Own test built the same day from that library: `docs/artifacts/pixelfx-test-vertical.mp4` — 1080x1920, 15.2 s,
  H.264, four scenes (campfire, magic-circle-cast, firework-burst, campfire recoloured to `PAL.ice`) plus an
  end card, all rendered with `--bg none` and composited in ffmpeg. Palette swap proved numerically:
  mean RGB of the lit pixels (86,68,57) red vs (48,66,85) blue. Frame check: `pixelfx-test-verify-2026-12-04.jpg`.

- **pixelfx, second reel** (DfSZuNNoIpN, @ekimakes, 52.7 s, 3,762 likes) — duplicate library, no re-install by design.
  Checked its screen numbers against the tree: 244 effects / 21 categories and 12 moves correct, "61 acted effects"
  is now 73, and the fireball-throw card's "freeze 130 ms" is actually 0.18 s (wind-up 0.42 s is right). Acted
  sheets rendered for the two moves to prove the JSON timing exists. Notes: `downloads/DfSZuNNoIpN/NOTES.md`.

- **Second, harder self-test (acts)**: `docs/artifacts/pixelfx-acts-timing-2026-12-04.mp4` — 1080x1920, 60 fps, 13.5 s.
  Four acted moves (`arrow-shot`, `sword-combo`, `holy-smite`, `fireball-throw`) rendered via `act.mjs --mp4` with the
  stock character and a target, then cut so each hit lands on its own timing: the hit-stop is a real 0.18 s hold
  inserted with `tpad=clone`, and it was measured, not assumed — frames 7-16 after the arrow hit are pixel-identical
  (mean abs diff 0.000-0.001 on a 0-255 luma scale) while neighbours move 0.7-3.9. Hit times were taken from the
  effect metadata (windup offset + JSON `hits[].t`, cross-checked against a right-side brightness scan), and low
  thumps sit on each contact. Frame sheet: `pixelfx-acts-verify-2026-12-04.png`.

## Ran and used today (2026-12-04, batch after the owner's standing order)

Owner's rule restated: every forwarded repo gets used in real videos, continuously, mixed together — not left as a
one-off test. This batch took the un-intaked forwards from the last few days (100x-engineer-skill, Mundo) and put
five repos into one clip.

- **100x-engineer-skill** — ran the suite: 1123 tests, 1075 pass, 45 skipped, 3 fail (all npm packaging), `validate ok`.
  `consider`, not installed: needs a global CLI and its own skill loader.
- **Mundo** — real renderer needs 8 GPUs; ran the geometry instead. `scripts/proxy_flythrough.py` rebuilt the example
  room from its 48 depth frames into 11.96 M points and rendered a 60-frame flythrough (`output/proxy-flythrough.mp4`).
  `watch`, with a working CPU path.
- **Assembled video** — `/opt/data/workspace/repo-montage/five-repos-vertical.mp4`, 28.2 s, 1080x1920, 60 fps:
  Mundo flythrough + ascii.rest capture + three pixelfx effects + a pixelfx acted move + counted 100x test results,
  each behind a repo card. Copied to `docs/artifacts/repo-montage-2026-12-04.mp4`.
- **Kit written down** — `skills/creative/pixel-fx/references/repo-to-video-kit.md`: which repos render here, the
  commands, and the render pitfalls that each cost a rerun (--bg none, size-mismatched concat, overlay keeping the
  long input, boxed footage, ':' in drawtext, aurora OOM on this 7 GB box).

- **pixelfx, third reel** (DfPWqLBR03K, @sarim_dev1r, 24 s, 3,573 likes) — same library, one new claim: "character effects need
  adapting to your own sprite". Verified and sharpened: passing a fully repainted actor object changes 0 of 24,144,480 rendered
  bytes (`tools/actor_swap.mjs`), because `drawActor()` draws the built-in sprite table and only exposes `actor.pixels` to effects
  that tint the body. A custom character therefore means editing the renderer, not passing an option.
- **Artifact from it**: `docs/artifacts/actor-swap-vertical.mp4` — 11.6 s, 1080x1920, 60 fps split-screen proving the 0-byte diff.

## Ran and used today (2026-12-06)

- **Leira PixelFX 1.7.31** (Leira-Studio/leira-pixelfx, reel DgkhYKSBHCm) — `use` for the export path,
  `watch` for the desktop build. AppImage 118,648,808 B, sha256 matches the project page; its Electron
  binary stops at `libgtk-3.so.0: cannot open shared object file` (no GTK on this host, not a broken build).
  The release's `leira-web-1.7.31.html` (4.62 MB) is the entire app, so it was driven in this box's Chromium:
  exported `campfire` → 91 PNGs (90 frames) + Aseprite-style JSON + `PixelFXImporter.cs`.
  Catalogue counted from the release's own `effects.json`: **552 effects = 244 MIT + 218 © Leira + 90 CC0**.
  The 244 MIT ones are the library we already run: frame-identical to our local pixelfx render on all 90 frames
  after un-premultiplying (max channel diff 1). Artifact `docs/artifacts/leira-pixelfx-plate-2026-12-06.mp4`
  (1080x1920, 6.0 s) via `tools/jobs/leira_pixelfx.py`, wired into `JOBS["leira-pixelfx"]`.
  **Trigger to revisit the desktop build:** a host with GTK3 (a desktop VM or Ahmad's Windows box) — there the
  scene editor and the 218 Leira effects are usable interactively; here only the web build is.
  **Do not publish the © Leira effects.** Only MIT/CC0 are granted, and the job script enforces that from `effects.json`.

## Ran and used today (2026-12-06) — SCRAPSODY

- **SCRAPSODY** (reel DgbikL6J3sN, @mindstream.games) — `watch`. Steam app 5562400, release
  2027-01-29, €9.99, no demo, Windows/macOS: nothing could be installed or played, and nothing here
  claims a play session. The reel's five claims were rebuilt instead in `tools/jobs/fire_spread.py`
  (135×240 cells): front **3.1 cells/s**, **596/1036** flammable cells burned, **393** ember-sparked
  ignitions with the furthest ember **70 cells** ahead, house **517 → 77** wood cells, **collapse 16.7 s**,
  **air zero 10.4 s**, **water extinguish 16.67 s**. Artifact
  `docs/artifacts/scrapsody-fire-sim-2026-12-06.mp4` (1080×1920, 22.0 s), wired as `JOBS["SCRAPSODY"]`.
  **Trigger to revisit the game:** 2027-01-29, on the Windows box.

## Checked (2026-12-08) — PoseMy.Art

- **PoseMy.Art** (`posemy.art/app`) — browser 3D poser for drawing reference, verdict **consider**.
  Ran it in this box's Chromium on software WebGL: the app renders, and the **free** export panel wrote
  Image + Depth + Canny + Normal + OpenPose at **1024x1024** with no account — those five maps are the
  artifact (`docs/artifacts/pose-my-art-2026-12-08/`) and the reason the entry exists. The posing
  workflow itself did not verify: every library pose answered `Couldn't Load Pose!` while still spending
  the `5 per session` counter, although the pose file returned HTTP 200. Premade Scenes did load posed
  figures and props. Skill `creative/pose-reference-maps`; format
  `workspace/team/formats/this-to-this-tool-demo-12s.md`.
  **Trigger to revisit:** first character reference that needs a pose we cannot source — run it once on
  a GPU browser, then either promote to `use` or drop the posing half and keep the export path.

## Ran and used (2026-12-12) — the six-repo reel DgtISlVhkMX

- **sculta** (wrong-nebula/sculta) — **installed and used**, verdict `use`. Binary at
  `/opt/data/workspace/sculta/forma` (1.50 MB release, 3,162,984 B unpacked; `forma 0.4.6`). Three scenes
  built and exported: gear drive 12.1 ms / 2,464 tris, flange 5.2 ms / 920 tris, bracket 3.8 ms / 324 tris,
  every part watertight with 0 non-manifold edges. `lint --critique` found the gear/baseplate
  interpenetration. Wired as `JOBS["sculta"]` → `tools/jobs/sculta_plate.py`, one plate per day.
  Artifacts `docs/artifacts/sculta-2026-12-12/`.
- **pixelcore** (xikhar/pixelcore) — **cloned and driven**, verdict `consider`. `selftest.mjs` 14/14 pass on
  software WebGL2; `refkit.mjs plan` on one ISO frame → 18 shapes / 20 colours; blockout render 6–7 s.
  Checkout `/opt/data/workspace/pixelcore`, local Chrome wrapper `/opt/data/workspace/pixelcore/chrome.sh`
  (the harness only adds `--no-sandbox` when it runs as root — as `hermes` Chrome SIGABRTs without it).
  **Trigger:** first short that wants a pixel-art plate — then one finished loop through `round.mjs` and
  promote to `use`.
- **zword** (sai2fast/zword) — **installed and run on our own binary**, verdict `consider`. Prebuilt
  linux-x86_64 v0.2.1 at `/opt/data/workspace/zword/`; decompiled the 3.16 MB stripped Sculta ELF entry in
  **24 ms** (137 instructions, 46 blocks, 94 lines, status `partial`). **Trigger:** next binary-analysis job
  — wire `zword-mcp` as the MCP server instead of hand-running objdump.
- **Lyra**, **vibeOS**, **keystone** — `[not installed]`, verdict `park`:
  - Lyra needs one RTX 3060 Ti-class GPU (8 GB); this host has no GPU (`nvidia-smi` absent, 7 GB RAM).
  - vibeOS needs an aarch64 VM; no `/dev/kvm` here, so a boot would be emulation-only.
  - keystone needs a UniFi Protect console plus cameras; neither exists here.

## Ran and used today (2026-12-13)

Reel `DguV01GhUj-` (Julian Goldie, "Top 10 Claude skills for making videos", 13.419 s) — all ten
repositories identified through the GitHub API and exercised, not just written down. Full reading:
`downloads/DguV01GhUj-/NOTES.md`; visual QA: `docs/artifacts/video-skills-reel-2026-12-13/contact_sheet.jpg`.

- **HyperFrames 0.10.40** — `use`, already installed; new checked 5 s 1080x1920 render and a daily
  topic/palette job (`hyperframes_daily.py`).
- **OpenMontage** — `use`, wrapper skill installed; two zero-key 1080p demos rendered, including a
  23.061 s 690-frame MP4. Daily rotation over five demos (`openmontage_demo.py`).
- **video-use** — `consider`, skill installed; 26 tests pass, real two-range 6.421 s EDL edit plus a
  1920x540 timeline composite. Full Scribe path is gated by a missing ElevenLabs key.
- **video-shotcraft** — `use`, corrected to the real upstream; full 1085-frame 36.224 s 1080p template
  rendered. Daily rotating 3 s window (`video_shotcraft.py`).
- **ffmpeg-skill** — `use`, installed; real 13.419 s export verified at 1080x1920, -13.77 LUFS,
  -0.99 dBTP. Existing daily delivery job retained.
- **Stickman Video Director** — `use`, both bundled Code Engine examples rendered (10.0 s and
  11.367 s, 1080p); daily job alternates them. Silent stage demos, not a tested voice pipeline.
- **Remotion Skills** — `use`, all 14 official skill folders installed; real 90-frame render after
  fixing a Composition-context bug. Daily topic/accent render (`remotion_skills.py`).
- **Claude Animated Shorts** — `use`, original 67.5 s stereo score synthesized in 17.88 s plus a
  385-frame QA report. Daily job alternates score and QA. Full bridge visual template not claimed.
- **Seedance2 Skill** — `use` for prompt authoring only, installed; daily constraint-checked 15 s
  prompts. No paid generation call was made.
- **Anything2Explainer** — `park`, installed for reference; 11 tests and a real 90-frame preview pass,
  but PolyForm Noncommercial gates our monetized production workflow. Trigger: written commercial
  authorization.

Also closed the rotation hole this intake exposed: today's pick was **LivLiv Player**, which had a
`use` verdict but no job. Added `livliv_avatar.py`, producing a 3.0 s 720x1280 H.264/AAC clip with
the owner's own PNGTuber, mouth driven by the real narration envelope (53.3% open frames).

- **Project Maya** (mw00/project-maya) — **installed and run**, verdict `consider`. Qwen4 CPU engine
  compiled in 20 s; 10 C++ tests and 269 executed Python tests pass. Installed the 23.3 GB
  Qwen4-35B-A3B UD-IQ1_S + engram + MTP files and got the correct answer `391` from the local API.
  The deciding number is 0.1 tokens/s (268 s for 12 completion tokens), so no daily job and no agent
  traffic. **Trigger:** a supported GPU with enough memory; then rerun the same prompt and wire the
  OpenAI-compatible endpoint. Local skill `project-maya-local` records the paths and limits.

- **awesome-free-ai-apis** (RitOnchain/awesome-free-ai-apis) — **used and wired**, verdict `use`.
  Repo checks pass (89 providers, 504 model rows, 116 generated files current). Live calls are the real
  evidence: Kilo answered with no key in 1.03 s / 1.27 s at cost 0, Groq had 6/6 listed models live, and
  OpenRouter had only 7/14 listed models live. The 89 split into 32 permanent, 29 renewable-credit and
  28 one-time-trial providers, so this is a directory to re-check at use time, not 89 permanent free APIs.
  `tools/jobs/free_ai_api_directory.py` now generates one generic German mechanism draft per day from a
  live Kilo model, with provenance and no private prompts.
- **auto-editor** — the same intake re-shuffled today's rotation onto a `use` entry with no job.
  Reinstalled 31.11.0 and added `tools/jobs/auto_editor_silence.py`: a real 49.62 s clip padded to
  53.62 s became 41.10 s in 38.565 s, 12.52 s removed (4 s injected plus 8.52 s of actual pauses).
  `toolbox_daily_use.py run` completed with `out/auto-editor-2026-12-15.mp4`.
