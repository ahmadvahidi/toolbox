# Arena AI — legitimacy and free-tier check (2026-12-17)

Canonical URL: https://arena.ai/ (the forwarded Facebook tracking parameter is not needed)
Verdict: **consider** — legitimate hosted service worth a manual test, not connected to our pipeline.

## What it is

Arena is the current name of LMArena/Chatbot Arena, created by UC Berkeley researchers and operated by
Arena Intelligence Inc. It provides model comparison, direct chat, agents, website/app building, media
creation and public leaderboards. The old `lmarena.ai` domain redirects to `arena.ai`.

## Claim check

- **“It gives free tokens” — only partly accurate.** The official credit-system article describes a
  daily balance of **usage credits**, not a grant of API tokens. The first prompt starts a 24-hour
  period; when the balance runs out, the UI shows when it refreshes.
- **Free use is real, but bounded.** The official Pro-plan article says free daily usage remains and Pro
  is optional. Frontier models in Direct/Side-by-Side and direct model selection in Agent Mode are
  restricted on the free plan.
- **The API is not a blanket free tier.** Arena API charges per token by model; direct models use the
  labs' list prices and the router has its own prices. No account was created, so the exact daily credit
  amount and a model generation could not be measured.

## Technical checks

- `https://lmarena.ai/` returned HTTP 301 with `Location: https://arena.ai/`.
- `https://arena.ai/` returned HTTP 403 to bare `curl`, with Cloudflare protection on the live browser
  path. A real browser session reached “Performing security verification” (Cloudflare), not an account
  or model result. This is a bot gate, not proof of fraud; it also means automation is not a free lane.
- Public page extraction returned the product page and FAQ. The official help-center pages were readable.

## Privacy caveat

Arena's direct-chat page warns that conversations and certain personal information are disclosed to the
relevant AI providers and may otherwise be disclosed publicly for community/research purposes. Do not
put passwords, API keys, private documents, student records, financial data or other sensitive material
into it.

## Fit

Useful for Ahmad to compare models manually on non-sensitive prompts. No wallet or crypto step is part
of the documented service. It is not wired into Hermes or the publishing pipeline; no cron job while the
account/Cloudflare gate blocks unattended use.

## Sources

- https://arena.ai/company/about
- https://help.arena.ai/articles/5476762589-credit-sytem
- https://help.arena.ai/articles/1761803627-arena-experiments-the-pro-plan
- https://help.arena.ai/articles/7012906717-arena-api-api-pricing-and-credit-usage
- https://arena.ai/direct
