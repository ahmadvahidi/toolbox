# n8n starter pack — 8 importable workflows from Zie619/n8n-workflows

Source: https://github.com/Zie619/n8n-workflows (57.4k stars, MIT, last upstream push 2026-06-24)
Picked on 2026-12-11 from 2,061 workflows with `tools/n8nflow.py`.

## Why only 8

`n8nflow.py export` validates every connection against the nodes actually present in the file.
Across the whole repo only **698 of 2,061 files (33.9%)** pass: 1,363 files keep connections that
point at nodes which are not in the JSON (27,524 dangling `error-handler-*` subnodes, 6,200 dangling
node UUIDs) — the scraper dropped those subnodes. Those files may still import, but the canvas shows
dangling wires and error branches that go nowhere. Every workflow here is one of the 698 clean ones.

## The set (channels first)

| file | nodes | needs | why it is here |
|---|---|---|---|
| rss-telegram.json | 19 | telegramApi | RSS → Telegram router, closest thing to our publish notify loop |
| rssfeedread-workflow.json | 12 | telegramApi | minimal scheduled RSS → Telegram, the pattern worth copying |
| n8n-youtube-channel-advanced-rss-feeds-generator.json | 21 | — | builds per-channel video RSS feeds with no API key and no credentials |
| automatically-update-youtube-video-descriptions-with-inserte.json | 10 | — | sheet-driven description/links update on existing uploads |
| youtube-to-raindrop.json | 7 | youTubeOAuth2Api, raindropOAuth2Api | YouTube trigger + third-party write, good trigger reference |
| get-only-new-rss-with-photo.json | 6 | — | dedupe-only-new-items + image extraction from RSS |
| telegramtrigger-workflow.json | 5 | telegramApi | smallest working Telegram trigger (5 nodes) |
| googlesheets-workflow.json | 5 | googleSheetsOAuth2Api | minimal Sheets read loop |

## Import

n8n → Workflows → ⋯ → **Import from File** → pick the JSON → open it → set the credential the
manifest names → test with the trigger node's "Execute step".

Nothing here is auto-activated: every file arrives inactive, which is what you want before the
credentials exist.

Machine-readable list: `manifest.json`.
