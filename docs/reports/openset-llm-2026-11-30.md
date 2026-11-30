# openset-llm — 2026-11-30

**Verdict: `watch`.** Engine and model verified on this box; the 27B tier needs a host with ~7 GB of
**free** RAM, which this container does not have.

## What the reel claimed

Forwarded text (MatinSenPaii): a 27B model at **17–20 tok/s** on an **8-core / 8 GB**, no GPU, engine
`openset-llm`, model `Bonsai-2-27B` (ternary build of Qwen3.8-27B, **5.95 GB**), one-command install,
OpenAI-compatible API; **4.2–4.3×** faster than `ik_llama.cpp`, **5.9–6.1×** faster than PrismML's
llama.cpp fork, quality unchanged (GSM8K, HumanEval, MBPP); full speed needs AVX-512.

## Verified

| Item | Result |
|---|---|
| Repository | `opensetlabs/openset-llm` — 2,702 ★, 275 forks, MIT, created 2026-11-13, pushed 2026-11-28 |
| Release | v0.3.4, `openset-llm-linux-x86_64.tar.gz` 19,098,202 B, 612 downloads |
| Claim vs README | identical wording — the reel is a faithful paraphrase, not an invention |
| Model size | 5,946,648,928 B (5.95 GB) on HF, confirmed by `x-linked-size` and the local file |
| Model integrity | `sha256 53107f53…33ee3` = HF `x-linked-etag` |
| Engine runs here | `llama-cli --version` → `0.2.0-dev (build 10777, commit e3de71522)` |
| Engine serves tokens here | Qwen2.5-0.5B-Q4, 6 threads: **83.32 tok/s** decode, 242.44 tok/s prompt, 80 tokens in 948 ms |
| The 27B here | **OOM-killed** (`SIGKILL`) at ~14 s inside `load_model`, twice, at ctx 2048 and ctx 512 |

## The gate (numbers, not adjectives)

- `MemTotal` 8,043,404 kB; free at start ≈ **4.3 GB**; **no swap**; no root (no `sudo` on the box).
- Vendor's own resident-set figure for the server: **~7.0 GB**.
- 7.0 > 4.3 → the loader is killed. `/sys/fs/cgroup/memory.events` shows `oom_kill 2`.
- It is a RAM gate, not a CPU/codec gate: the same binary decodes a 0.5B GGUF at 83 tok/s here.

## Where the reel is loose

1. **17–20 tok/s is the AVX-512 row.** This box is Zen 3 (`avx avx2 fma f16c`, no AVX-512); the
   vendor's own AVX2-only measurement is **6.1–7.7 tok/s** (0.7×), i.e. ~5–7 tok/s at our 6 vCPU.
2. **"8 GB" = 8 GB with nothing else on it.** An agent stack using 3.5 GB leaves too little; the
   machine must give the server ~7 GB.
3. The 4.2–4.3× / 5.9–6.1× ratios and the GSM8K 39/40 + 83.1 % pass@1 are **the vendor's own
   measurements on 8 vCPU AVX-512 cloud boxes** — reproduced by them (`bench/`), not by us.

## Files

- `data/openset-llm-box.json` — raw measurements and machine facts behind this report
- `/opt/data/workspace/openset-llm-run/NOTES.md` — local install layout + reproduce commands
- `/opt/data/workspace/openset-llm/` — clone; `/opt/data/workspace/openset-llm-run/` — engine + 5.95 GB model

## Activation when hardware exists

A dedicated 8 GB host, or an 8 GB VM on the Proxmox box (32 GB, i5-10500T → AVX2-only, so expect the
6–8 tok/s tier). Command: `OPENSET_LLM_HOME=… ./serve --no-webui --port 8099 --ctx 2048 --threads N`,
then measure with the vendor's `bench/quick.sh` and replace the estimate in this report with a real
number before any video quotes it.
