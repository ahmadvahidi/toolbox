# awesome-free-ai-apis — live intake, 2026-12-15

Repo: https://github.com/RitOnchain/awesome-free-ai-apis
Commit: `be44c5d654178be46d5e28854ef7d224fa5e30d1`
Claim: 89 free providers, 458 free model routes, 82 no card.

## What the 89 actually are

- 32 permanent free tiers
- 29 renewable-credit providers
- 28 one-time trial providers
- 82 need no card; 13 need phone verification; 7 need a card on file
- 458 API model routes plus 46 local-model routes (504 rows total)
- Only BlockRun is marked "no account at all". Kilo and a few others permit anonymous calls in practice,
  but model availability varies.

So "89 free providers" is directionally real as a directory, but not 89 permanent, always-free APIs.

## Repo checks

`scripts/validate.py` passed: 89 providers, 504 model rows, 10 local tools.
`scripts/build.py --check` passed: all 116 generated files are current.
All examples and scripts compile. The repo's `basic.py` and `failover.py` both ran successfully through
Groq. The logs are in `repo-checks/`.

## Real calls made

See `live_probes_summary.json` for the sanitized results.

- Kilo, no key: `nvidia/nemotron-3.5-lightning:free` answered PONG in 1.026 s and `kilo-auto/free`
  in 1.265 s. Both responses reported `cost: 0`.
- Kilo daily production probe: a German DHCP sentence generated in 6.664 s, 723 tokens, cost 0.
  It routed through `nvidia/nemotron-3.5-super-vl:free`. Output in `generated_dhcp_de.txt`.
- Groq, existing key: all 6 listed models were live; PONG in 0.372 s.
- OpenRouter, existing key: only 7 of the repo's 14 listed models were live. A live free model then
  returned an upstream 429. This is the strongest warning against using the repo's lists blindly.
- OVH, anonymous: one PONG in 1.498 s, then HTTP 429 on the second request.
- VLM Run, anonymous: `qwen/qwen3.5-0.8b` answered PONG in 0.191 s; the larger `qwen/qwen3.8-27b`
  returned 401 `model_not_entitled`, so anonymous access is model-dependent.
- AI Horde anonymous key: PONG in 21.873 s.
- BlockRun: all three free-model calls returned HTTP 429 `FREE_MODEL_FAILED`.

The directory is useful as a lead generator and failover index. It is not a substitute for a live
`/models` and one-request check at the moment of use.

## Wired into the agent

`tools/jobs/free_ai_api_directory.py`:

1. reads the 89-provider / 458-API-route dataset,
2. checks Kilo's live model catalog (6 of its 11 listed models were live),
3. picks a live free model,
4. writes one generic German mechanism sentence and a provenance JSON.

It sends only generic public technical prompts, reads no keys, and never publishes the draft. The job
is registered as `awesome-free-ai-apis` in the daily rotation.

## Verdict

`use` for discovery + the keyless Kilo path, with the live-check caveat. `skip` for treating all 89 as
permanently free or the badges as independent verification. The repo was three days old with one commit
at this read.

## Rotation side effect closed

The new entry changed today's rotation to `auto-editor`, which had a `use` verdict but no job. Installed
auto-editor 31.11.0 and added `tools/jobs/auto_editor_silence.py`. On a 49.62 s real clip padded to
53.62 s with silence, it produced a 41.10 s cut in 38.565 s: 12.52 s removed (4 s injected plus 8.52 s
of real pauses). `toolbox_daily_use.py run` completed successfully.
