# Project Maya — measured intake, 2026-12-13

Source reel: https://vm.tiktok.com/ZGd4p93dA/ (@gittrend.io, 28.47 s, HEVC/AAC 720x1280).
Real repo: `mw00/project-maya`, release v1.2.16. The reel's on-screen `project-maya/maya` quick-start
is not the repo the caption links to.
Full reading: `/opt/data/workspace/downloads/ZGd4p93dA/NOTES.md`.

## Files

- `dashboard.png` — the local dashboard loaded in a browser.
- `inference_response.json` — raw OpenAI-compatible response, including server timings.
- `inference_summary.json` — compact measured result.
- `hardware.txt` — CPU/RAM/disk/GPU state.
- `hardware_check_qwen4_cpu.log` — the project's own check accepting its CPU path.
- `cpu_tests_summary.txt` — 10 compiled CPU tests, all pass.
- `python_tests_summary.txt` — five Python modules run: 269 executed, 15 skipped, 0 failed.
- `hip_compat.log` — AMD mapping check, pass.

## The deciding numbers

- CPU engine compiled in 20 s on this no-GPU box.
- Qwen4-35B-A3B UD-IQ1_S model + engram + MTP: 23,279,140,608 bytes, installer SHA-256 checked.
- Prompt `What is 17 multiplied by 23?` returned `391` correctly.
- Wall 268 s for 12 completion tokens. Prompt 0.5 tokens/s; generation 0.1 tokens/s.
- Verdict `consider`, not scheduled. A supported GPU is the trigger for a production test.

The server was stopped after the run. It can be restarted on port 8081 (8080 belongs to pixelcore):

```bash
cd /opt/data/workspace/downloads/ZGd4p93dA/project-maya
./run-maya-qwen4-ud-iq1_s.sh --port 8081 --plain
```
