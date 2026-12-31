# QwenCloud Token Plan Models

> Catalog checked: 2026-11-19. The tables use exact model IDs from the official Individual and Team allowlists, filtered to models released on or after 2025-09-01. The `auto` router is excluded because its underlying model version is not fixed.

## Billing and access scope

| Dimension | PAYG | Token Plan |
|-----------|------|------------|
| Key prefix | `sk-` or `sk-ws-` | `sk-sp-` |
| Billing | Model-specific units | Unified Credits |
| Protocol compatibility | Model/API-specific | OpenAI/Anthropic compatibility for chat-capable models; dedicated native or WebSocket endpoints for image, video, and audio models |
| Intended use | API usage | Interactive use in compatible AI programming and agent tools |

Token Plan can be purchased and used only in the Singapore region, with Global deployment mode. Token Plan publishes these endpoints: OpenAI-compatible `https://token-plan.maas.qwencloudapi.com/compatible-mode/v1`, Anthropic-compatible `https://token-plan.maas.qwencloudapi.com/apps/anthropic`, and native multimodal `https://token-plan.maas.qwencloudapi.com/api/v1`. The native TTS endpoint is `/services/audio/tts/SpeechSynthesizer`; other speech protocols must match the selected model's current Token Plan API. Obtain the API key from the QwenCloud console and honor a console-provided Base URL override if it differs.

## Token Plan Individual (26 models)

| Brand | Model ID | Capability |
|-------|----------|------------|
| Qwen | `qwen4-max` | Reasoning, visual understanding, text generation |
| Qwen | `qwen3.8-max` | Reasoning, visual understanding, text generation |
| Qwen | `qwen3.8-flash` | Reasoning, visual understanding, text generation |
| Qwen | `qwen3.7-max` | Reasoning, text generation |
| Qwen | `qwen3.7-plus` | Reasoning, visual understanding, text generation |
| Qwen | `qwen3.6-flash` | Reasoning, visual understanding, text generation |
| Qwen | `qwen-image-3.0-pro` | Image generation |
| Qwen | `qwen-audio-3.0-tts-plus` | Speech synthesis |
| Qwen | `qwen-audio-3.0-realtime-plus` | Realtime voice conversation |
| Qwen | `qwen-audio-3.0-asr-flash` | Speech recognition |
| Zhipu AI | `glm-5.4` | Reasoning, visual understanding, text generation |
| Zhipu AI | `glm-5.3` | Reasoning, text generation |
| Zhipu AI | `glm-5.2` | Reasoning, text generation |
| DeepSeek | `deepseek-v4-pro` | Reasoning, text generation |
| DeepSeek | `deepseek-v4-pro-0813` | Reasoning, text generation |
| DeepSeek | `deepseek-v4-flash-0731` | Reasoning, text generation |
| DeepSeek | `deepseek-v4.1-flash` | Reasoning, visual understanding, text generation |
| DeepSeek | `deepseek-v4.1-flash-1017` | Reasoning, visual understanding, text generation |
| DeepSeek | `deepseek-v4.1-flash-1214` | Reasoning, visual understanding, text generation |
| Wan | `wan2.7-image` | Image generation |
| Wan | `wan2.7-image-pro` | Image generation |
| Wan | `wan3.0-video` | Video generation |
| HappyHorse | `happyhorse-1.1-i2v` | Video generation |
| HappyHorse | `happyhorse-1.1-t2v` | Video generation |
| HappyHorse | `happyhorse-1.1-r2v` | Video generation |
| HappyWan | `happywan` | Video generation |

## Token Plan Team (36 models)

Team includes all 26 Individual models and these 10 additional models:

| Brand | Model ID | Capability |
|-------|----------|------------|
| Qwen | `qwen3.6-plus` | Reasoning, visual understanding, text generation |
| Qwen | `qwen-image-2.0` | Image generation |
| Qwen | `qwen-image-2.0-pro` | Image generation |
| Moonshot AI | `kimi-k3.1-pro` | Reasoning, visual understanding, text generation |
| Moonshot AI | `kimi-k2.7-code` | Reasoning, visual understanding, text generation |
| Moonshot AI | `kimi-k2.6` | Reasoning, visual understanding, text generation |
| Moonshot AI | `kimi-k2.5` | Reasoning, visual understanding, text generation |
| Zhipu AI | `glm-5.1` | Reasoning, text generation |
| Zhipu AI | `glm-5` | Reasoning, text generation |
| MiniMax | `MiniMax-M2.5` | Reasoning, text generation |

## Audio capabilities

- `qwen-audio-3.0-tts-plus`: speech synthesis and the default TTS model because it is available through both PAYG and Token Plan.
- `qwen-audio-3.0-realtime-plus`: realtime voice conversation.
- `qwen-audio-3.0-asr-flash`: speech recognition.
- Other Qwen3-TTS, Qwen-Audio-TTS Flash, and CosyVoice model IDs are not in the Token Plan exact allowlists and require PAYG.

## Plans and quotas

### Individual

| Tier | Current price | Limited-time new-user price | Monthly quota | Concurrent agents |
|------|---------------|-----------------------------|---------------|-------------------|
| Lite | $6/month | $3/month | 20,000 Credits | 1–2 |
| Essential | $10/month | $5/month | 45,000 Credits | 2–3 |
| Standard | $18/month | — | 80,000 Credits | 3–4 |
| Pro | $43/month | — | 200,000 Credits | 6–8 |
| Credit Pack | $15/pack/month | — | 20,000 Credits/pack; not subject to plan quota limits | — |

The limited-time new-user prices apply through 23:59:59 on November 30, 2026 (UTC+8) only to accounts that have never purchased a Token Plan Individual subscription. Quotas reset each subscription month; unused quota does not carry over. Credit Packs require an active Individual subscription, and an account may hold up to five at a time. After the monthly quota is exhausted, Credit Pack Credits are deducted automatically; service pauses when both are exhausted.

### Team

| Seat or pack | Current price | Monthly quota |
|--------------|---------------|---------------|
| Standard Seat | $20/seat/month | 25,000 Credits/seat/month |
| Pro Seat | $75/seat/month | 100,000 Credits/seat/month |
| Max Seat | $180/seat/month | 250,000 Credits/seat/month |
| Credit Pack | $700/pack | 625,000 Credits/pack |

## Console URLs

- Token Plan Individual: https://home.qwencloud.com/analytics/token-plan/individual
- Token Plan Team: https://home.qwencloud.com/analytics/token-plan/team
- Team Management: https://tokenplan-enterprise.qwencloud.com
- Pricing: https://www.qwencloud.com/pricing/token-plan
