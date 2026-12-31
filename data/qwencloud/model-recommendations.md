# QwenCloud Cross-Domain Model Recommendations

> Scope: models or dated snapshots released on or after 2025-09-01; rolling aliases require a qualifying official release or snapshot mapping. Never replace a user-selected model. Token Plan support is an exact-string allowlist.

## Defaults

| Task | Default | Why |
|---|---|---|
| Text | `qwen4-max` | Latest flagship for complex reasoning and coding; PAYG + both Token Plan editions |
| Vision analysis | `qwen4-max` | Current flagship for image and video understanding; PAYG + both Token Plan editions |
| Visual reasoning | `qwen4-max` | Latest thinking-capable flagship; PAYG + both Token Plan editions |
| OCR fallback | `qwen4-max` | Cross-plan flagship fallback; use the OCR specialist below only on PAYG |
| Image generation/editing | `qwen-image-3.0-pro` | Current recommended Qwen-Image model; PAYG + both Token Plan editions |
| Video text-to-video | `happyhorse-1.1-t2v` | Current official text-to-video recommendation; PAYG + both Token Plan editions |
| Video image-to-video | `happyhorse-1.1-i2v` | First-frame request compatibility; PAYG + both Token Plan editions |
| Video reference-to-video | `happyhorse-1.1-r2v` | Newest exact reference-to-video ID available on PAYG + both Token Plan editions |
| Text-to-speech | `qwen-audio-3.0-tts-plus` | Quality-focused TTS and the only current TTS ID in both Token Plan editions |

`qwen3.8-max` has mapped to `qwen3.8-max-0902` since 2026-09-05. Use the rolling production ID for both billing modes; Token Plan does not list the snapshot ID itself.

## Selection matrix

| Need | Recommended model | Availability and constraint |
|---|---|---|
| Highest-capability text or multimodal work | `qwen4-max` | Latest flagship; PAYG + Token Plan Individual/Team |
| Qwen text and visual understanding | `qwen3.7-plus` | Listed for text generation and visual understanding in the current QwenCloud model selection |
| Qwen text generation | `qwen3.8-flash` | Listed for text generation in the current QwenCloud model selection |
| Third-party text generation | `deepseek-v4-pro-0813` | Listed in the current QwenCloud model selection; uses the same API format as Qwen models |
| Third-party text and visual understanding | `deepseek-v4.1-flash-1214` | Listed for text generation and visual understanding; uses the same API format as Qwen models |
| Third-party text generation | `kimi-k3.1-pro` | Listed in the current QwenCloud model selection; uses the same API format as Qwen models |
| Third-party text generation | `glm-5.4` | Listed in the current QwenCloud model selection; uses the same API format as Qwen models |
| Reproducible latest Qwen3.8-Max snapshot | `qwen3.8-max-0902` | PAYG only; not a Token Plan exact ID |
| Repository-scale coding and agentic development | `qwen4-max` | Current flagship for coding and long-running agentic work; PAYG + Token Plan Individual/Team |
| Dedicated multilingual role-play | `qwen-flash-character` | PAYG only; preserve its role-playing protocol and constraints |
| Structured classification, binary decisions, and scoring | `decision-model` | PAYG only; available in Singapore and China North 2 (Beijing) |
| Audio/video understanding | `qwen3.8-omni-flash` | PAYG only; text/image/audio/video input and text output only |
| Realtime omni interaction | `qwen3.8-omni-flash-realtime` | PAYG only; use the Realtime API |
| Omni understanding and speech generation | `qwen3.5-omni-plus` | Listed for speech recognition, speech-to-speech, and omni in the current QwenCloud model selection |
| Omni realtime speech recognition | `qwen3.5-omni-plus-realtime` | Listed for speech recognition in the current QwenCloud model selection |
| Dedicated realtime voice conversation | `qwen-audio-3.1-realtime-plus` | PAYG only; use `qwen-audio-3.0-realtime-plus` for the exact Token Plan model ID |
| Realtime voice conversation | `qwen-audio-3.1-realtime-flash` | Listed for speech-to-speech in the current QwenCloud model selection |
| Realtime duplex voice conversation with task delegation | `qwen-audio-3.1-live` | Listed for speech-to-speech in the current QwenCloud model selection |
| Realtime audio/video translation | `qwen3.8-livetranslate-flash-realtime` | PAYG only; Realtime API with audio and optional image input, and text or speech output |
| Dedicated Qwen3-VL analysis | `qwen3-vl-plus` | PAYG only |
| OCR built-in tasks | `qwen-vl-ocr` or `qwen-vl-ocr-2025-11-20` | PAYG only; pinned model has 38,192 context, 30,000 max input, and 8,192 max output |
| General image creation/editing | `qwen-image-3.0-pro` | PAYG + Token Plan Individual/Team |
| Transparent image layers or up to ten references | `qwen-image-2.1-pro` or `qwen-image-2.1-turbo` | PAYG only; use the Qwen2.1 API constraints in the image catalog |
| 4K, brand-color, or multi-image Wan work | `wan2.7-image-pro` | PAYG + Token Plan Individual/Team |
| All-in-one video generation, editing, and extension up to 45s | `happywan` | Listed in the current QwenCloud model selection |
| Faster all-in-one video generation, editing, and extension up to 45s | `happywan-prime` | Listed in the current QwenCloud model selection; same capabilities as HappyWan with faster task completion |
| Long, all-in-one video with first/last frames | `wan3.0-video-prime` on PAYG; `wan3.0-video` on Token Plan | Same all-in-one capabilities and up to 30s; Prime is the newer speed-optimized release, while only the standard ID is in both Token Plan allowlists |
| Legacy `kf2v` runtime contract | `wan2.2-kf2v-flash` | PAYG only; fixed 5s and silent; do not silently replace it with the structurally different Wan3.0 i2v request |
| Token Plan video | `wan3.0-video`; `happyhorse-1.1-r2v` for the bundled reference-video runtime | Match the exact model and its request protocol; the bundled r2v builder does not support Wan3.0 |
| General video instruction editing | `happyhorse-1.0-video-edit` | Current official recommendation; PAYG only |
| Effect or camera-movement replication | `wan2.7-videoedit` | PAYG only |
| Interactive world exploration | `happyoyster-1.0-adventure` | Listed for world exploration in the current QwenCloud model selection |
| Real-time world directing | `happyoyster-1.0-directing` | Listed for real-time directing in the current QwenCloud model selection |
| Character acting in a digital world | `happyoyster-1.0-acting` | Listed for character acting in the current QwenCloud model selection |
| Highest-quality PAYG TTS | `qwen-audio-3.1-tts-plus` | Official quality-focused recommendation; WebSocket or HTTP; PAYG only |
| Low-latency interactive TTS | `qwen-audio-3.1-tts-flash` | Current QwenCloud marketplace model for realtime synthesis, optimized for voice assistants, live conversations, and customer service |
| Highest-quality cross-plan TTS | `qwen-audio-3.0-tts-plus` | PAYG WebSocket; Token Plan Individual/Team native HTTP TTS API |
| HTTP TTS | `qwen-audio-3.1-tts-plus` | PAYG only; use non-real-time synthesis for complete-text requests |
| Instruction-controlled speech | `qwen-audio-3.1-tts-plus` | PAYG WebSocket or HTTP; use `qwen-audio-3.0-tts-plus` with the documented native contract on Token Plan |
| Unified dialogue, podcast, ambience, and sound-effect generation | `qwen-audio-3.1-tts-next` | PAYG only; generates complete audio scenes rather than fixed-script TTS alone |
| Speech recognition across billing modes | `qwen-audio-3.0-asr-flash` | PAYG + Token Plan Individual/Team; use the speech-recognition API, not the TTS script |
| Short PAYG recordings up to five minutes | `qwen-audio-3.1-asr-flash` | Current non-real-time recommendation; supports optional SSE output |
| Continuous PAYG transcription | `qwen-audio-3.1-asr-flash-streaming` | Current real-time recommendation for live captions and meetings |
| PAYG dictation and voice messages | `qwen-audio-3.1-asr-flash-message` | Current recommendation for short spoken input and final sentence results |
| Long PAYG recordings and background audio/video | `qwen-audio-3.1-asr-flash-filetrans` | Current asynchronous file-transcription recommendation |
| Audio understanding, description, and question answering | `qwen-audio-3.1-understanding` | Listed in the current QwenCloud model selection; analyzes speech, environmental sounds, and music |
| Semantic search / RAG retrieval | `qwen3.7-text-embedding` | PAYG only; use the embedding API to build text vectors |

