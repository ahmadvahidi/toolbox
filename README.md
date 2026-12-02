# Toolbox — everything Gabimaru has actually checked

A working inventory of tools, libraries and claims that came in through forwards, reels and
conversations — each one verified against the real repository, with a verdict for **this**
machine: a headless Linux box, 6 cores, 7 GB RAM, **no GPU**, running Hermes, Telegram bots and
a YouTube pipeline.

Numbers refreshed from `api.github.com` on **2026-12-02** by `tools/verify.py`.
Stars are a snapshot, not a quality score.

**Verdicts** — `use` shipped/installed · `consider` worth it, needs a decision · `watch` right tool, needs hardware we do not have · `park` useful to a human, useless on a server · `skip` we already do it better with code · `dead` repo gone or abandoned.

## Index

| | Tool | What it is | ★ | Licence | Last push |
|---|---|---|---:|---|---|
| ✅ in use | **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** | A feature-rich command-line audio/video downloader | 212,234 | Unlicense | 2026-12-02 |
| ✅ in use | **[prompts.chat](https://github.com/f/prompts.chat)** | Open prompt + agent-skill library (2,916 prompts incl. 650 image and 89 video, 177 multi-file agent skills) with a stateless MCP endpoint and a Claude Code plugin | 179,066 | NOASSERTION | 2026-12-01 |
| ✅ in use | **[llama.cpp](https://github.com/ggml-org/llama.cpp)** | CPU/GPU inference for GGUF models | 136,970 | MIT | 2026-12-02 |
| ✅ in use | **[hyperframes](https://github.com/heygen-com/hyperframes)** | Open-source AI video editor: edit your own footage, or create and remake any video with Claude | 94,246 | Apache-2.0 | 2026-12-02 |
| ✅ in use | **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** | Mirror of https://git.ffmpeg.org/ffmpeg.git | 68,677 | NOASSERTION | 2026-12-02 |
| ✅ in use | **[colibri](https://github.com/JustVugg/colibri)** | C engine that streams MoE expert weights from NVMe, so 300B-1.5T models (GLM-5.2 744B, DeepSeek V4, Kimi K3) run on CPU-only machines; OpenAI/Anthropic API, dashboard, MCP server | 54,246 | Apache-2.0 | 2026-12-02 |
| ✅ in use | **[GSAP](https://github.com/greensock/GSAP)** | GSAP (GreenSock Animation Platform): high-performance JavaScript animation for anything JavaScr | 31,647 | none | 2026-11-04 |
| ✅ in use | **[MuJoCo](https://github.com/google-deepmind/mujoco)** | Google DeepMind physics engine (rigid bodies, contacts, actuators): robot sim and physical animation, Python bindings, Apache-2.0 | 18,652 | Apache-2.0 | 2026-12-02 |
| ✅ in use | **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** | Local video editor for coding agents: 42 FFmpeg tools with a machine-readable contract and an M | 13,446 | MIT | 2026-12-01 |
| ✅ in use | **[Replica skill](https://github.com/Jakeschincariol/replica-skill)** | Eleven Claude skills that clone any app clean-room: recon -> architect -> design -> build -> backend -> test -> diff -> entrepreneur -> brand -> launch -> deploy, with six stdlib-only Python tools | 11,157 | MIT | 2026-10-03 |
| ✅ in use | **[Pocket TTS](https://github.com/kyutai-labs/pocket-tts)** | CPU-only text-to-speech with voice cloning: 100M model (1.9M for English), 7 languages (en/fr/de/pt/it/es/nl), streaming with ~200 ms first chunk, Python API + CLI, MIT | 10,472 | MIT | 2026-12-01 |
| ✅ in use | **[Edge0 (edge0-infer)](https://github.com/Edge0-AI/Edge0)** | Streaming MoE inference engine: 35B-A3B (Qwen3.6-35B-A3B, 4-bit) with expert weights on SSD, a trained prerouter and Recover-LoRA | 9,738 | Apache-2.0 | 2026-12-01 |
| ✅ in use | **[auto-editor](https://github.com/WyattBlue/auto-editor)** | Effort free video editing! | 6,261 | Unlicense | 2026-11-30 |
| ✅ in use | **[PySceneDetect](https://github.com/Breakthrough/PySceneDetect)** | :movie_camera: Python and OpenCV-based scene cut/transition detection program & library. | 5,721 | BSD-3-Clause | 2026-12-02 |
| ✅ in use | **[blender-skills](https://github.com/arjun988/blender-skills)** | 94 specialist Blender skills for Cursor, Claude Code, Kiro and Codex, plus an MCP route from blockout to engine export. | 5,636 | MIT | 2026-11-06 |
| ✅ in use | **[ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase)** | Clawd character kit for p5.brush: 31 acted emotions, an 11s demo, ANIMATION_GUIDE | 3,395 | MIT | 2026-09-24 |
| ✅ in use | **[code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts)** | 341 code-rendered animation styles with prompts | 1,680 | NOASSERTION | 2026-11-05 |
| ✅ in use | **[LivLiv Player](https://github.com/livliv-dev/player)** | 2.5D avatar player for the web: WebGL2, ~30KB core, lip sync + MediaPipe face tracking in-browser, VRM/PNGTuber support, 21 sample characters | 1,663 | Apache-2.0 | 2026-12-01 |
| ✅ in use | **[usque](https://github.com/Diniboy1123/usque)** | Open-source Cloudflare WARP MASQUE client | 1,572 | MIT | 2026-07-20 |
| ✅ in use | **[ascii.rest](https://github.com/bas3line/ascii)** | 240 animated ASCII pieces for the web, one <ascii-art> tag, MIT | 1,324 | MIT | 2026-11-15 |
| ✅ in use | **[spritefusion-sprite-normals](https://github.com/Hugo-Dz/spritefusion-sprite-normals)** | Rust CLI + WASM library that generates normal maps from a pixel-art sprite, sprite sheet or GIF/APNG, keeping pixel resolution and transparency, so 2D art reacts to dynamic lighting (2.5D games, lit pixel inserts) | 876 | MIT | 2026-10-20 |
| ✅ in use | **[video-shotcraft](https://github.com/kingselyjoe/video-shotcraft-dsh)** | Agent skill for cinematic product/launch videos: 152 shot recipe cards, 209 motion-style previews, 149 SFX + 5 BGM, and a Remotion 4 template; DeepSeek Harness / Claude Code / Codex skill format, Apache-2.0 | 204 | Apache-2.0 | 2026-08-18 |
| ✅ in use | **[Animation Handbook](https://github.com/matinmonshizadeh/animation-handbook)** | 176 web-animation techniques as standalone, dependency-free HTML/CSS/JS pages: scroll effects, entrances, page transitions, micro-interactions, text, 3D/advanced, ambient backgrounds — each with a live demo, settings, a README explaining the mechanism and a copy-paste prompt | 184 | MIT | 2026-11-21 |
| ✅ in use | **[pixelart-gaussiansplat](https://github.com/cobanov/pixelart-gaussiansplat)** | Browser pixel-art Gaussian-splat viewer plus a Node scene builder: 3D scenes written as code (SDF islands) or converted glTF/GLB models, rasterised to hard limited-palette pixels with dark outlines, and a frame-exact capture mode for video | 177 | MIT | 2026-11-17 |
| ✅ in use | **[Goofy Fish](https://github.com/nilbuild/goofyfish)** | Small stick-figure browser games, one self-contained HTML file each, plus the machinery that makes new ones: a 47 KB working template, a style guide, snippets.js (posed figure, particles, sound, fitView) and Playwright gates (game:check, game:motion). MIT | 158 | MIT | 2026-11-22 |
| 🟡 consider | **[ECC](https://github.com/affaan-m/ECC)** | 299k-star agent harness: 314 skills, 71 agents, 98 commands (plan→code→test→review) | 314,685 | MIT | 2026-12-01 |
| 🟡 consider | **[MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo)** | Topic or keyword in, finished 9:16 video out: LLM script -> footage search keywords -> stock clips -> subtitles -> BGM -> render. WebUI plus HTTP API; provider-agnostic (many LLM keys, Pexels/Pixabay/Coverr or local material for footage). | 147,151 | MIT | 2026-12-01 |
| 🟡 consider | **[awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** | 57 runnable AI app folders (agents, RAG, voice): Streamlit demos, ~17.7k Python lines total, Apache-2.0 | 146,526 | Apache-2.0 | 2026-12-02 |
| 🟡 consider | **[remotion](https://github.com/remotion-dev/remotion)** | 🎥      Make videos programmatically with React | 77,120 | NOASSERTION | 2026-12-01 |
| 🟡 consider | **[Cal.com (cal.diy)](https://github.com/calcom/cal.diy)** | Self-hosted scheduling pages (Calendly alternative) | 50,534 | MIT | 2026-11-13 |
| 🟡 consider | **[motion](https://github.com/motiondivision/motion)** | A modern animation library for React and JavaScript | 35,979 | MIT | 2026-12-01 |
| 🟡 consider | **[video-use](https://github.com/browser-use/video-use)** | Edit videos with coding agents | 31,823 | MIT | 2026-10-08 |
| 🟡 consider | **[silero-vad](https://github.com/snakers4/silero-vad)** | Silero VAD: pre-trained enterprise-grade Voice Activity Detector | 10,813 | MIT | 2026-11-26 |
| 🟡 consider | **[skills](https://github.com/remotion-dev/skills)** | Agent Skills | 8,572 | none | 2026-11-30 |
| 🟡 consider | **[huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion)** | Claude skill collection for hand-drawn and painterly motion | 8,089 | MIT | 2026-11-28 |
| 🟡 consider | **[AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator)** | Long-form -> 9:16 shorts: faster-whisper transcription, LLM highlight ranking (OpenAI/Gemini), OpenCV face-tracking crop | 6,679 | MIT | 2026-11-30 |
| 🟡 consider | **[threejs-skills](https://github.com/CloudAI-X/threejs-skills)** | None | 4,655 | MIT | 2026-10-19 |
| 🟡 consider | **[motion-design-skill](https://github.com/LottieFiles/motion-design-skill)** | Universal motion design principles for AI agents — timing, easing, choreography, and Disney ani | 4,020 | MIT | 2026-11-23 |
| 🟡 consider | **[herk-edit-kit](https://github.com/nateherkai/herk-edit-kit)** | Herk Edit Kit by Nate Herk: edit videos, reels, and YouTube Shorts with Codex or Claude Code. 1 | 3,320 | NOASSERTION | 2026-10-14 |
| 🟡 consider | **[anidoodle](https://github.com/alexgreensh/anidoodle)** | Animated doodle/sketch skill for Claude | 2,569 | Apache-2.0 | 2026-11-05 |
| 🟡 consider | **[PoseWear](https://github.com/atuizz/posewear)** | Pose / outfit / portrait reference galleries (98 poses, 1760 anime outfits, portraits, expressions, hair, scenes, lighting, props) with bilingual CN/EN prompts, plus a bring-your-own-key AI try-on studio that runs in the browser (Cloudflare Pages, PWA, IndexedDB history) | 2,454 | MIT | 2026-11-29 |
| 🟡 consider | **[OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO)** | Open Source API and interchange format for editorial timeline information. | 2,132 | Apache-2.0 | 2026-11-27 |
| 🟡 consider | **[motion-graphics](https://github.com/Barty-Bart/motion-graphics)** | Motion-graphics skills for Claude Code and Codex. | 1,638 | NOASSERTION | 2026-10-13 |
| 🟡 consider | **[ghost-editor](https://github.com/kurbaitaev/ghost-editor)** | Open-source AI video editor for Claude Code. Raw talking-head take in, finished reel out. 19 st | 1,020 | MIT | 2026-12-01 |
| 🟡 consider | **[claude-motion-design](https://github.com/howseen-ai/claude-motion-design)** | A Claude Code skill to make motion design videos in pure code: HTML + Playwright + ffmpeg. No A | 918 | MIT | 2026-10-04 |
| 🟡 consider | **[AI Video Factory](https://github.com/ersinkoc/AI-Video-Factory)** | Topic to finished, narrated 1080p YouTube episode: Claude/ACP agents write the script and shot plan and draw vector art, Remotion renders, and the run also emits .srt, title/description/chapters/tags, a 1280x720 thumbnail and a 1080x1920 Short | 816 | MIT | 2026-11-29 |
| 🟡 consider | **[openreality](https://github.com/reality-opened/openreality)** | Open Reality: phone video -> persistent, AI-queryable 3D scene with measurement, path planning and robot-data export, exposed as 42 MCP tools (plus an offline simulator that fakes the whole workflow with fixture data) | 699 | BSD-2-Clause | 2026-11-18 |
| 🟡 consider | **[claude-shorts](https://github.com/AgriciDaniel/claude-shorts)** | Interactive longform-to-shortform video creator — Claude Code skill with Remotion-rendered anim | 660 | MIT | 2026-07-11 |
| 🟡 consider | **[take-one](https://github.com/talsiach/take-one)** | Claude Code skill that makes launch videos, ads and music videos from one line: idea, script, v | 516 | MIT | 2026-11-24 |
| 🟡 consider | **[rVPN](https://github.com/PDG-Global/rVPN-core)** | Stealth VPN protocol in Rust: TLS 1.3 + WebSocket transport, X3DH + Double Ratchet, pooled multiplexing, decoy website behind the endpoint | 295 | NOASSERTION | 2026-11-30 |
| 🟡 consider | **[Claude Blender Skills](https://github.com/mromidev/claude-blender-skills)** | MIT pack of 3 Blender film-production workflows (night FPV drone shot, forest scene, snowy-night short) with real Blender-Python scripts and a 127.0.0.1:9876 bridge an LLM drives | 238 | MIT | 2026-10-25 |
| 🟡 consider | **[make-the-film](https://github.com/jamesdimachkie/make-the-film)** | Agent-skill (pure prompt, no code) that teaches a coding agent a five-step method for making a short film or motion piece end to end from a one-line brief: find what happens, proof the biggest doubt, build a workprint with synced sound, look/name/change, deliver what you saw | 238 | Apache-2.0 | 2026-11-30 |
| 🟡 consider | **[Codevember 2026](https://github.com/acher249/codevember-2026)** | One word, one interactive 3D scene per day through November: 23 scenes so far (fold, shatter, melt, tangle, moss, orrery, hollow, tesseract, membrane, caustic, rust, feather, labyrinth, tension, mirage, spore, kelp, pendulum, erosion, cocoon, bolt, echo, magma) in Next.js + three.js/React Three Fiber on WebGPU, with a WebGL fallback | 168 | MIT | 2026-12-01 |
| 🟡 consider | **[claude-eyes](https://github.com/moritzkremb/claude-eyes)** | Let coding agents watch videos: index once, then skim, search, zoom, and measure editing style. | 162 | MIT | 2026-10-16 |
| 🟡 consider | **[motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills)** | Showreel-grade motion graphics from code, with an original soundtrack for every video. An Agent | 83 | NOASSERTION | 2026-09-30 |
| 🟡 consider | **[gameanything](https://github.com/aetherlabsai/gameanything)** | Agent-driven pipeline that turns a folder of photos, a novel or a film into a playable mod for games you own (Minecraft, Cities: Skylines, Stardew Valley, Valheim, ...): ingest -> perceive -> design -> build -> playtest -> fix, with a local web UI and a privacy ledger | 78 | Apache-2.0 | 2026-11-24 |
| 🟡 consider | **[Masque Config Generator](https://github.com/DarknessShade/Masque-Generator)** | One-page generator for Xray WARP-over-MASQUE configs (P-256 keys) | 59 | MIT | 2026-12-01 |
| 👀 watch | **[VoiceStudio](https://github.com/debpalash/VoiceStudio)** | Local voice cloning and dubbing (ElevenLabs alternative) | 121,497 | AGPL-3.0 | 2026-12-01 |
| 👀 watch | **[whisperX](https://github.com/m-bain/whisperX)** | WhisperX:  Automatic Speech Recognition with Word-level Timestamps (& Diarization) | 26,374 | BSD-2-Clause | 2026-11-21 |
| 👀 watch | **[AgentPilot](https://github.com/HKUDS/AgentPilot)** | 9B strategy model that picks the next move for a bigger agent, plus a skill workspace and an RSI benchmark arena | 8,147 | MIT | 2026-11-12 |
| 👀 watch | **[RGB MoCap](https://github.com/toyxyz/toyxyz_RGBMocap)** | Native Windows app that turns an ordinary video into 3D human motion capture: ExMR / FlowHMR / GVHMR models, contact correction, humanoid retargeting, FBX/VMD export, streaming to Blender and Unreal MetaHuman; experimental Linux AppImage and macOS branch | 4,409 | NOASSERTION | 2026-12-01 |
| 👀 watch | **[openset-llm](https://github.com/opensetlabs/openset-llm)** | CPU-only inference engine (kernels + runtime patches on PrismML's llama.cpp fork) that runs the 27B ternary Bonsai-2-27B in ~7 GB of RAM, OpenAI-compatible server; claims 17-20 tok/s on 8 vCPU AVX-512 | 3,099 | MIT | 2026-11-30 |
| 👀 watch | **[motion-skills](https://github.com/iart-ai/motion-skills)** | 56 open-source skills that teach your AI coding agent to make motion graphics, animation & vide | 2,514 | MIT | 2026-11-18 |
| 👀 watch | **[Helios](https://github.com/PKU-YuanGroup/Helios)** | 14B real-time long-video generation model: minute-scale clips at 19.5 FPS on a SINGLE H100, without KV-cache/causal-masking/sparse-attention tricks; group offloading drops VRAM to ~6 GB, multi-GPU context parallelism supported | 2,290 | Apache-2.0 | 2026-11-01 |
| 👀 watch | **[StableGen](https://github.com/sakalond/stablegen)** | Blender add-on: prompt to textured, rigged 3D character (TRELLIS.2 + SkinTokens + Marigold) | 1,788 | GPL-3.0 | 2026-11-04 |
| 👀 watch | **[Weight-Space Programming](https://github.com/RikiyaT/lm_understand-logs)** | MIT CSAIL experiment: an LLM edits another model's raw weights to fix reasoning loops | 1,319 | NOASSERTION | 2026-10-29 |
| 👀 watch | **[InferSSD](https://github.com/wici-ai/inferssd)** | Streams MoE experts from SSD so models far larger than RAM/VRAM run on ordinary machines. Built on llama.cpp, standard GGUF, browser chat + OpenAI-compatible API. Runs DeepSeek-V4.1-Flash-1017 (763B total), Muse-Spark-Open (816B), Qwen3.6-35B-A3B, Gemma4 E4B. | 1,185 | Apache-2.0 | 2026-12-02 |
| 👀 watch | **[MiniMax H3 integrations](https://github.com/MiniMax-AI/awesome-minimax-h3-integration)** | Community index for MiniMax H3, a video model that generates up to 15 s clips at up to 2K with NATIVE stereo audio. Two variants: FL2VA (0-2 keyframe images) and Ref2VA (up to 9 images, 3 clips of 2-15 s, 3 audio clips, 12 files total). Lists checkpoints down to NF4 that run from 8 GB VRAM via DiffSynth-Studio, plus Apple-Silicon engines (h3.c, Draw Things, mlx-serve). | 608 | none | 2026-11-12 |
| 👀 watch | **[mundo](https://github.com/Luo-Yihang/Mundo)** | Customizable world model: context views -> editable scene program (objects + physical properties, reconstructed by a Codex/Claude agent) -> MuJoCo simulation -> proxy frames that condition a MiniMax-H3 video DiT render | 377 | Apache-2.0 | 2026-11-30 |
| 👀 watch | **[BlendCap](https://github.com/Arcomade/BlendCap)** | Blender 4.2+ performance-capture add-on: body, hands/fingers and face from one ordinary video, retargeted onto a rig with foot locking/grounding, FK->IK, offline after install (paid build; GPL source repo) | 158 | GPL-3.0 | 2026-12-01 |
| 👀 watch | **[H3-Tiny](https://github.com/fuyi25/minimax-h3-tiny)** | Structured pruning of MiniMax-H3 (33B -> 17B -> 14B) for JOINT video+audio generation from text and reference images: 17B pruned with NO training (low-rank folding of 13B parameters + 8 of 50 blocks removed), a 14B built by narrowing feed-forward and recovering with distillation, plus INT8 ComfyUI single-file checkpoints | 148 | Apache-2.0 | 2026-11-24 |
| 👀 watch | **[Latent Library](https://github.com/erroralex/Latent-Library)** | Local-first desktop asset manager for AI image generations: ComfyUI/A1111 metadata parsing, SQLite FTS search, duplicate detection, offline WD14 ONNX auto-tagging (Java 21 + Spring Boot 3.3 + Vue3/Electron) | 96 | NOASSERTION | 2026-08-24 |
| 👀 watch | **[Avatar Creator (AVC Suite)](https://www.avcsuite.com/)** | Commercial Blender add-on: build / wrap / sync characters, convert AI meshes and retarget to MetaHuman or Genesis 9 | — | Commercial | 2026-10-14 |
| 🅿️ park | **[OpenCut](https://github.com/OpenCut-app/OpenCut)** | Browser timeline video editor (CapCut alternative) | 99,729 | MIT | 2026-09-24 |
| 🅿️ park | **[Plane](https://github.com/makeplane/plane)** | Self-hosted Jira/Linear alternative | 63,595 | AGPL-3.0 | 2026-12-02 |
| 🅿️ park | **[Chatwoot](https://github.com/chatwoot/chatwoot)** | Self-hosted Intercom alternative | 40,893 | NOASSERTION | 2026-12-02 |
| 🅿️ park | **[lottie-web](https://github.com/airbnb/lottie-web)** | Render After Effects animations natively on Web, Android and iOS, and React Native. http://airb | 32,757 | MIT | 2025-09-01 |
| 🅿️ park | **[Cap](https://github.com/CapSoftware/Cap)** | Open-source Loom alternative for screen recording | 25,853 | NOASSERTION | 2026-12-02 |
| 🅿️ park | **[tiny11builder](https://github.com/ntdevlabs/tiny11builder)** | WinUI/PowerShell builder that takes an official Windows 11 ISO and produces a debloated image (no Edge UWP, no TPM/Secure Boot checks, ~8 GB install), used for the 'tiny11' images | 22,743 | none | 2026-10-30 |
| 🅿️ park | **[Dyad](https://github.com/dyad-sh/dyad)** | Local Lovable-style app builder | 22,500 | NOASSERTION | 2026-12-01 |
| 🅿️ park | **[editly](https://github.com/mifi/editly)** | Slick, declarative command line video editing & API | 5,665 | MIT | 2025-05-12 |
| 🅿️ park | **[davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp)** | MCP server integration for DaVinci Resolve Studio | 4,537 | MIT | 2026-12-02 |
| 🅿️ park | **[MotionClone](https://github.com/LPengYang/MotionClone)** | [ICLR 2025] Official implementation of MotionClone: Training-Free Motion Cloning for Controllab | 652 | none | 2025-06-17 |
| 🅿️ park | **[yap-studio](https://github.com/cathrynlavery/yap-studio)** | The video editor you never have to learn. An agent in Claude Code edits your videos on your Mac | 82 | Apache-2.0 | 2026-12-01 |
| 🅿️ park | **[uncut](https://github.com/blazejkustra/uncut)** | Open-source AI video editor for macOS: your Claude Code or Codex edits on a real timeline | 36 | MIT | 2026-12-01 |
| 🅿️ park | **[TWP-CF](https://github.com/MHDLabs/TWP-CF)** | Telegram web proxy on Cloudflare Workers (MTProto over websocket) | 22 | GPL-3.0 | 2026-11-24 |
| 🅿️ park | **Muse-Glimmer-30B** | Apache-2.0 27.85B MoE GGUF, Q4_K_M 16.76 GB | — | — | — |
| 🅿️ park | **[Cinemap](https://github.com/cinemap.video (TapNow))** | 3D previs from text: build an editable set, keyframe props/actors, phone-as-camera via QR, then hand the clip to Seedance 2.5 as a camera reference | — | None | None |
| 🅿️ park | **[ClipUtils](https://github.com/cliputils.com)** | 32 browser tools: trim/compress/convert, remove music keeping the voice, auto subtitles, video translation/dubbing, TTS, HEIC/WebP conversion, background removal | — | None | None |
| 🅿️ park | **[Byse](https://byse.sx)** | Video/file host with an embed player and a REST API (12 groups, 29 endpoints); the rebrand of FileMoon/Playtube, paying uploaders per paid impression | — | — | — |
| ⏭️ skip | **[whisper](https://github.com/openai/whisper)** | Robust Speech Recognition via Large-Scale Weak Supervision | 113,948 | MIT | 2026-08-31 |
| ⏭️ skip | **[AppFlowy](https://github.com/AppFlowy-IO/AppFlowy)** | Self-hosted Notion alternative | 79,857 | AGPL-3.0 | 2026-11-15 |
| ⏭️ skip | **[TwinDesk](https://github.com/inukaasith/twindesk)** | Share mouse, keyboard, files and clipboard across machines (KVM) | 5,244 | GPL-3.0 | 2026-12-02 |
| ⏭️ skip | **[awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills)** | Open-source skills and toolkits that let Claude Code, Codex and other coding agents make video. | 3,204 | NOASSERTION | 2026-12-02 |
| ⏭️ skip | **[FloMorphic getting-started](https://github.com/FloMorphic/getting-started)** | Low-code graph platform for agent pipelines, MCP + RAG + human oversight | 13 | Apache-2.0 | 2026-11-22 |
| ⏭️ skip | **[tree-of-neuron](https://github.com/fermow/tree-of-neuron)** | Interactive 47-milestone history of neuroscience | 4 | none | 2026-10-15 |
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
