# Toolbox — everything Gabimaru has actually checked

A working inventory of tools, libraries and claims that came in through forwards, reels and
conversations — each one verified against the real repository, with a verdict for **this**
machine: a headless Linux box, 6 cores, 7 GB RAM, **no GPU**, running Hermes, Telegram bots and
a YouTube pipeline.

Numbers refreshed from `api.github.com` on **2026-12-07** by `tools/verify.py`.
Stars are a snapshot, not a quality score.

**Verdicts** — `use` shipped/installed · `consider` worth it, needs a decision · `watch` right tool, needs hardware we do not have · `park` useful to a human, useless on a server · `skip` we already do it better with code · `dead` repo gone or abandoned.

## Index

| | Tool | What it is | ★ | Licence | Last push |
|---|---|---|---:|---|---|
| ✅ in use | **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** | A feature-rich command-line audio/video downloader | 213,488 | Unlicense | 2026-12-06 |
| ✅ in use | **[prompts.chat](https://github.com/f/prompts.chat)** | Open prompt + agent-skill library (2,916 prompts incl. 650 image and 89 video, 177 multi-file agent skills) with a stateless MCP endpoint and a Claude Code plugin | 179,386 | NOASSERTION | 2026-12-06 |
| ✅ in use | **[llama.cpp](https://github.com/ggml-org/llama.cpp)** | CPU/GPU inference for GGUF models | 137,979 | MIT | 2026-12-07 |
| ✅ in use | **[hyperframes](https://github.com/heygen-com/hyperframes)** | Open-source AI video editor: edit your own footage, or create and remake any video with Claude | 96,789 | Apache-2.0 | 2026-12-07 |
| ✅ in use | **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** | Mirror of https://git.ffmpeg.org/ffmpeg.git | 69,049 | NOASSERTION | 2026-12-07 |
| ✅ in use | **[colibri](https://github.com/JustVugg/colibri)** | C engine that streams MoE expert weights from NVMe, so 300B-1.5T models (GLM-5.2 744B, DeepSeek V4, Kimi K3) run on CPU-only machines; OpenAI/Anthropic API, dashboard, MCP server | 55,143 | Apache-2.0 | 2026-12-07 |
| ✅ in use | **[GSAP](https://github.com/greensock/GSAP)** | GSAP (GreenSock Animation Platform): high-performance JavaScript animation for anything JavaScr | 31,942 | none | 2026-11-04 |
| ✅ in use | **[MuJoCo](https://github.com/google-deepmind/mujoco)** | Google DeepMind physics engine (rigid bodies, contacts, actuators): robot sim and physical animation, Python bindings, Apache-2.0 | 18,772 | Apache-2.0 | 2026-12-07 |
| ✅ in use | **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** | Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract and an M | 14,818 | MIT | 2026-12-07 |
| ✅ in use | **[Replica skill](https://github.com/Jakeschincariol/replica-skill)** | Eleven Claude skills that clone any app clean-room: recon -> architect -> design -> build -> backend -> test -> diff -> entrepreneur -> brand -> launch -> deploy, with six stdlib-only Python tools | 11,722 | MIT | 2026-10-03 |
| ✅ in use | **[pixelfx](https://github.com/patch-gg/pixelfx)** | 244 pixel-art effects, each one a small piece of code; palette/mirror/reseed options and an act system for character moves | 11,638 | MIT | 2026-11-13 |
| ✅ in use | **[Edge0 (edge0-infer)](https://github.com/Edge0-AI/Edge0)** | Streaming MoE inference engine: 35B-A3B (Qwen3.6-35B-A3B, 4-bit) with expert weights on SSD, a trained prerouter and Recover-LoRA | 11,468 | Apache-2.0 | 2026-12-01 |
| ✅ in use | **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | CPU-only text-to-speech with voice cloning: 100M model (1.9M for English), 7 languages (en/fr/de/pt/it/es/nl), streaming with ~200 ms first chunk, Python API + CLI, MIT | 10,521 | MIT | 2026-12-06 |
| ✅ in use | **[auto-editor](https://github.com/WyattBlue/auto-editor)** | Effort free video editing! | 6,342 | Unlicense | 2026-12-07 |
| ✅ in use | **[blender-skills](https://github.com/arjun988/blender-skills)** | 94 specialist Blender skills for Cursor, Claude Code, Kiro and Codex, plus an MCP route from blockout to engine export. | 6,159 | MIT | 2026-11-06 |
| ✅ in use | **[PySceneDetect](https://github.com/Breakthrough/PySceneDetect)** | :movie_camera: Python and OpenCV-based scene cut/transition detection program & library. | 5,772 | BSD-3-Clause | 2026-12-05 |
| ✅ in use | **[ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase)** | Clawd character kit for p5.brush: 31 acted emotions, an 11s demo, ANIMATION_GUIDE | 3,510 | MIT | 2026-09-24 |
| ✅ in use | **[code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts)** | 341 code-rendered animation styles with prompts | 1,790 | NOASSERTION | 2026-11-05 |
| ✅ in use | **[LivLiv Player](https://github.com/livliv-dev/player)** | 2.5D avatar player for the web: WebGL2, ~30KB core, lip sync + MediaPipe face tracking in-browser, VRM/PNGTuber support, 21 sample characters | 1,681 | Apache-2.0 | 2026-12-03 |
| ✅ in use | **[usque](https://github.com/Diniboy1123/usque)** | Open-source Cloudflare WARP MASQUE client | 1,592 | MIT | 2026-07-20 |
| ✅ in use | **[shapeshift-labs-ink-studio](https://github.com/siliconjungle/shapeshift-labs-ink-studio)** | Pixel-art Gaussian splat toolkit that renders on the CPU from Node — no GPU, no browser. Cloned and run here 2026-12-05: `render watcher --t 2.6 --colored` -> 900x620 in 2.0 s, 112,465 splats, 14-colour palette, 225x155 art pixels at 4 screen px; `turn --n 8` -> 8-angle sheet 2400x840 in 3.4 s; `clip --from 0 --to 6 --fps 12` -> 72-frame animated PNG; `render examples/sculpt.js` (our own JS scene) 0.3 s. Zero runtime deps, MIT, 1,562 stars / 121 forks, created 2026-11-16. This is the motion path for the pixel-splat look on this box: the browser viewer of the sibling repo runs at 1 fps under software WebGL2. | 1,581 | MIT | 2026-11-26 |
| ✅ in use | **[ascii.rest](https://github.com/bas3line/ascii)** | 240 animated ASCII pieces for the web, one <ascii-art> tag, MIT | 1,346 | MIT | 2026-12-04 |
| ✅ in use | **[spritefusion-sprite-normals](https://github.com/Hugo-Dz/spritefusion-sprite-normals)** | Rust CLI + WASM library that generates normal maps from a pixel-art sprite, sprite sheet or GIF/APNG, keeping pixel resolution and transparency, so 2D art reacts to dynamic lighting (2.5D games, lit pixel inserts) | 888 | MIT | 2026-10-20 |
| ✅ in use | **[video-shotcraft](https://github.com/kingselyjoe/video-shotcraft-dsh)** | Agent skill for cinematic product/launch videos: 152 shot recipe cards, 209 motion-style previews, 149 SFX + 5 BGM, and a Remotion 4 template; DeepSeek Harness / Claude Code / Codex skill format, Apache-2.0 | 219 | Apache-2.0 | 2026-08-18 |
| ✅ in use | **[Animation Handbook](https://github.com/matinmonshizadeh/animation-handbook)** | 176 web-animation techniques as standalone, dependency-free HTML/CSS/JS pages: scroll effects, entrances, page transitions, micro-interactions, text, 3D/advanced, ambient backgrounds — each with a live demo, settings, a README explaining the mechanism and a copy-paste prompt | 202 | MIT | 2026-12-04 |
| ✅ in use | **[pixelart-gaussiansplat](https://github.com/cobanov/pixelart-gaussiansplat)** | Browser pixel-art Gaussian-splat viewer plus a Node scene builder: 3D scenes written as code (SDF islands) or converted glTF/GLB models, rasterised to hard limited-palette pixels with dark outlines, and a frame-exact capture mode for video | 182 | MIT | 2026-11-17 |
| ✅ in use | **[Goofy Fish](https://github.com/nilbuild/goofyfish)** | Small stick-figure browser games, one self-contained HTML file each, plus the machinery that makes new ones: a 47 KB working template, a style guide, snippets.js (posed figure, particles, sound, fitView) and Playwright gates (game:check, game:motion). MIT | 161 | MIT | 2026-11-22 |
| ✅ in use | **[PlanTo3D](https://github.com/23f2005639/planto3d)** | Floor-plan PDF in, furnished walkable 3D house out — no LLM anywhere: pdftocairo/pdftotext read every line, detect.py derives walls/doors/windows/rooms/stairs/scale, furnish.py places furniture by rules per room type, blender/gen.py builds the house with openings cut and blender/bake.py bakes one light map per storey, and a three.js viewer walks it with collision and stairs. | 70 | MIT | 2026-12-04 |
| ✅ in use | **[leira-pixelfx](https://github.com/Leira-Studio/leira-pixelfx)** | Pixel-art VFX app (Electron + a single-file web build): 552 animated effects, scene editor, palette swap, export to PNG frames + sprite sheet + Unity importer | 1 | none | 2026-12-06 |
| 🟡 consider | **[ECC](https://github.com/affaan-m/ECC)** | 299k-star agent harness: 314 skills, 71 agents, 98 commands (plan→code→test→review) | 317,849 | MIT | 2026-12-07 |
| 🟡 consider | **[MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)** | Topic or keyword in, finished 9:16 video out: LLM script -> footage search keywords -> stock clips -> subtitles -> BGM -> render. WebUI plus HTTP API; provider-agnostic (many LLM keys, Pexels/Pixabay/Coverr or local material for footage). | 148,091 | MIT | 2026-12-03 |
| 🟡 consider | **[awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** | 57 runnable AI app folders (agents, RAG, voice): Streamlit demos, ~17.7k Python lines total, Apache-2.0 | 147,102 | Apache-2.0 | 2026-12-05 |
| 🟡 consider | **[remotion](https://github.com/remotion-dev/remotion)** | 🎥      Make videos programmatically with React | 78,086 | NOASSERTION | 2026-12-05 |
| 🟡 consider | **[Cal.com (cal.diy)](https://github.com/calcom/cal.diy)** | Self-hosted scheduling pages (Calendly alternative) | 50,640 | MIT | 2026-11-13 |
| 🟡 consider | **[motion](https://github.com/motiondivision/motion)** | A modern animation library for React and JavaScript | 36,157 | MIT | 2026-12-07 |
| 🟡 consider | **[video-use](https://github.com/browser-use/video-use)** | Edit videos with coding agents | 31,990 | MIT | 2026-10-08 |
| 🟡 consider | **[silero-vad](https://github.com/snakers4/silero-vad)** | Silero VAD: pre-trained enterprise-grade Voice Activity Detector | 10,838 | MIT | 2026-11-26 |
| 🟡 consider | **[skills](https://github.com/remotion-dev/skills)** | Agent Skills | 8,911 | none | 2026-12-02 |
| 🟡 consider | **[huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion)** | Claude skill collection for hand-drawn and painterly motion | 8,359 | MIT | 2026-12-05 |
| 🟡 consider | **[AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator)** | Long-form -> 9:16 shorts: faster-whisper transcription, LLM highlight ranking (OpenAI/Gemini), OpenCV face-tracking crop | 6,733 | MIT | 2026-11-30 |
| 🟡 consider | **[100x Engineer Skill](https://github.com/DeadInternetStudios/100x-engineer-skill)** | Agent skill + CLI (Node >=22) for Claude Code, Cursor, Codex and Pi: it writes the spec first, cuts the work into small pure blocks, model-checks each block exhaustively with a bundled dependency-free explicit-state checker, checks the seams, has a second model review the code and screens, and keeps a per-property ledger with a mutation score proving each check can fail | 4,943 | MIT | 2026-12-06 |
| 🟡 consider | **[threejs-skills](https://github.com/CloudAI-X/threejs-skills)** | None | 4,929 | MIT | 2026-10-19 |
| 🟡 consider | **[motion-design-skill](https://github.com/LottieFiles/motion-design-skill)** | Universal motion design principles for AI agents — timing, easing, choreography, and Disney ani | 4,235 | MIT | 2026-11-23 |
| 🟡 consider | **[herk-edit-kit](https://github.com/nateherkai/herk-edit-kit)** | Herk Edit Kit by Nate Herk: edit videos, reels, and YouTube Shorts with Codex or Claude Code. 1 | 3,416 | NOASSERTION | 2026-10-14 |
| 🟡 consider | **[anidoodle](https://github.com/alexgreensh/anidoodle)** | Animated doodle/sketch skill for Claude | 2,867 | Apache-2.0 | 2026-11-05 |
| 🟡 consider | **[PoseWear](https://github.com/atuizz/posewear)** | Pose / outfit / portrait reference galleries (98 poses, 1760 anime outfits, portraits, expressions, hair, scenes, lighting, props) with bilingual CN/EN prompts, plus a bring-your-own-key AI try-on studio that runs in the browser (Cloudflare Pages, PWA, IndexedDB history) | 2,575 | MIT | 2026-12-03 |
| 🟡 consider | **[OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO)** | Open Source API and interchange format for editorial timeline information. | 2,143 | Apache-2.0 | 2026-12-03 |
| 🟡 consider | **[motion-graphics](https://github.com/Barty-Bart/motion-graphics)** | Motion-graphics skills for Claude Code and Codex. | 1,716 | NOASSERTION | 2026-10-13 |
| 🟡 consider | **[ghost-editor](https://github.com/kurbaitaev/ghost-editor)** | Open-source AI video editor for Claude Code. Raw talking-head take in, finished reel out. 19 st | 1,170 | MIT | 2026-12-01 |
| 🟡 consider | **[claude-motion-design](https://github.com/howseen-ai/claude-motion-design)** | A Claude Code skill to make motion design videos in pure code: HTML + Playwright + ffmpeg. No A | 935 | MIT | 2026-10-04 |
| 🟡 consider | **[AI Video Factory](https://github.com/ersinkoc/AI-Video-Factory)** | Topic to finished, narrated 1080p YouTube episode: Claude/ACP agents write the script and shot plan and draw vector art, Remotion renders, and the run also emits .srt, title/description/chapters/tags, a 1280x720 thumbnail and a 1080x1920 Short | 853 | MIT | 2026-11-29 |
| 🟡 consider | **[claude-shorts](https://github.com/AgriciDaniel/claude-shorts)** | Interactive longform-to-shortform video creator — Claude Code skill with Remotion-rendered anim | 732 | MIT | 2026-07-11 |
| 🟡 consider | **[openreality](https://github.com/reality-opened/openreality)** | Open Reality: phone video -> persistent, AI-queryable 3D scene with measurement, path planning and robot-data export, exposed as 42 MCP tools (plus an offline simulator that fakes the whole workflow with fixture data) | 702 | BSD-2-Clause | 2026-11-18 |
| 🟡 consider | **[make-the-film](https://github.com/jamesdimachkie/make-the-film)** | Agent-skill (pure prompt, no code) that teaches a coding agent a five-step method for making a short film or motion piece end to end from a one-line brief: find what happens, proof the biggest doubt, build a workprint with synced sound, look/name/change, deliver what you saw | 669 | Apache-2.0 | 2026-12-06 |
| 🟡 consider | **[take-one](https://github.com/talsiach/take-one)** | Claude Code skill that makes launch videos, ads and music videos from one line: idea, script, v | 533 | MIT | 2026-11-24 |
| 🟡 consider | **[Gaussian-Splat-Lite](https://github.com/WilliamLiu-1997/Gaussian-Splat-Lite)** | 3D Gaussian Splatting renderer for Three.js with WebGPU/WebGL2, PLY/SPZ loading and LOD streaming for SOG/RAD/LCC2, plus a Node CLI that converts PLY/SPZ into multi-LOD streamable scenes | 523 | Apache-2.0 | 2026-12-07 |
| 🟡 consider | **[Claude Blender Skills](https://github.com/mromidev/claude-blender-skills)** | MIT pack of 3 Blender film-production workflows (night FPV drone shot, forest scene, snowy-night short) with real Blender-Python scripts and a 127.0.0.1:9876 bridge an LLM drives | 315 | MIT | 2026-10-25 |
| 🟡 consider | **[rVPN](https://github.com/PDG-Global/rVPN-core)** | Stealth VPN protocol in Rust: TLS 1.3 + WebSocket transport, X3DH + Double Ratchet, pooled multiplexing, decoy website behind the endpoint | 296 | NOASSERTION | 2026-12-06 |
| 🟡 consider | **[Codevember 2026](https://github.com/acher249/codevember-2026)** | One word, one interactive 3D scene per day through November: 23 scenes so far (fold, shatter, melt, tangle, moss, orrery, hollow, tesseract, membrane, caustic, rust, feather, labyrinth, tension, mirage, spore, kelp, pendulum, erosion, cocoon, bolt, echo, magma) in Next.js + three.js/React Three Fiber on WebGPU, with a WebGL fallback | 203 | MIT | 2026-12-01 |
| 🟡 consider | **[Construct](https://github.com/rtmandreyev/construct)** | Agent tool that turns a described or photographed thing into one exact, editable 3D description - named parts at real sizes, working joints, every measurement labelled verified/measured/inferred - then renders it as a self-contained holographic web page ('Measured Light'), glTF for Blender/Godot/Unity, CAD or print, and composes several constructs into a world. | 196 | Apache-2.0 | 2026-11-24 |
| 🟡 consider | **[claude-eyes](https://github.com/moritzkremb/claude-eyes)** | Let coding agents watch videos: index once, then skim, search, zoom, and measure editing style. | 180 | MIT | 2026-10-16 |
| 🟡 consider | **[gameanything](https://github.com/aetherlabsai/gameanything)** | Agent-driven pipeline that turns a folder of photos, a novel or a film into a playable mod for games you own (Minecraft, Cities: Skylines, Stardew Valley, Valheim, ...): ingest -> perceive -> design -> build -> playtest -> fix, with a local web UI and a privacy ledger | 145 | Apache-2.0 | 2026-12-06 |
| 🟡 consider | **[motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills)** | Showreel-grade motion graphics from code, with an original soundtrack for every video. An Agent | 88 | NOASSERTION | 2026-09-30 |
| 🟡 consider | **[Masque Config Generator](https://github.com/DarknessShade/Masque-Generator)** | One-page generator for Xray WARP-over-MASQUE configs (P-256 keys) | 79 | MIT | 2026-12-07 |
| 🟡 consider | **IPv6 dokodemo-door panel tunnel** | Technique forwarded by Ahmad (credit: Pouya): users hit the Iran box on :8000, 3x-ui dokodemo-door forwards raw TCP over IPv6 to the abroad node's vmess inbound on :8000, Marzban host points at the Iran IPv4 so the node IP never reaches users. | — |  |  |
| 👀 watch | **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Local voice cloning and dubbing (ElevenLabs alternative) | 124,183 | AGPL-3.0 | 2026-12-06 |
| 👀 watch | **[three.js](https://github.com/mrdoob/three.js)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 120,541 | MIT | 2026-12-06 |
| 👀 watch | **[playwright](https://github.com/microsoft/playwright)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 101,979 | Apache-2.0 | 2026-12-06 |
| 👀 watch | **[commander.js](https://github.com/tj/commander.js)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 28,471 | MIT | 2026-12-04 |
| 👀 watch | **[codemirror](https://github.com/codemirror/codemirror)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 27,174 | MIT | 2026-04-16 |
| 👀 watch | **[whisperX](https://github.com/m-bain/whisperX)** | WhisperX:  Automatic Speech Recognition with Word-level Timestamps (& Diarization) | 26,559 | BSD-2-Clause | 2026-11-21 |
| 👀 watch | **[ajv](https://github.com/ajv-validator/ajv)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 14,897 | MIT | 2026-09-06 |
| 👀 watch | **[typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 13,882 | NOASSERTION | 2026-11-30 |
| 👀 watch | **[AgentPilot](https://github.com/HKUDS/AgentPilot)** | 9B strategy model that picks the next move for a bigger agent, plus a skill workspace and an RSI benchmark arena | 8,147 | MIT | 2026-11-12 |
| 👀 watch | **[body-parser](https://github.com/expressjs/body-parser)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 5,506 | MIT | 2026-12-04 |
| 👀 watch | **[colors.js](https://github.com/marak/colors.js)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 5,159 | NOASSERTION | 2026-10-21 |
| 👀 watch | **[RGB MoCap](https://github.com/toyxyz/toyxyz_RGBMocap)** | Native Windows app that turns an ordinary video into 3D human motion capture: ExMR / FlowHMR / GVHMR models, contact correction, humanoid retargeting, FBX/VMD export, streaming to Blender and Unreal MetaHuman; experimental Linux AppImage and macOS branch | 4,823 | NOASSERTION | 2026-12-05 |
| 👀 watch | **[openset-llm](https://github.com/opensetlabs/openset-llm)** | CPU-only inference engine (kernels + runtime patches on PrismML's llama.cpp fork) that runs the 27B ternary Bonsai-2-27B in ~7 GB of RAM, OpenAI-compatible server; claims 17-20 tok/s on 8 vCPU AVX-512 | 3,548 | MIT | 2026-12-04 |
| 👀 watch | **[motion-skills](https://github.com/iart-ai/motion-skills)** | 56 open-source skills that teach your AI coding agent to make motion graphics, animation & vide | 2,724 | MIT | 2026-11-18 |
| 👀 watch | **[Helios](https://github.com/PKU-YuanGroup/Helios)** | 14B real-time long-video generation model: minute-scale clips at 19.5 FPS on a SINGLE H100, without KV-cache/causal-masking/sparse-attention tricks; group offloading drops VRAM to ~6 GB, multi-GPU context parallelism supported | 2,295 | Apache-2.0 | 2026-11-01 |
| 👀 watch | **[react-three-rapier](https://github.com/pmndrs/react-three-rapier)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 2,110 | MIT | 2026-10-12 |
| 👀 watch | **[StableGen](https://github.com/sakalond/stablegen)** | Blender add-on: prompt to textured, rigged 3D character (TRELLIS.2 + SkinTokens + Marigold) | 1,805 | GPL-3.0 | 2026-11-04 |
| 👀 watch | **[Weight-Space Programming](https://github.com/RikiyaT/lm_understand-logs)** | MIT CSAIL experiment: an LLM edits another model's raw weights to fix reasoning loops | 1,332 | NOASSERTION | 2026-10-29 |
| 👀 watch | **[InferSSD](https://github.com/wici-ai/inferssd)** | Streams MoE experts from SSD so models far larger than RAM/VRAM run on ordinary machines. Built on llama.cpp, standard GGUF, browser chat + OpenAI-compatible API. Runs DeepSeek-V4.1-Flash-1017 (763B total), Muse-Spark-Open (816B), Qwen3.6-35B-A3B, Gemma4 E4B. | 1,220 | Apache-2.0 | 2026-12-07 |
| 👀 watch | **[proxy-agents](https://github.com/tootallnate/proxy-agents)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 1,175 | none | 2026-11-17 |
| 👀 watch | **[claude-motion](https://github.com/whaleyxbt/claude-motion)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 1,121 | MIT | 2026-11-08 |
| 👀 watch | **[ultra-water](https://github.com/humpalumps/ultra-water)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 701 | MIT | 2026-11-02 |
| 👀 watch | **[node-server](https://github.com/honojs/node-server)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 695 | MIT | 2026-11-20 |
| 👀 watch | **[MiniMax H3 integrations](https://github.com/MiniMax-AI/awesome-minimax-h3-integration)** | Community index for MiniMax H3, a video model that generates up to 15 s clips at up to 2K with NATIVE stereo audio. Two variants: FL2VA (0-2 keyframe images) and Ref2VA (up to 9 images, 3 clips of 2-15 s, 3 audio clips, 12 files total). Lists checkpoints down to NF4 that run from 8 GB VRAM via DiffSynth-Studio, plus Apple-Silicon engines (h3.c, Draw Things, mlx-serve). | 621 | none | 2026-11-12 |
| 👀 watch | **[visionary](https://github.com/Visionary-Laboratory/visionary)** | Web-native 3D Gaussian Splatting (3DGS/4DGS/neural-avatar) viewer built on WebGPU + onnxruntime-web, Apache-2.0, from OpenXLab (paper arXiv 2512.08478). Real code, not a landing page: 53/53 vitest tests pass, npm install = 74 packages in 6 s, and the app boots on this box - '[WebGPU] initialized. format=rgba8unorm, sharedWithORT=true', render loop started, FPS 56-60. BUT it cannot render here: plain headless Chrome answers navigator.gpu.requestAdapter() = null, and only with --enable-unsafe-webgpu does it get a software adapter (google/swiftshader); with a standard 3DGS PLY I generated (8,000 gaussians, knot8k.ply) the loader reports 'Model added: knot8k.ply (8,000 points, ply)' and auto-frames the camera (radius 2.05), yet the canvas reads back 0 of 1,152,000 non-black pixels and the console logs 'device lost: Device was destroyed'. The repo's own README explains it: Ubuntu is 'currently not supported' (Chrome WebGPU fp16 bug breaks their fp16 ONNX pipeline) and a discrete NVIDIA/AMD GPU on Windows 10/11 is 'strongly recommended'; example models are Google-Drive folders, so the app opens empty until you supply 3DGS PLY / ONNX assets. Reel hygiene: gitfinds.si reel (26.5 s, 1080x1920, 17 likes / 4 comments, 2026-12-02) is 13 README-scroll frames with kinetic captions - the 'avatar render' is the README's embedded video, never the app running - and its overlay repo path 'OpenVisionary/visionary' is a 404; the real repo is Visionary-Laboratory/visionary (533 stars, 36 forks, last push 2026-10-15). Verdict watch, not use: it is a viewer for assets we do not have, and the GPU rig is the gate. When the rig lands, this is the cheapest way to put a splat scene in front of a browser with ONNX post-processing and no cloud node. | 535 | Apache-2.0 | 2026-10-15 |
| 👀 watch | **[bytes.js](https://github.com/visionmedia/bytes.js)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 475 | MIT | 2024-07-05 |
| 👀 watch | **[xiryn](https://github.com/souravberaakaspeed/xiryn)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 447 | MIT | 2026-11-02 |
| 👀 watch | **[mundo](https://github.com/Luo-Yihang/Mundo)** | Customizable world model: context views -> editable scene program (objects + physical properties, reconstructed by a Codex/Claude agent) -> MuJoCo simulation -> proxy frames that condition a MiniMax-H3 video DiT render | 415 | Apache-2.0 | 2026-12-06 |
| 👀 watch | **[accepts](https://github.com/jshttp/accepts)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 267 | MIT | 2026-04-02 |
| 👀 watch | **[content-disposition](https://github.com/jshttp/content-disposition)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 251 | MIT | 2026-11-18 |
| 👀 watch | **[brace-expansion](https://github.com/juliangruber/brace-expansion)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 250 | NOASSERTION | 2026-12-06 |
| 👀 watch | **[ajv-formats](https://github.com/ajv-validator/ajv-formats)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 230 | MIT | 2024-08-18 |
| 👀 watch | **[node-cookie-signature](https://github.com/visionmedia/node-cookie-signature)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 197 | MIT | 2025-04-30 |
| 👀 watch | **[H3-Tiny](https://github.com/fuyi25/minimax-h3-tiny)** | Structured pruning of MiniMax-H3 (33B -> 17B -> 14B) for JOINT video+audio generation from text and reference images: 17B pruned with NO training (low-rank folding of 13B parameters + 8 of 50 blocks removed), a 14B built by narrowing feed-forward and recovering with distillation, plus INT8 ComfyUI single-file checkpoints | 196 | Apache-2.0 | 2026-11-24 |
| 👀 watch | **[BlendCap](https://github.com/Arcomade/BlendCap)** | Blender 4.2+ performance-capture add-on: body, hands/fingers and face from one ordinary video, retargeted onto a rig with foot locking/grounding, FK->IK, offline after install (paid build; GPL source repo) | 174 | GPL-3.0 | 2026-12-05 |
| 👀 watch | **[content-type](https://github.com/jshttp/content-type)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 149 | MIT | 2026-11-23 |
| 👀 watch | **[balanced-match](https://github.com/juliangruber/balanced-match)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 135 | NOASSERTION | 2026-12-05 |
| 👀 watch | **[cad-cae-copilot](https://github.com/armpro24-blip/cad-cae-copilot)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 107 | MIT | 2026-12-02 |
| 👀 watch | **[buffer-crc32](https://github.com/brianloveswords/buffer-crc32)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 101 | MIT | 2024-02-06 |
| 👀 watch | **[Latent Library](https://github.com/erroralex/Latent-Library)** | Local-first desktop asset manager for AI image generations: ComfyUI/A1111 metadata parsing, SQLite FTS search, duplicate detection, offline WD14 ONNX auto-tagging (Java 21 + Spring Boot 3.3 + Vue3/Electron) | 96 | NOASSERTION | 2026-08-24 |
| 👀 watch | **[call-bind-apply-helpers](https://github.com/ljharb/call-bind-apply-helpers)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 9 | MIT | 2025-02-12 |
| 👀 watch | **[call-bound](https://github.com/ljharb/call-bound)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 8 | MIT | 2025-03-03 |
| 👀 watch | **[lowire](https://github.com/pavelfeldman/lowire)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | 1 | Apache-2.0 | 2026-01-20 |
| 👀 watch | **[Avatar Creator (AVC Suite)](https://www.avcsuite.com/)** | Commercial Blender add-on: build / wrap / sync characters, convert AI meshes and retarget to MetaHuman or Genesis 9 | — | Commercial | 2026-10-14 |
| 👀 watch | **[openclaw-colab-provisioner](https://github.com/konradsoares/openclaw-colab-provisioner)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | — | MIT | 2026-11-05 |
| 👀 watch | **[openclaw-smart-router](https://github.com/konradsoares/openclaw-smart-router)** | forwarded by Ahmad, captured from the download backlog; metadata only, not evaluated yet | — | MIT | 2026-11-06 |
| 👀 watch | **[SCRAPSODY](https://store.steampowered.com/app/5562400/SCRAPSODY/)** | Post-apocalyptic pixel roguelite where the world sim is the hook: fire spreads, sand pours, water floods, gas drifts, buildings lose support and fall | — | — | — |
| 🅿️ park | **[OpenCut](https://github.com/OpenCut-app/OpenCut)** | Browser timeline video editor (CapCut alternative) | 99,998 | MIT | 2026-09-24 |
| 🅿️ park | **[Plane](https://github.com/makeplane/plane)** | Self-hosted Jira/Linear alternative | 63,832 | AGPL-3.0 | 2026-12-03 |
| 🅿️ park | **[Chatwoot](https://github.com/chatwoot/chatwoot)** | Self-hosted Intercom alternative | 41,107 | NOASSERTION | 2026-12-07 |
| 🅿️ park | **[lottie-web](https://github.com/airbnb/lottie-web)** | Render After Effects animations natively on Web, Android and iOS, and React Native. http://airb | 32,835 | MIT | 2025-09-01 |
| 🅿️ park | **[Cap](https://github.com/CapSoftware/Cap)** | Open-source Loom alternative for screen recording | 26,035 | NOASSERTION | 2026-12-07 |
| 🅿️ park | **[tiny11builder](https://github.com/ntdevlabs/tiny11builder)** | WinUI/PowerShell builder that takes an official Windows 11 ISO and produces a debloated image (no Edge UWP, no TPM/Secure Boot checks, ~8 GB install), used for the 'tiny11' images | 22,840 | none | 2026-10-30 |
| 🅿️ park | **[Dyad](https://github.com/dyad-sh/dyad)** | Local Lovable-style app builder | 22,536 | NOASSERTION | 2026-12-05 |
| 🅿️ park | **[editly](https://github.com/mifi/editly)** | Slick, declarative command line video editing & API | 5,674 | MIT | 2025-05-12 |
| 🅿️ park | **[davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp)** | MCP server integration for DaVinci Resolve Studio | 4,630 | MIT | 2026-12-07 |
| 🅿️ park | **[MotionClone](https://github.com/LPengYang/MotionClone)** | [ICLR 2025] Official implementation of MotionClone: Training-Free Motion Cloning for Controllab | 690 | none | 2025-06-17 |
| 🅿️ park | **[yap-studio](https://github.com/cathrynlavery/yap-studio)** | The video editor you never have to learn. An agent in Claude Code edits your videos on your Mac | 88 | Apache-2.0 | 2026-12-04 |
| 🅿️ park | **[uncut](https://github.com/blazejkustra/uncut)** | Open-source AI video editor for macOS: your Claude Code or Codex edits on a real timeline | 37 | MIT | 2026-12-06 |
| 🅿️ park | **[TWP-CF](https://github.com/MHDLabs/TWP-CF)** | Telegram web proxy on Cloudflare Workers (MTProto over websocket) | 23 | GPL-3.0 | 2026-11-24 |
| 🅿️ park | **Muse-Glimmer-30B** | Apache-2.0 27.85B MoE GGUF, Q4_K_M 16.76 GB | — | — | — |
| 🅿️ park | **[Cinemap](https://github.com/cinemap.video (TapNow))** | 3D previs from text: build an editable set, keyframe props/actors, phone-as-camera via QR, then hand the clip to Seedance 2.5 as a camera reference | — | None | None |
| 🅿️ park | **[ClipUtils](https://github.com/cliputils.com)** | 32 browser tools: trim/compress/convert, remove music keeping the voice, auto subtitles, video translation/dubbing, TTS, HEIC/WebP conversion, background removal | — | None | None |
| 🅿️ park | **[Byse](https://byse.sx)** | Video/file host with an embed player and a REST API (12 groups, 29 endpoints); the rebrand of FileMoon/Playtube, paying uploaders per paid impression | — | — | — |
| 🅿️ park | **[ElevenLabs](https://elevenlabs.io/pricing)** | Text-to-speech and voice cloning; the voiceover step in the same carousel | — | — | — |
| ⏭️ skip | **[whisper](https://github.com/openai/whisper)** | Robust Speech Recognition via Large-Scale Weak Supervision | 114,369 | MIT | 2026-08-31 |
| ⏭️ skip | **[AppFlowy](https://github.com/AppFlowy-IO/AppFlowy)** | Self-hosted Notion alternative | 80,074 | AGPL-3.0 | 2026-12-07 |
| ⏭️ skip | **[TwinDesk](https://github.com/inukaasith/twindesk)** | Share mouse, keyboard, files and clipboard across machines (KVM) | 5,862 | GPL-3.0 | 2026-12-07 |
| ⏭️ skip | **[awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills)** | Open-source skills and toolkits that let Claude Code, Codex and other coding agents make video. | 3,489 | NOASSERTION | 2026-12-06 |
| ⏭️ skip | **[FloMorphic getting-started](https://github.com/FloMorphic/getting-started)** | Low-code graph platform for agent pipelines, MCP + RAG + human oversight | 13 | Apache-2.0 | 2026-11-22 |
| ⏭️ skip | **[tree-of-neuron](https://github.com/fermow/tree-of-neuron)** | Interactive 47-milestone history of neuroscience | 4 | none | 2026-10-15 |
| ⏭️ skip | **[VidRush](https://vidrush.ai/pricing)** | AI long-form video factory: research, script, voiceover, licensed stock footage and edit from one brief | — | — | — |
| ⚰️ dead | **OpenSEO (claim)** | Supposed free Semrush alternative from the same carousel | — | — | — |
| ⚰️ dead | **OpenWhispr (claim)** | Supposed open-source Wispr Flow dictation app | — | — | — |

## How this stays current

```bash
python3 tools/verify.py          # refresh stars/licence/last-push, rewrite this file
python3 tools/verify.py --push   # same, then commit and push if anything moved
```

A cron job runs that every morning, so the table is never more than a day old and this file
never has to live in an agent's context to stay true.

## Adding an entry

Append an object to `data/tools.json`:

```json
{"name": "…", "repo": "owner/name", "what": "one line", "verdict": "park",
 "why": "why it does or does not change what we do", "date": "2026-11-04",
 "tags": ["video", "gpu"]}
```

`repo` may be omitted for things that are not on GitHub (a model on Hugging Face, a claim from a
reel). `why` is the part that matters: the verdict without a reason rots into folklore.
