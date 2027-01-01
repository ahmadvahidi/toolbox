# Notes

Deep-dive notes that are too long for an index line. One file per subject, dated at the top, with the
sources that were live when it was written. If a note and a source disagree later, re-check the source.

| note | filed | one line |
|---|---|---|
| [dnstm-2027-01-01.md](dnstm-2027-01-01.md) | 2027-01-01 | `net2share/dnstm`: built + 29 test packages ok + 9 e2e tunnels in 15.1 s; installed on DE1 as tunnel dns1 (VayDNS, ~18.5 Mbit/s direct); NS delegation is the owner's step |
| [key-skills-2030-2026-12-31.md](key-skills-2030-2026-12-31.md) | 2026-12-31 | bixa.ai «مهارت‌های کلیدی تا ۲۰۳۰» vs WEF Future of Jobs 2025: 39%/7-of-10/63% confirmed; WEF has 26 skills, the 34-in-five-groups is Bixa's split |
| [glossary-of-design-2026-12-31.md](glossary-of-design-2026-12-31.md) | 2026-12-31 | `alirezach/glossary-of-design`: 531 Persian-named prompt styles counted (531/531 images, 169 prompts, 247 terms, 22 recipes), CC BY-SA 4.0, wired as a daily 9-style contact sheet |
| [llmfit-2026-12-30.md](llmfit-2026-12-30.md) | 2026-12-30 | `AlexsJones/llmfit` installed via winget and run on this box: 17,195 models scored, top pick 11B Q4 at Good, but its tok/s is ~2.5x low vs our measured 3.5 t/s |
| [uncensored-local-models-2026-12-29.md](uncensored-local-models-2026-12-29.md) | 2026-12-29 | Five uncensored GGUF picks from an X post: all links real, all 39 GB downloaded, all five load on CPU (2B 15.1 t/s down to 27B 1.4 t/s) |
| [awesome-free-ai-apis-2026-12-15.md](awesome-free-ai-apis-2026-12-15.md) | 2026-12-15 | 89 free-API leads tested live: Kilo keyless generation works, OpenRouter list is half stale, and today's auto-editor rotation hole is closed |
| [video-skills-reel-2026-12-13.md](video-skills-reel-2026-12-13.md) | 2026-12-13 | Ten video skills from one reel: all identified, run and installed; seven daily jobs, plus the LivLiv rotation hole closed |
| [cross-section-explainer.md](cross-section-explainer.md) | 2026-12-12 | The anatomy-channel method rebuilt in PixiJS: 16 s layered explainer, 72 ms/frame capture, four faults that each cost a re-render |
| [six-repos-dec1-7-2026.md](six-repos-dec1-7-2026.md) | 2026-12-12 | Six repos from one 46 s reel: sculta run and wired (12.1 ms watertight gear drive), pixelcore selftest 14/14, zword 24 ms on our own binary, three parked with their hardware gate |
| [rsa-factoring-state-2026.md](rsa-factoring-state-2026.md) | 2026-12-06 | What the RSA-260 record means, and the arithmetic that puts RSA-2048 ~10^7 years out of reach |
| [xui-client-removal.md](xui-client-removal.md) | 2026-12-06 | Deleting one 3x-ui client for real: DB tables, config regen, shared-secret rotation, handshake proof |
| [daily-automation-map.md](daily-automation-map.md) | 2026-12-06 | The 58-job cron fleet by hour, and the four rules it converged on |
| [anymachine.md](anymachine.md) | 2026-11-21 | `apekshik/anymachine`: reference images → one Python script → Blender geometry, verified by running it |
| [inferssd.md](inferssd.md) | — | SSD-resident inference notes |

Rules for a note here:

- Numbers come with the date they were true and a link. No "roughly" without a source.
- If it is a procedure, it ends with the command that *proves* it worked, not with "restart the service".
- Nothing secret: no keys, tokens, UUIDs, passwords or full addresses of private hosts. A note that needs
  a credential says where it lives on the machine instead.
