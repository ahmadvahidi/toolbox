# awesome-free-ai-apis — 89 entries, but only the live ones count, 2026-12-15

Repo: https://github.com/RitOnchain/awesome-free-ai-apis (commit `be44c5d`).
The claim is a useful directory, not 89 permanent free APIs: 32 permanent tiers, 29 renewable-credit
providers and 28 one-time trials. 82 take no card; only one entry is explicitly no-account.

## Checks and real calls

The repo's own checks are healthy: data validation passes (89 providers, 504 model rows, 10 local
tools), all 116 generated files are current, examples compile, and `basic.py` plus `failover.py` ran
through Groq.

The important evidence came from live calls:

- Kilo with no key: two PONG answers in 1.03 s and 1.27 s, cost 0.
- Kilo production probe: one German DHCP sentence in 6.66 s, 723 tokens, cost 0.
- Groq: 6/6 listed models live, PONG in 0.37 s.
- OpenRouter: only 7/14 listed models live; our first live free call hit upstream 429.
- OVH anonymous: one success, then 429. BlockRun: three 429s. AI Horde anonymous: 21.9 s.
- VLM Run: the small model answered anonymously; the larger model required a card.

Evidence: `docs/artifacts/awesome-free-ai-apis-2026-12-15/` (sanitized probe summary, generated German
sentence and repo check logs).

## How it is used here

`tools/jobs/free_ai_api_directory.py` reads the directory, checks the live Kilo catalog (6/11 listed
models live), and writes a generic German mechanism draft plus provenance JSON. It reads no keys, sends
no private prompts and never publishes. Registered as `awesome-free-ai-apis` in the daily rotation.

Verdict `use` for discovery plus that concrete Kilo path, with one caveat attached to every use:
re-check `/models` and make one request before relying on any provider. The repo is three days old with
single-commit history; the badges are marketing until a live call proves them.

Side effect: the new entry made today's rotation land on auto-editor, which had no job. Installed
auto-editor 31.11.0 and wired `tools/jobs/auto_editor_silence.py`; a real 49.62 s clip padded to
53.62 s became 41.10 s in 38.565 s (12.52 s removed). `toolbox_daily_use.py run` is green.
