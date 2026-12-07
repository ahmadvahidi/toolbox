# Pose Studio (Aryan-mor/pose-studio-extension) — run log, 2026-12-07

Chrome MV3 extension that turns three references (portrait, costume, pose) into a request for
Gemini / ChatGPT / Grok inside the user's own logged-in tab. No API key, no backend.

Verdict: **consider** — the picker, the catalogues and the prompt builder are proven here; the
final "attach + select Create image + send" leg needs a signed-in chat account this box does not have.

## What was run

1. `git clone --depth 1` → `/opt/data/workspace/pose-studio` (135 MB, 68 MB of it gallery thumbs).
2. `pnpm install --frozen-lockfile` (2.1 s, pnpm 10.15.1, node 26.12.1) then `pnpm build`
   (`tsc -p . && node scripts/build-extension.mjs`) → `extension-dist/` with manifest v3,
   `background.js`, `content.js`, `data/*.json`, `thumbs/`.
3. Loaded the build unpacked in Chromium 1248 headless
   (`/opt/hermes/tools/chromium-1248/chrome-linux64/chrome`, playwright
   `launch_persistent_context`, `--load-extension` + `--disable-extensions-except`).
   The chat site was replaced by a local https page served on 127.0.0.1:8443, mapped to
   `gemini.google.com` with `--host-resolver-rules=MAP gemini.google.com 127.0.0.1:8443`
   and a self-signed cert (`--ignore-certificate-errors`), because the content script only
   matches the real chat origins.
4. The toolbar icon cannot be clicked headless, so `chrome.action.onClicked` was emulated from the
   extension's own service worker:
   `chrome.tabs.query({active:true,currentWindow:true})` → `chrome.tabs.sendMessage(tabId,{type:'toggle'})`.

## Measured

- content script injected `#pose-studio-host` (shadow DOM), MV3 service worker `background.js` running.
- overlay opens: three slots (Portrait / Costume / Pose), grid 60 cards per page, filters
  ("All sections / Face Reference / Styling & Mood), 12 style presets (none … concept_sheet).
- catalogues: `portrait-en.json` 1,499 + `costume-en.json` 1,407 + `pose-en.json` 1,439 = **4,345**
  references, so the "4,300+" claim is exact.
- real picks: portrait `f71f980dde3`, costume `SPR-0001` (Ivory frill knit denim mini skirt coat),
  pose `full_single_P001_front` (Leaning-Back Sit · One Knee Up, Front).
- the prompt is generated verbatim with the Image 1/2/3 mapping and the chosen style
  (Realistic, 85 mm, 8K): see `docs/artifacts/pose-studio-bundle-2026-12-07.jpg`.
- the extension's privileged fetch (`fetch` from the extension origin, host permission on
  `*.pages.dev`) returned all three full-size references: 200 / image/png /
  1,895,954 B · 1,104,287 B · 273,032 B.

## Not verified

- The send leg (attach three files, pick the "Create image" tool, press send, capture the result
  into IndexedDB) requires a signed-in Gemini / ChatGPT / Grok tab — no account exists on this box.
- A Gemini-API reconstruction of the same recipe is blocked by quota, not by code:
  `GOOGLE_API_KEY` answers **429** on `gemini-3-pro-image-preview` and `gemini-2.5-flash-image`
  with `free_tier_requests limit: 0`, retry in 11h48m.

## Caveats

- Permissions are `scripting` + host permissions on the three chat origins, the three
  `*.pages.dev` galleries, `*.googleusercontent.com`, `*.oaiusercontent.com`, `*.x.ai`,
  `api.github.com` (release check for the update banner). No analytics, no server — the README's
  "nothing is sent to us" matches the code.
- Poses (Sexy, Intertwined) and costumes (Sexy, Lingerie) are 18+ and both sites refuse them;
  nothing blocks the send, the refusal comes from the chat site.
- Selectors live in `extension/src/site.ts` and break when a chat site changes its markup.

## Reproduce

```bash
cd /opt/data/workspace/pose-studio && pnpm install --frozen-lockfile && pnpm build
/opt/data/skills/.venv/bin/python /opt/data/cache/scratch/pose-test/run.py     # overlay + picks + prompt
/opt/data/skills/.venv/bin/python /opt/data/cache/scratch/pose-test/fetch_test.py  # 3 refs from extension origin
```

Artifacts: `docs/artifacts/pose-studio-overlay-2026-12-07.png`,
`docs/artifacts/pose-studio-bundle-2026-12-07.jpg`.

## What was built with it (2026-12-07)

`docs/artifacts/pose-studio-plate-2026-12-07.jpg` (1200x1500) — a lookbook plate from the exact
three references the extension picked, not a model output: the portrait graded and cropped as the
hero, the costume and the mannequin pose as the reference strip, the generated prompt transcribed
in the copy. Deterministic PIL build, `docs/repro/pose-studio-plate.py`, ~0.5 s.

Why it is not a generated image: every image lane reachable from this box refused today —
`GOOGLE_API_KEY` → 429 `free_tier_requests limit: 0` on both `gemini-3-pro-image-preview` and
`gemini-2.5-flash-image`; OpenRouter → **402** "requires at least $1.00 in balance" for image
output (credits: 0); keyless pollinations exposes one text2img model (`sana`) with no reference
input, and two attempts scored 4/10 with the art-director check (wrong garment, feet cropped,
pollinations watermark). The recipe itself is ready: three refs + prompt, one send away.