## Decision rules

1. Preserve an explicit model ID. If it is not available for the active plan or protocol, report the mismatch instead of silently substituting another model.
2. With no explicit model, use the defaults above. They are selected from exact IDs documented for both PAYG and Token Plan wherever such an ID exists.
3. For Token Plan, match the model ID character-for-character against [qwencloud-token-plan-models.md](qwencloud-token-plan-models.md). Related aliases, dated snapshots, and sub-variants are not implied.
4. For a specialized mode with no Token Plan model, keep the requested mode on PAYG. Do not change the task merely to fit the plan.
5. Preserve the selected model's documented thinking behavior. Do not set `reasoning_effort` together with `thinking_budget` for Qwen3.8 models.

## PAYG cost guidance

The units below apply to pay-as-you-go model calls. They are not Token Plan Credit formulas.

- Text and vision are billed per token; thinking tokens count as output tokens.
- Image generation charges input images where applicable and each successful output image.
- Video generation charges each generated second; some reference/editing models also charge input-video seconds.
- Text-to-speech models charge per 10,000 input characters with no output charge.
- Batch text requests are 50% of real-time token rates where supported. Context-cache discounts are model-specific.
- For current rates and promotions, use the [official pricing page](https://docs.qwencloud.com/developer-guides/getting-started/pricing). Do not infer remaining free quota.

## Token Plan cost guidance

Token Plan uses dynamic Credits rather than the PAYG units above. Credit consumption depends on the
model, token or media usage, thinking mode, and tool calls. Do not convert PAYG prices into Credits;
use the Token Plan console for actual consumption.

## Token Plan snapshot

- Individual: 24 exact model IDs plus the `auto` routing option.
- Team: 33 exact model IDs plus the `auto` routing option.
- Individual uses monthly Credits; Team uses per-seat monthly Credits.
- Token Plan covers the defaults in this document except specialized PAYG-only rows explicitly marked above.
