# PoseMy.Art — run log, 2026-12-08

Browser 3D poser for drawing reference. No install, no account for the free tier: `posemy.art/app`.
Forwarded as reel `DgFoBZ1oDq0` (@sketchingdrop, 2026-11-23, 12.2 s, 720x1280 h264, 5,082 likes,
103 comments, no view count exposed), caption "It's a FREE tool for artists, with a huge library of
assets and figures … modify existing poses, add multiple figures, props, animals and unlimited
options … screenshot or save the image directly from the webpage".

Verdict: **consider** — the export half is real and free and already produced a usable
ControlNet-style reference pack here; the posing half (its whole point) did not load a single library
pose in this environment, so the app is not in a chain until it is driven on a GPU browser once.

## What was actually run

Chromium via browser_exec, `Emulation.setDeviceMetricsOverride` 1512x900, software WebGL (this box has
no GPU). Logged out, no account, no payment.

| Step | Result |
|---|---|
| `posemy.art/app` load | renders; default model **Realistic Muscular Male**, grey grid floor, tip modal |
| Add Models list | **103 tiles, 49 labelled "Premium locked"** → 54 free models (mannequin frames, skeletons, stick/bot shapes, some cartoon/anime, "Realistic Muscular Male") |
| Poses panel | **32 pages**, free header reads `N/5 uses per session — Refresh the page for more uses` |
| Animations panel | `1-5 of 2446` → the "2400+ mocap animations" claim is exact |
| Apply a library pose (4 attempts) | **"Couldn't Load Pose!" every time**, and the counter still decremented (reached 4/5 with 0 poses applied). The pose file itself fetched fine: `xhr …/extracted_poses/5153_0.pose.pma` → **HTTP 200**. So the request is not blocked; the client-side parse/apply fails here. |
| Premade scene | geometry **did** load: two figures, then a seated figure on a rounded lounge chair (prop included) |
| Export panel, free | five buttons: **Image, Depth, Canny, Normal, OpenPose (with / without hands)** |
| Export size | W/H inputs default **512**; set to 1024 → all five maps came out **1024x1024 RGBA PNG** |
| Export quality spot-check | OpenPose = clean coloured skeleton; Depth = white figure on pure black; Normal = RGB map; Canny = edges only; Image = matte figure, one key light, black bg |

## Free vs paid (from posemy.art/pricing, same day)

- Free forever: basic models, basic shapes, inverse kinematics, adjustable camera, directional light,
  open-pose export. No account required.
- Pro ($15/mo, $150/yr, $99.99 lifetime promo): 6300+ poses, 5600+ premade scenes, 2400+ animations,
  hand-pose library, save/load scenes, anime + animal + realistic models, props library, custom .obj
  props, add images, export scene to .obj.

So the reel's "it's FREE … huge library … animals … unlimited options" describes the **paid** tier;
the free tier is a basic mannequin plus a 5-poses-per-session sampler. That is the gap worth naming,
not a lie in the strict sense — the app is free, the library it advertises is not.

## Artefact

`docs/artifacts/pose-my-art-2026-12-08/` (committed, so it survives):

- `seated-chair-{image,openpose,depth,canny,normal}.png` — 1024x1024 each
- `seated-chair-sheet.png` — 5 labelled panels, `seated-chair.json` — sizes + bytes
- `posemy-12s.mp4` — 1080x1920 / 30 fps / 11.45 s demo in the reel's own shape (hook -> four maps ->
  proof line), edge-tts en-US-AndrewNeural VO, built by
  `/opt/data/workspace/team/formats/demo-posemy/build.sh`; check sheet `check.jpg`
- `app-view.png` — the app on this box's software WebGL
- `reel-contact-sheet.jpg` — the 12 frames the reel was read from

A working copy of the pack is also at `out/pose-seated-chair-2026-12-08/` (gitignored by design) and
was built by `tools/pose_pack.py <export_dir> <out_dir> --slug <slug>`, so the rename + manifest +
contact-sheet step is repeatable. Skill: `creative/pose-reference-maps`.

Raw session files: `/opt/data/workspace/downloads/DgFoBZ1oDq0/` (reel mp4, contact sheet,
`posemy_test/` 512 px export, `posemy_1024/` the pack source).

## What this is good for on this box

- Pose + depth + canny + normal maps for the same frame, free, no key — the four preprocessors a
  ControlNet lane needs, at 1024, from a pose we chose instead of one we found.
- Not usable as an automated job: the posing step is mouse-driven UI, and the pose library needs a
  working WebGL parse first.

## Not verified

- Hand posing (IK drags on individual joints) — never exercised.
- Whether the pose library works in a normal GPU browser; the failure above is scoped to headless
  Chromium on software WebGL.
- The native Windows/Linux/macOS builds (they are the same web app in a wrapper and need a network
  connection anyway).
- Scene/premade-pose counts (5600+ / 6300+) — only the 2446 animation count is measured here.
