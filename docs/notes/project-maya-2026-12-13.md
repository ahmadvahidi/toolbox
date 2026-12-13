# Project Maya — real local inference on a CPU-only box, 2026-12-13

Source: https://vm.tiktok.com/ZGd4p93dA/ — @gittrend.io, posted 2026-12-13, 28.47 s. The voice says
Project Maya runs huge models on the GPU you already own, from 8 GB, with browser chat/monitor and
"nothing leaves your machine". Full audio/frame reading: `/opt/data/workspace/downloads/ZGd4p93dA/NOTES.md`.

## Identity first

The on-screen quick-start says `github.com/project-maya/maya`; the caption link points to
`mw00/project-maya`, which is the real intake. Live API: 3,930 stars, 589 forks, only 24 watchers,
created 2026-10-06, v1.2.16. Core is MIT, but the Qwen4 engine has its own attribution licence and
every model has its own licence; the tested Qwen4 GGUF is Apache-2.0.

## What ran on this machine

Hardware: no GPU, 6 CPU threads, 7.7 GB RAM, 67 GB free. The default GLM check stops correctly:
no NVIDIA GPU. The project's own Qwen4 CPU check accepts this PC and suggests UD-IQ1_S (21 GB).

- CPU engine compiled in 20 s.
- 10 C++ CPU tests passed with the CI's `-Werror` flags.
- 269 Python tests executed, 15 skipped, 0 failed; HIP mapping check passed.
- Installed Qwen4-35B-A3B UD-IQ1_S + engram + MTP, 23,279,140,608 bytes, SHA-256 checked.
- `/v1/models` reported the 131,072-context model loaded. Dashboard HTML loaded.
- Real prompt: `What is 17 multiplied by 23? Answer with only the number.` -> `391`.

The deciding number: 268 s wall for 12 completion tokens. Prompt 0.5 tokens/s; generation
0.1 tokens/s. First-start drafting auto-calibration was still unfinished at 242 s, so the smoke test
used drafting off. This is real local inference, not a useful interactive endpoint on this box.

Evidence: `docs/artifacts/project-maya-2026-12-13/` — raw response and timings, dashboard, hardware
check and test summaries.

## Verdict and claims

`consider`, with no schedule and no agent traffic routed to it. Trigger to revisit: a supported GPU
with enough memory for the target model, then run the same benchmark and wire the local
OpenAI-compatible endpoint.

The "8 GB" case is scoped: supported small models such as Inkling 2 Mini / Qwen4 can start from an
8 GB GPU with the rest in RAM/disk. It does not mean the 321B-748B models fit in 8 GB. Runtime local
chat is consistent with the privacy claim; setup still contacts GitHub/Hugging Face. GPU speed claims
were not reproduced on this CPU-only machine.

Installed `project-maya-local` skill with paths, restart command and measured limits. The server was
stopped after the test. Restart:

```bash
cd /opt/data/workspace/downloads/ZGd4p93dA/project-maya
./run-maya-qwen4-ud-iq1_s.sh --port 8081 --plain
```
