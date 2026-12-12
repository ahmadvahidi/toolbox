# Six GitHub repos from one reel (Dec 1–7, 2026) — read, run, verdict

Source: Instagram reel `DgtISlVhkMX` by **AI.lution | AI Tools & News** (@ai.lution), posted 2026-12-08,
46.3 s, 1080×1920, VP9/AAC, 1,922 likes / 35 comments. Downloaded to
`/opt/data/workspace/downloads/DgtISlVhkMX/` (original + `audio.mp3` + `t.json` transcript + `sheet.jpg`).
Read on **2026-12-12**: audio through Groq `whisper-large-v3`, frames at full resolution for every number
(a downscaled 300 px tile read Lyra's 326M as "219M"; the full-res frame says 326M).

The reel is a listicle, so it is six intakes, each with its own verdict. The table below is the API at
read time, not the frame: the cards are a snapshot from publishing day and every one of them has moved.

| repo | reel card (Dec 8) | API 2026-12-12 | licence | verdict |
|---|---|---|---|---|
| `wrong-nebula/sculta` | 13.6K★, "953 MB → 1.7 MB" | **19,028★**, 1,501 forks, 1 day old at 13.6K | GPL-3.0 | **use** — wired into the daily rotation |
| `DimitriFourny/vibeOS` | 893★ | 1,005★, 126 forks, created and pushed 2026-12-04 | MIT | park |
| `luka0x12/Lyra` | 1.9K★, 326M params | 1,968★, 246 forks, 3 pushes in 2 days | Apache-2.0 | park (no GPU) |
| `xikhar/pixelcore` | 1.9K★ | **2,671★**, 208 forks | MIT | consider |
| `seeARMS/keystone` | 1.4K★, "$799 AI Key, free" | 1,480★, 168 forks, pushed today | Apache-2.0 | park (needs hardware) |
| `sai2fast/zword` | 1K★ | **2,640★**, 323 forks, 3 days old | Apache-2.0 | consider |

Star-sorted search returns exactly one real repo per name; no impostor cluster this time (unlike the
usual "comment WORD" funnel — this reel names the repos in the caption instead).

## sculta — the one that changes our pipeline

**What ran.** `forma-linux-x86_64-musl.tar.gz` v0.4.6: release asset **1.50 MB**, unpacks to a
**3,162,984-byte** static binary (`forma 0.4.6`). The reel's "953 MB down to 1.7 MB" and the README's
"1.2 MB" are both off the shipped file — the honest sentence is *953 MB of Blender+bpy versus a 1.5 MB
download*.

**What it produced** (all on this box, 6 CPU cores, no GPU):

| scene | eval time | parts | tris | watertight | output |
|---|---|---|---|---|---|
| gear drive (24T + 16T, shafts, crank) | **12.1 ms** | 6 | 2,464 | all yes, 0 non-manifold | GLB 97 KB, STL 144 KB, 900 px quad |
| hex flange, 6 bolts, bore | **5.2 ms** | 2 | 920 | yes | GLB 30 KB |
| bracket + boss + rib | **3.8 ms** | 4 | 324 | yes | GLB 15 KB |

Artifacts: `docs/artifacts/sculta-2026-12-12/`. The scene source is `geardrive.forma` (14 lines of
`Sculta-Pipe`, readable as a parts list).

**The feature that earns `use` is `lint --critique`, not the renderer.** It caught the gears
volumetrically interpenetrating the baseplate (`PART_INTERSECTION` plus a contact graph) before a human
looked at the picture — the same shape as our own gate scripts. The studio quad preview is a by-product
of the eval, not a separate render pass.

**What it does not do, measured.** `gear(z, m, h, bore)` cuts straight-sided teeth, not involute ones: at
the standard centre distance (30 mm for 24T/16T at module 1.5) the tip circles overlap by ~2.8 mm and the
top view shows the teeth occupying the same space. A convincing meshing pair needs a drawn profile via
`extrude2d`; the primitive is a blockout. Also `bevel(all, segs=2)` on a box falls back to a 1-segment
chamfer with a printed warning — check the `warnings[]` array, it is not silent.

Licence GPL-3.0-or-later: rendering plates for our own videos is fine; shipping it inside a product is
not. `units("mm")` + `inspect --unit mm` round-trips a 140×70×37 mm assembly exactly.

**Wired:** `tools/jobs/sculta_plate.py` + `JOBS['sculta']` in `tools/toolbox_daily_use.py` — one watertight
mechanism plate per day (bracket / flange / gear by date ordinal), JSON evidence line with ms, tris and
watertight verdict.

## pixelcore — engine verified, art is the work

`scripts/selftest.mjs`: **14/14 pass** on software WebGL2 (ANGLE/SwiftShader, "correct but slow"), 59.9 fps
rAF, reproducible `time(t)` bytes, page-contract capture 320×180. Trap: the harness adds `--no-sandbox`
only when it runs as root; as the `hermes` user Chrome dies with SIGABRT until a wrapper passes
`--no-sandbox --disable-dev-shm-usage`.

`refkit.mjs plan` on **one ISO frame** of the sculta render → 480×270 plan, 18 shapes, 3 ramps, 20 colours,
key light 94°/15°. The same command on the **2×2 quad render** produced an architecture scene with a sky
plane and boards — it reads one view, and a contact sheet is not an input. Blockout rendered in 6–7 s and
reads as a two-gear assembly.

The reel's "your agent turns a sketch into lit, animated pixel art" is a method, not a button: plan →
blockout → look rounds → record is a 90-minute round trip per the skill's own budget. `consider`, trigger =
the first short that wants a pixel-art plate.

**What recording actually cost and produced.** 2 s at 480×270 internal, ×4 nearest to 1920×1080 h264:
**152.5 s** wall clock (≈2.5 s/frame on SwiftShader). The planned 8 s / 60 fps loop did not fit a budget:
`record.mjs` reported **3068 ms/frame** ("at least 737 s for 240 frames, later frames 1.5–2.5× slower") and the
600 s timeout killed it — so a full loop is a batched overnight job on this box, not an interactive one.
The 2 s clip's 60 frames gave **5 distinct hashes** — the
engine's light breath, no gear turn: turn rows added to `plan.json` (`op: turn` on the two gear masses) did
not move them, because making a mover move is part of the round loop, not a plan edit. `round.mjs` then
printed the blockout's numbers: flat **84 %**, motion cover **13 %** (target 45 %+), motion by area **3.04 %**,
light **0.86 stops** with **55 %** ambient share, **6 of 8** named regions off, 49 of 256 palette colours used.
Artifacts `docs/artifacts/pixelcore-2026-12-12/` (`blockout-480x270.png`, `gear_2s.mp4` + sheet).

## zword — 24 ms on our own binary

Prebuilt `zword-v0.2.1-x86_64-unknown-linux-gnu.tar.gz` (32.18 MB, 527 downloads on that asset). Imported
our Sculta binary — 3.16 MB, stripped Rust/musl, the hard normal case — and decompiled the entry point:
`decompile-at <id> 0x23d2a` in **24 ms**, 137 instructions / 46 blocks / 94 lines of C, status `partial`
with 4 named unknowns, and every answer tagged read-from-bytes vs inferred. That reproduces the speed
claim in the README (rizin/radare2: tens of seconds to minutes on the same class). `consider` until the
next binary-analysis job calls `zword-mcp`.

## The three that cannot run here, and why

- **Lyra** — 326M params / 6.4B tokens on one RTX 3060 Ti. No GPU on this box (`nvidia-smi` absent, 7 GB
  RAM). The code is 252 KB of Python with no gated weights; value is the pretraining recipe.
- **vibeOS** — aarch64 Rust OS, 739 KiB kernel, MIT, created and pushed 2026-12-04 (the four-day burst is
  visible in the dates). No `/dev/kvm` here, so any boot is emulation; the claim that matters (agents wrote
  an OS in four days) is a process claim the tree cannot settle.
- **keystone** — a real free stand-in for the $799 UniFi AI Key, and completely useless without a UniFi
  Protect console and cameras. Actively pushed; trigger is a client's Protect install.

## What this reel is worth copying (production)

Not the repo list — the **shape**: 46 s, one repo per 6–7 s, a fixed three-line card (name · stars · the
one number that sells it), a single spoken sentence per repo, and the repo names in the caption so the
comment funnel never has to exist. Our own version needs the measured number on the card (ms, tris,
watertight) rather than the stars, because that is the half nobody else can copy.
