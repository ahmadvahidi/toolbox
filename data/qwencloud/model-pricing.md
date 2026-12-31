# QwenCloud Model Pricing

> Checked: 2026-11-19. Prices are in USD.
>
> This file records the billing structure published by QwenCloud. For per-model unit prices, use the official [model pricing table](https://docs.qwencloud.com/developer-guides/getting-started/model-prices). For model availability, use the domain catalogs and the exact Token Plan allowlists.

## PAYG billing units

| Workload | Billing unit | Source-backed rules |
|----------|--------------|---------------------|
| Text generation | Per 1 million tokens | Input and output are priced separately. Some models use input-length tiers. Thinking tokens count as output tokens. |
| Image generation | Per successfully generated output image; some editing models also charge per input image | Text-to-image has no input-image charge. Input-image billing is model-specific. Output pricing may vary by resolution. Failed images are not charged. |
| Video generation | Per second | Output video is charged by generated duration. Some models also charge input-video duration. Price may vary by resolution, mode, or aspect ratio. |
| Text to speech | Usually per 10,000 input characters | Character-billed models have no output charge. `qwen-audio-3.1-tts-flash` instead charges per 1 million tokens: $0.23 input and $1.87 output. |
| Speech to text | Per second of input audio or per 1 million tokens, depending on model | Duration-billed models do not charge output. Qwen-Audio 3.1 ASR models charge both input and output tokens. |
| Speech to speech | Per 1 million tokens | Rates differ by modality. Conversation history is billed again as input on later turns. |
| Embedding and reranking | Per 1 million input tokens | Output is not charged. |

### Text-to-speech character counting

- One Chinese character, Japanese kanji, or Korean hanja counts as 2 characters.
- Letters, digits, punctuation, spaces, Japanese kana, and Korean letters count as 1 character.
- SSML tags are excluded; only their text content is counted.

### Discounts and optimization

- In Singapore and China North 2 (Beijing), Text-generation Batch API input and output rates are 50% of realtime rates.
- In Singapore and China North 2 (Beijing), embedding and reranking models that support Batch API are billed at 50% of realtime input pricing.
- Cached input tokens may receive a model-specific discount.
- Batch and cache discounts cannot be combined on the same text-generation request.
- Failed API calls are not charged and do not consume free quota.

## Built-in tool fees

Fees are per 1,000 calls and are charged in addition to model token costs where applicable.

| Tool | Singapore | China North 2 (Beijing) | Frankfurt, Hong Kong, Tokyo, and US (Virginia) | Note |
|------|-----------|-------------------------|------------------------------------------------|------|
| Web Search | $10 | $0.573411 | $0.573411 | — |
| Image Search | $8 | $6.881 | Not available | Covers text-to-image and image-to-image search |
| Web Extractor | Free for a limited time | Free for a limited time | Free for a limited time | — |
| Code Interpreter | Free for a limited time | Free for a limited time | Free for a limited time | — |

Function calling and MCP have no separate tool fee; their tool descriptions count as input tokens.

## Token Plan

Token Plan uses Credits rather than PAYG billing units. Credits consumed by a request are dynamic and depend on the model type, token usage, thinking mode, and tool calls. The exact supported-model catalogs are maintained in `qwencloud-token-plan-models.md`:

- Individual: 26 models.
- Team: 36 models, comprising all 26 Individual models plus 10 Team-only models.

### Individual

| Tier | Standard price | Current promotional price | Monthly limit | Concurrent agents |
|------|----------------|---------------------------|-------------|-------------------|
| Lite | $6/month | $3/month for eligible new users | 20,000 Credits | 1–2 |
| Essential | $10/month | $5/month for eligible new users | 45,000 Credits | 2–3 |
| Standard | $18/month | — | 80,000 Credits | 3–4 |
| Pro | $43/month | — | 200,000 Credits | 6–8 |
| Credit Pack | $15/pack/month | — | 20,000 additional Credits/pack | — |

The Lite and Essential new-user prices are available through 2026-11-30 23:59:59 (UTC+8) to accounts that have never purchased an Individual subscription.

### Team

| Seat or pack | Standard price | Current promotional price | Monthly quota |
|--------------|----------------|---------------------------|---------------|
| Standard Seat | $20/seat/month | — | 25,000 Credits/seat/month |
| Pro Seat | $75/seat/month | — | 100,000 Credits/seat/month |
| Max Seat | $180/seat/month | — | 250,000 Credits/seat/month |
| Credit Pack | $700/pack | — | 625,000 Credits/pack |

Promotions, free quotas, prices, and model availability can change. Verify them on the official pages before making a purchase or cost estimate, and do not assume that a user's free quota remains available.
