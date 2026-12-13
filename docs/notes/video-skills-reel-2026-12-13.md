# Ten video skills from one reel — run and wired, 2026-12-13

Source: https://www.instagram.com/reel/DguV01GhUj-/ — Julian Goldie, "Top 10 Claude skills for
making videos", posted 2026-12-09. The 13.419 s 1080x1920 reel has no usable speech (Whisper
returned only `and the`), so the caption and a 1 fps frame sheet were the source. Full reading:
`/opt/data/workspace/downloads/DguV01GhUj-/NOTES.md`.

## The ten, with the number that decided each

1. **HyperFrames** (`heygen-com/hyperframes`, 99,242★) — `use`. CLI 0.10.40 passed `check`;
   a new 5.0 s 1080x1920 portrait rendered in 9.8 s. Daily job: `hyperframes_daily.py`.
2. **OpenMontage** (`OpenMontageInc/OpenMontage`, 87,212★) — `use`. Zero-key demo: 23.061 s,
   1920x1080, 690 frames, 4.4 MB. Daily job: `openmontage_demo.py`, five demos in rotation.
3. **video-use** (`browser-use/video-use`, 32,279★) — `consider`. 26 tests pass, real 6.421 s
   two-range EDL edit. Full Scribe/diarization is blocked by no ElevenLabs key; local render works.
4. **video-shotcraft** (`Vincentwei1021/video-shotcraft`, 26,705★) — `use`. Full 1085-frame
   36.224 s 1920x1080 template rendered, 20.5 MB. Corrected the toolbox entry from a fork to the
   real upstream. Daily job: `video_shotcraft.py`.
5. **ffmpeg-skill** (`kajisho5/ffmpeg-skill`, 16,232★) — `use`. Reels export verified: 13.419 s,
   1080x1920, 402 frames, 5.84 MB, -13.77 LUFS, -0.99 dBTP. Existing daily job retained.
6. **Stickman Video Director** (`kaomei/stickman-video-director`, 11,446★) — `use` for the local
   Code Engine. Two examples rendered: 10.0 s and 11.367 s, both 1920x1080. The card's 15,302
   star claim does not match the live API. Daily job alternates both. Silent demos; voice is separate.
7. **Remotion Skills** (`remotion-dev/skills`, 9,209★) — `use`. All 14 skill folders installed;
   real 90-frame 1280x720 render after fixing a wrapper Composition-context error. Daily job:
   `remotion_skills.py`. Repo declares no licence.
8. **Claude Animated Shorts** (`mromidev/claude-animated-shorts`, 6,869★) — `use` for music/QA.
   Original 67.5 s stereo score synthesized in 17.88 s; 385-frame QA found no black/white/frozen
   spans. Daily job alternates score and newest-clip QA. Full bridge visual not claimed.
9. **Seedance2 Skill** (`dexhunter/seedance2-skill`, 4,704★) — `use` for prompts only. Repo has
   no generator. A 15 s / 3-segment prompt passed duration/camera/audio/face checks; daily job
   rotates five topics. No paid generation was called.
10. **Anything2Explainer** (`Vincentwei1021/anything2explainer`, 4,064★) — `park`. 11 tests pass,
    real 90-frame preview works, but PolyForm Noncommercial requires authorization for our
    monetized production. Trigger: written commercial authorization.

Evidence: `docs/artifacts/video-skills-reel-2026-12-13/` (contact sheet, timeline composite,
ffmpeg verification JSON, prompt checks and QA report). The same folder lists every output path.

## What changed operationally

- Installed skills: OpenMontage wrapper, video-use, video-shotcraft, ffmpeg-skill, stickman,
  cartoon-3d-short, Seedance EN/ZH, Anything2Explainer and all 14 Remotion skills.
- New daily jobs: HyperFrames, OpenMontage, video-shotcraft, remotion-skills,
  stickman-video-director, claude-animated-shorts, seedance2-skill.
- The intake reshuffled today's rotation onto **LivLiv Player**, which had `use` but no job.
  `livliv_avatar.py` now renders a 3.0 s 720x1280 H.264/AAC clip with our own PNGTuber and the
  real audio envelope; `toolbox_daily_use.py run` completed with `out/livliv-2026-12-13.mp4`
  (155,279 B, 53.3% mouth-open frames).

Reproduce the daily choice and artifact:

```bash
cd /opt/data/workspace/toolbox-repo
/opt/data/skills/.venv/bin/python tools/toolbox_daily_use.py plan
/opt/data/skills/.venv/bin/python tools/toolbox_daily_use.py run
```

Limits: no paid model/API call, no publication, no claim of full cloud transcription or full
bridge-short rendering, and no commercial use of Anything2Explainer.
