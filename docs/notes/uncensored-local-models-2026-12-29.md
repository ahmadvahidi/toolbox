# Uncensored local models — the 5-pick tweet, downloaded and measured

Filed 2026-12-29 · source: https://x.com/arifcreationai/status/2137885536836866283 (Arif, 2026-12-29 12:16 UTC)

The tweet lists one community-fine-tuned ("uncensored") GGUF per hardware size and says "all are
community edits, not official". Every link was resolved through `huggingface.co/api/models/<repo>`
(all 200, all apache-2.0, none gated) and the size the tweet quotes matches the file to the byte.

Owner order: download all five (48 GB RAM box, no discrete GPU — Intel HD 630 only).

## What was downloaded

Destination `C:/Users/Administrator/AppData/Local/hermes/workspace/models/gguf/` — 39.0 GB total,
all five start with the `GGUF` magic.

| # | pick (tweet) | file | size | downloads (HF) |
|---|---|---|---|---|
| 1 | Qwen3.5 2B Uncensored (8GB laptop) | `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf` | 1.27 GB | 154,188 |
| 2 | Qwen3.5 9B Uncensored (8GB GPU) | `Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf` | 5.63 GB | 1,203,612 |
| 3 | Qwen3.5 9B Defiant (12GB GPU) | `Qwen3.5-9B-The-Defiant-Fable-Uncnr-Heretic-NEO-MAX-Q4_K_M.gguf` | 6.83 GB | 1,977,314 |
| 4 | Inkling 2 Mini Uncensored (16GB Mac) | `Inkling-2-Mini-Uncensored-AD-IQ2_M.gguf` | 8.67 GB | 6,736,536 |
| 5 | Qwen3.8 27B Heretic (24GB GPU / 32GB Mac) | `Qwen3.8-27B-Heretic-Q4_K_M.gguf` | 16.55 GB | 6,462,401 |

Repos: `HauhauCS/Qwen3.5-{2B,9B}-Uncensored-HauhauCS-Aggressive`,
`DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF`,
`AtomicChat/Inkling-2-Mini-Uncensored-GGUF`,
`0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`.

Download time: 22:27 → 22:43 UTC (16 min for 39 GB, ~40 MB/s from HF via `curl -L -C -`).

## Runtime on this box (CPU only, 8 logical cores, 47.7 GB RAM)

llama.cpp `b13806` (v1.2.0-dev), `llama-b13806-bin-win-cpu-x64.zip` (27 MB) unpacked to
`.../models/llama.cpp/`. The first run died with `STATUS_DLL_NOT_FOUND` because the box had no VC++
runtime — fixed with `vc_redist.x64.exe /install /quiet /norestart` (exit 0); do not copy DLLs out of
other apps' folders, the old `msvcp140.dll` from the Intel package crashed with 0xC0000005.

`llama-cli.exe -m <file> -p "…" -n 16..40 -t 6 --no-warmup -st --temp 0.7 < /dev/null`
(`-no-cnv` no longer exists in this build; `-st` is the single-turn flag).

| model | prompt t/s | generation t/s |
|---|---|---|
| Qwen3.5 2B Q4_K_M | 52.3 | 15.1 |
| Qwen3.5 9B Uncensored Q4_K_M | 10.4 | 3.5 |
| Qwen3.5 9B Defiant Q4_K_M | 11.2 | 3.3 |
| Inkling-2-Mini IQ2_M | 0.9 | 1.9 |
| Qwen3.8 27B Heretic Q4_K_M | 4.1 | 1.4 |

Read: the 2B is interactive, the two 9Bs are usable for batch/offline work (~3.4 t/s), Inkling and
the 27B are load-and-wait (1.4–1.9 t/s) and only worth running for a specific answer. All five load
and answer on CPU with no GPU, so the tweet's hardware sizing is about comfortable speed, not about
whether the model runs at all.

## Still open

- No `mmproj` vision file downloaded for Inkling (it is image-text-to-text); text path verified only.
- No LM Studio install here — llama.cpp CLI was used instead.
- The 27B's multilingual variant (`RVN-Q4_K_M-multilingual.gguf`, same 16.55 GB) was not taken.
