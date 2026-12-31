# QwenCloud Recent Model List

> Sources: [Model Marketplace](https://www.qwencloud.com/models), [model selection](https://docs.qwencloud.com/developer-guides/getting-started/model-selection), the domain catalogs in this directory, and the Token Plan sources listed below.
>
> Checked: 2026-11-19. This snapshot retains models or dated snapshots documented as released after 2025-09-01. Rolling aliases are included only when official release records or snapshot mappings establish a qualifying version. Token Plan matching is exact-string only.

## Defaults

| Domain | Default | Availability |
|---|---|---|
| Text | `qwen4-max` | PAYG + Token Plan Individual/Team |
| Vision, visual reasoning, and OCR fallback | `qwen4-max` | PAYG + Token Plan Individual/Team |
| Image generation and editing | `qwen-image-3.0-pro` | PAYG + Token Plan Individual/Team |
| Video text-to-video | `wan3.0-video` | PAYG + Token Plan Individual/Team |
| Video image-to-video | `happyhorse-1.1-i2v` | PAYG + Token Plan Individual/Team |
| Video reference-to-video | `happyhorse-1.1-r2v` | PAYG + Token Plan Individual/Team |
| Text-to-speech | `qwen-audio-3.0-tts-plus` | PAYG + Token Plan Individual/Team |

`qwen4-max`, released 2026-11-16, is the current production flagship and the cross-plan default. `qwen3.8-max` has mapped to `qwen3.8-max-0902` since 2026-09-05; the snapshot ID itself is not in the Token Plan exact allowlist.

## Text and general multimodal models

| Model ID | Current-source summary | Token Plan |
|---|---|---|
| `qwen4-max` | Current production flagship; text, image, and video understanding, deep reasoning, coding, agents, tools, and structured output | Individual + Team |
| `qwen4-35b-a3b` | Open-source Qwen4-series multimodal MoE model | No |
| `qwen3.8-max` | Previous production flagship; text, image, and video input; 1M context; reasoning and tool ecosystem | Individual + Team |
| `qwen3.8-max-0902` | Upgraded 2026-09-02 snapshot of Qwen3.8-Max | No |
| `qwen3.8-flash` | Current fast multimodal model with 1M context | Individual + Team |
| `qwen3.7-max` | Reasoning and text generation; the June snapshot adds vision | Individual + Team |
| `qwen3.7-max-preview` | Thinking-only, text-only preview mapped to the 2026-05-17 snapshot | No |
| `qwen3.7-plus` | General text and visual understanding | Individual + Team |
| `qwen3.7-flash` | Recent fast Qwen generation | No |
| `qwen3.6-plus` | Text and visual understanding | Team only |
| `qwen3.6-flash` | Text and visual understanding | Individual + Team |
| `qwen3.6-35b-a3b` | Open-source multimodal MoE model | No |
| `qwen3.6-27b` | Open-source dense multimodal model | No |
| `qwen3.5-plus` | Text, image, and video input | No |
| `qwen3.5-flash` | Fast Qwen3.5 multimodal model | No |
| `qwen3.5-397b-a17b` | Open-source native vision-language MoE model | No |
| `qwen3.5-122b-a10b` | Open-source multimodal MoE model | No |
| `qwen3.5-35b-a3b` | Open-source multimodal MoE model | No |
| `qwen3.5-27b` | Open-source dense multimodal model | No |

Recent dated snapshots explicitly named by the current APIs include `qwen3.5-plus-2026-02-15`, `qwen3.5-plus-2026-04-20`, `qwen3.5-flash-2026-02-23`, `qwen3.6-plus-2026-04-02`, `qwen3.6-flash-2026-04-16`, `qwen3.7-max-2026-05-17`, `qwen3.7-max-2026-05-20`, `qwen3.7-max-2026-06-08`, `qwen3.7-plus-2026-05-26`, and `qwen3.7-flash-2026-07-15`. These snapshot IDs are not Token Plan aliases unless they appear verbatim in the Token Plan allowlist.

`qwen3.8-27b` (2026-08-14) and `qwen3.8-2.4t-a95b` (2026-08-12) are PAYG-only open-source variants. The latter requires streaming and always-on thinking.

`qwen3.6-35b-a3b` and `qwen3.6-27b` were released on 2026-04-16 and 2026-04-22. `qwen3.5-397b-a17b` was released on 2026-02-16; `qwen3.5-122b-a10b`, `qwen3.5-35b-a3b`, and `qwen3.5-27b` followed on 2026-02-25.

`qwen3.5-plus`, its listed snapshots, and `qwen3.5-397b-a17b` retire on 2027-01-19.

### Decision models

| Model ID | Use | Token Plan |
|---|---|---|
| `decision-model-preview` | Structured classification, yes/no decisions, and scoring with probabilities and confidence | No |
| `decision-model` | Structured classification, yes/no decisions, and scoring from text, images, or business context, returning probabilities and confidence | No |

### Role-playing models

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen-flash-character` | Fast, lower-cost role-playing | No |

### Current third-party models

| Model IDs | Token Plan scope |
|---|---|
| `mindlab/macaron-v1.1-venti`, `mindlab/macaron-v1.1-coding-venti`, `mindlab/macaron-v1-tall` | No (Singapore PAYG only) |
| `deepseek-v4-pro`, `deepseek-v4-pro-0813`, `deepseek-v4-flash-0731`, `deepseek-v4.1-flash`, `deepseek-v4.1-flash-1017` | Individual + Team |
| `deepseek-v4.1-flash-1214` | No |
| `glm-5.3`, `glm-5.2` | Individual + Team |
| `glm-5.4` | No |
| `kimi-k2.7-code`, `kimi-k2.6`, `kimi-k2.5`, `glm-5.1`, `glm-5`, `MiniMax-M2.5` | Team only |
| `kimi-k3.1-pro`, `kimi-k3` | Current PAYG catalog/API models; not in Token Plan |

`mindlab/macaron-v1.1-venti-pro`, released and made available in Singapore (International deployment scope) on 2026-11-20, supports the OpenAI-compatible and Anthropic-compatible APIs.

## Vision and OCR specialists

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen3-vl-plus` | High-quality Qwen3-VL understanding, localization, and document parsing | No |
| `qwen3.5-ocr` | Document parsing, text localization, key information extraction, multi-turn conversations, and PDF parsing; Beijing only | No |
| `qwen-vl-ocr` | Rolling OCR specialist | No |
| `qwen-vl-ocr-2025-11-20` | Pinned OCR specialist; 38,192 context, 30,000 max input, 8,192 max output | No |

`deepseek-v4.1-flash`, `deepseek-v4.1-flash-1017`, and `kimi-k2.7-code` are also listed as visual-understanding models by their applicable Token Plan edition.

## Omni

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen3.8-omni-flash` | Latest omni model; 1M context, spatial audio input, and text output only | No |
| `qwen3.8-omni-flash-realtime` | Real-time multimodal interaction; use the Realtime API | No |
| `qwen3.5-omni-flash` | Text/image/audio/video input and text or speech output | No |
| `qwen3.5-omni-plus` | High-quality omni variant with text or speech output | No |
| `qwen3.5-omni-plus-realtime` | Real-time multimodal interaction and speech recognition; use the Realtime API (WebSocket) | No |
| `qwen3-omni-flash` | Voice + vision chat; thinking supported, with no audio output in thinking mode | No |

Qwen3.8-Omni-Flash and its realtime variant were released on 2026-09-18 and 2026-09-21. Qwen3.5-Omni has dated snapshots from `2026-03-15`. Qwen3.8-Omni-Flash outputs text only; Qwen3-Omni-Flash disables audio output in thinking mode. Omni speech output and realtime interaction require their matching APIs, not the TTS script.

## Image generation

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen-image-3.0-pro` | Recommended current default for generation and editing | Individual + Team |
| `qwen-image-3.0` | Current general generation and editing | No |
| `qwen-image-2.1-pro`, `qwen-image-2.1-turbo` | Unified generation/editing with transparent layers and up to 10 reference images | No |
| `qwen-image-2.0-pro`, `qwen-image-2.0` | Previous fused generation and editing generation | Team only |
| `wan2.7-image-pro`, `wan2.7-image` | Multi-function generation/editing; Pro supports up to 4K text-to-image, standard up to 2K | Individual + Team |
| `wan2.6-t2i` | Dedicated text-to-image | No |
| `wan2.6-image` | Reference-based editing and interleaved output | No |
| `wan2.5-t2i-preview` | Text-to-image preview | No |
| `wan2.5-i2i-preview` | One-to-three-reference image editing/fusion | No |
| `z-image-turbo` | Synchronous single-output text-to-image | No |
| `vidu/vidu-image_reference2image` | Reference-to-image, text-to-image, and image editing with Chinese/English text rendering | No |
| `qwen-mt-image-2.0` | Image translation | No |

The current image API also retains the PAYG-only `qwen-image-2.0-pro-2026-06-22`, `qwen-image-2.0-pro-2026-04-22`, `qwen-image-2.0-pro-2026-03-03`, and `qwen-image-2.0-2026-03-03` snapshots.

## Video generation

| Model ID | Use | Token Plan |
|---|---|---|
| `pixverse/pixverse-v6-t2v` | Text-to-video with synchronized audio, multilingual text, and up to 15s output | No |
| `pixverse/pixverse-v6-it2v` | Image-to-video with synchronized audio and up to 15s output | No |
| `pixverse/pixverse-v6-kf2v` | First-and-last-frame video with synchronized audio and up to 15s output | No |
| `pixverse/pixverse-v6-r2v` | Two-to-seven-image reference-to-video with synchronized audio and up to 15s output | No |
| `vidu/viduq3-mix_reference2video` | General-purpose multi-subject reference-to-video | No |
| `vidu/viduq3-ad_reference2video` | Advertising-focused reference-to-video with scene cuts, camera movement, and audio | No |
| `vidu/viduq3-drama_reference2video` | Drama-focused reference-to-video with character consistency | No |
| `vidu/viduq2-pro-fast_img2video` | Fast image-to-video at 720P or 1080P | No |
| `happyhorse-1.1-t2v` | Text-to-video, audio, 3–15s | Individual + Team |
| `happyhorse-1.1-i2v` | First-frame image-to-video, audio, 3–15s | Individual + Team |
| `happyhorse-1.1-r2v` | Reference-image-to-video, audio, 3–15s | Individual + Team |
| `wan3.0-video` | All-in-one text/image/reference video, first+last frames, 2–30s | Individual + Team |
| `wan3.0-video-prime` | Faster all-in-one video, 2–30s | No |
| `happywan` | All-in-one text/image/reference video, editing and extension, up to 45s | No |
| `happywan-prime` | Faster HappyWan all-in-one video with the same capabilities, up to 45s | No |
| `happywan-prime-us` | Fast version of HappyWan all-in-one reference video generation, with the same capabilities as the standard version | No |
| `wan2.7-t2v` | Text-to-video, 2–15s | No |
| `wan2.7-t2v-2026-06-12` | Text-to-video snapshot, 2–15s | No |
| `wan2.7-t2v-2026-04-25` | Text-to-video snapshot, 2–15s | No |
| `wan2.7-i2v` | First-frame, first+last-frame, and continuation, 2–15s | No |
| `wan2.7-i2v-2026-04-25` | Image-to-video snapshot, 2–15s | No |
| `wan2.7-r2v-2026-06-12` | Reference-to-video, 2–10s | No |
| `wan2.7-videoedit` | Instruction editing and video migration, up to 10s | No |
| `happyhorse-1.0-video-edit` | Prompt-driven editing, 3–15s | No |
| `wan2.6-t2v`, `wan2.6-i2v`, `wan2.6-i2v-flash`, `wan2.6-r2v`, `wan2.6-r2v-flash` | Previous audio-capable Wan generation | No |
| `wan2.5-t2v-preview`, `wan2.5-i2v-preview` | Previous audio-capable preview generation | No |
| `wan2.2-kf2v-flash` | First-and-last-frame mode; released 2025-09-12; fixed 5s and silent | No |
| `wan2.2-animate-move`, `wan2.2-animate-mix` | Character motion transfer and character replacement | No |

The animation models were released on 2025-09-19. The legacy VACE runtime mode has no qualifying default; newer instruction-editing APIs use different request contracts.

## World models

| Model ID | Use | Token Plan |
|---|---|---|
| `happyoyster-1.0-adventure` | Real-time explorable open-world generation from text or images | No |
| `happyoyster-1.0-directing` | Real-time open-world generation with text-directed performance | No |
| `happyoyster-1.0-acting` | Real-time interactive role-play with generated characters and scenes | No |

## Speech

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen-audio-3.1-tts-plus` | Latest quality-focused professional TTS for premium voices and content creation | No |
| `qwen-audio-3.0-tts-plus` | Quality-focused TTS; PAYG WebSocket, Token Plan native HTTP | Individual + Team |
| `qwen-audio-3.1-tts-flash` | Latest low-latency TTS with streaming, instruction, and fine-grained tag controls | No |
| `qwen-audio-3.1-tts-next` | Unified AudioGen for speech, dialogue, podcasts, sound effects, and ambient audio | No |
| `qwen-audio-3.0-tts-flash` | Low-latency WebSocket TTS | No |
| `qwen3-tts-flash` | HTTP TTS | No |
| `cosyvoice-v3.5-plus`, `cosyvoice-v3.5-flash` | Latest CosyVoice cloning and voice-design TTS; Beijing-only WebSocket | No |
| `cosyvoice-v3-plus`, `cosyvoice-v3-flash` | WebSocket CosyVoice TTS | No |
| `qwen-audio-3.1-realtime-plus` | Latest quality-focused duplex voice conversation; matching Realtime API | No |
| `qwen-audio-3.1-realtime-flash` | Latest cost-sensitive duplex voice conversation; matching Realtime API | No |
| `qwen-audio-3.0-realtime-plus` | Realtime voice conversation | Individual + Team |
| `qwen-audio-3.0-realtime-flash` | Lower-latency realtime voice conversation | No |
| `qwen3.8-livetranslate-flash-realtime` | Real-time audio/video translation; matching Realtime API | No |
| `qwen3.5-livetranslate-flash-realtime`, `qwen3.5-livetranslate-flash-realtime-2026-05-19` | Real-time audio/video translation and its pinned snapshot | No |
| `qwen3-livetranslate-flash` | Audio/video file translation | No |
| `qwen-audio-3.0-asr-flash` | Speech recognition | Individual + Team |
| `qwen-audio-3.1-understanding` | Audio understanding: speech recognition, speaker-attributed transcription, and understanding of speech, environmental sounds, and music | No |

`qwen-audio-3.1-live`, released on 2026-11-23, is the Qwen-Audio-Live service model for full-duplex voice conversations and task delegation. It uses the Qwen-Audio-Live WebSocket protocol and is available in Singapore and Beijing.

Qwen3-LiveTranslate-Flash was released on 2025-09-30. Qwen3.5-LiveTranslate-Flash was released on 2026-05-20; its rolling realtime alias maps to the `2026-05-19` snapshot.

### PAYG speech recognition

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen-audio-3.1-asr-flash` | Short-audio multilingual and multi-dialect recognition | No |
| `qwen-audio-3.1-asr-flash-message` | Streaming voice-message and voice-input recognition | No |
| `qwen-audio-3.1-asr-flash-streaming` | End-to-end real-time streaming recognition | No |
| `qwen-audio-3.1-asr-flash-filetrans` | Offline long-audio transcription with speaker separation | No |
| `qwen-audio-3.0-asr-flash-streaming` | Previous real-time streaming recognition | No |
| `qwen-audio-3.0-asr-flash-filetrans` | Previous offline long-audio transcription | No |
| `qwen3-asr-flash` | General PAYG speech recognition | No |
| `qwen3-asr-flash-realtime` | Realtime streaming recognition | No |
| `qwen3-asr-flash-filetrans` | File transcription | No |
| `fun-asr` | Non-real-time multilingual and multi-dialect recognition | No |
| `fun-asr-realtime`, `fun-asr-realtime-2026-02-28` | Real-time recognition and a pinned low-latency customer-service snapshot | No |
| `fun-asr-flash-8k-realtime`, `fun-asr-flash-8k-realtime-2026-01-28` | Lightweight 8 kHz real-time Mandarin recognition and its pinned snapshot | No |
| `fun-asr-flash-2026-06-15` | Offline Fun-ASR-Flash snapshot | No |

## Text translation

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen-mt-flash` | Faster text translation | No |
| `qwen-mt-lite` | Lower-cost text translation | No |

## Embedding / Rerank

| Model ID | Use | Token Plan |
|---|---|---|
| `qwen3.7-text-embedding` | Text embedding for semantic search, RAG retrieval, and clustering | No |

`qwen3.7-text-embedding` was released on 2026-08-11 and supplies the recent text-embedding option. It uses the dedicated embedding API rather than Chat Completions and is not available on Token Plan.

## Token Plan exact allowlists

The current Token Plan catalog contains 24 Individual models and 33 Team models, excluding the `auto` router from both counts. Use [qwencloud-token-plan-models.md](qwencloud-token-plan-models.md) for the exact allowlists; never infer that a dated snapshot or a related sub-variant is included.
