# QwenCloud Text Models

> Scope: recent Qwen general-purpose text and multimodal models released on or after the `2025-09-01` cutoff and still named by the trusted sources below. This is not a complete catalog of coding, translation, or third-party text models; use the QwenCloud CLI or the model-selector cross-domain catalog for those families. Release notices and dated snapshots establish the cutoff evidence.

## Default

- Default model: `qwen3.7-plus`.
- It is the official default, balancing performance and cost with 1M context and full tool support.
- Do not replace a model explicitly selected by the user. If the selected model is unavailable under the active billing plan, report the mismatch.

## Current model families

| Current model ID | Post-cutoff evidence in the current sources | Supported input / role | Token Plan Personal | Token Plan Team |
|---|---|---|---:|---:|
| `qwen4-max` | Released 2026-11-16. | Flagship text, code, image, and video model; 1M context; deep reasoning, tool calling, and structured output. | Yes | Yes |
| `qwen4-35b-a3b` | Released December 2026. | Open-source MoE multimodal model; text, image, and video input; 1M context. | No | No |
| `qwen3.8-max` | Released 2026-08-03; current snapshot `qwen3.8-max-0902` released 2026-09-02. | Text, code, image, and video; 1M context; thinking and tool use. | Yes | Yes |
| `qwen3.8-flash` | Released 2026-08-26. | Fast text, code, image, and video model; 1M context; OpenAI- and Anthropic-compatible. | Yes | Yes |
| `qwen3.8-27b` | Released 2026-08-14. | Open-source dense multimodal model; text, image, and video input; 1M context. | No | No |
| `qwen3.8-2.4t-a95b` | Released 2026-08-12. | Open-source flagship text model; 1M context; thinking-only and streaming required. | No | No |
| `qwen3.8-omni-flash` | Released 2026-09-18. | Omni-modal text-output model; text, image, audio, and video input; 1M context. | No | No |
| `qwen3.7-max` | Released 2026-05-21; snapshots `qwen3.7-max-2026-05-20` and `qwen3.7-max-2026-06-08`. | Reasoning and text generation; the June snapshot adds vision. Token Plan lists text capabilities. | Yes | Yes |
| `qwen3.7-max-preview` | Released 2026-05-19; equivalent snapshot `qwen3.7-max-2026-05-17`. | Singapore-only thinking model with 1M context. | No | No |
| `qwen3.7-plus` | Released 2026-06-01; snapshot `qwen3.7-plus-2026-05-26`. | Reasoning, visual understanding, and text generation. | Yes | Yes |
| `qwen3.7-flash` | Released 2026-07-25; snapshot `qwen3.7-flash-2026-07-15`. | Current fast Qwen3.7 API model. | No | No |
| `qwen3.6-plus` | Released 2026-04-02; snapshot `qwen3.6-plus-2026-04-02`. | Reasoning, visual understanding, and text generation. | No | Yes |
| `qwen3.6-flash` | Released 2026-04-16; snapshot `qwen3.6-flash-2026-04-16`. | Reasoning, visual understanding, and text generation. | Yes | Yes |
| `qwen3.6-35b-a3b` | Released 2026-04-16. | Open-source MoE multimodal model; text, image, and video input; 262K context. | No | No |
| `qwen3.6-27b` | Released 2026-04-22. | Open-source dense multimodal model; text, image, and video input; 262K context. | No | No |
| `qwen3.5-plus` | Snapshots `qwen3.5-plus-2026-02-15` and `qwen3.5-plus-2026-04-20`. | General multimodal text generation. | No | No |
| `qwen3.5-flash` | Snapshot `qwen3.5-flash-2026-02-23`. | Fast multimodal text generation. | No | No |
| `qwen3.5-397b-a17b` | Released 2026-02-16. | Open-source MoE multimodal flagship; text, image, and video input; 262K context. | No | No |
| `qwen3.5-122b-a10b` | Released 2026-02-24. | Open-source MoE multimodal model; text, image, and video input; 262K context. | No | No |
| `qwen3.5-35b-a3b` | Released 2026-02-24. | Open-source MoE multimodal model; text, image, and video input; 262K context. | No | No |
| `qwen3.5-27b` | Released 2026-02-24. | Open-source dense multimodal model; text, image, and video input; 262K context. | No | No |
| `qwen3.5-omni-plus` | Qwen3.5-Omni series released 2026-03-30; snapshot `qwen3.5-omni-plus-2026-03-15`. | Offline omni-modal model; text, image, audio, and video input; text or audio output. | No | No |
| `qwen3.5-omni-flash` | Qwen3.5-Omni series released 2026-03-30; snapshot `qwen3.5-omni-flash-2026-03-15`. | Faster offline omni-modal model; text, image, audio, and video input; text or audio output. | No | No |
| `qwen3-vl-plus` | Qwen3-VL released 2025-09-23. | Vision-language model; text, image, and video input; 262K context. | No | No |
| `qwen3-omni-flash` | Qwen3-Omni released 2025-09-22. | Omni-modal model; text, image, audio, and video input; text or audio output. | No | No |
| `qwen-plus-2025-12-01` | Released 2025-12-01. | General-purpose text generation; 1M context. | No | No |

`Yes` above means that the exact model ID appears in the corresponding Token Plan allowlist. Snapshot IDs are PAYG/API identifiers and are not Token Plan-compatible unless that exact snapshot string is also listed.

`qwen3.5-plus`, its two listed snapshots, and `qwen3.5-397b-a17b` retire on 2027-01-19; use `qwen3.8-flash` for new deployments.

## Selection guidance

| Need | Model | Source-backed reason |
|---|---|---|
| Default work | `qwen3.7-plus` | Official default, balancing performance and cost, with 1M context and full tool support. |
| Highest-capability work | `qwen4-max` | Newest released flagship and official highest-quality model; multimodal, 1M context, and supported by PAYG plus both Token Plans. |
| Faster current-generation work | `qwen3.8-flash` | Officially described as the fast latest-generation multimodal model; also supported by both Token Plans. |
| Text reasoning | `qwen4-max` | Official highest-quality flagship for tasks requiring stronger reasoning and understanding. |
| Team-only balanced fallback | `qwen3.6-plus` | Available on PAYG and Team, but absent from the Personal exact-string allowlist. |

## Thinking defaults

| Model | Thinking default | Notes |
|---|---|---|
| `qwen4-max` | On | Hybrid thinking enabled by default. |
| `qwen3.8-max`, `qwen3.8-flash` | On | Thinking enabled by default. |
| `qwen3.7-max`, `qwen3.7-plus`, `qwen3.7-flash` | On | Thinking enabled by default. |
| `qwen3.7-max-preview`, `qwen3.7-max-2026-05-17` | Always on | Thinking-only; cannot be disabled. |
| `qwen3.6-plus` | On | Thinking enabled by default. |
| `qwen3.6-flash` | On | Thinking enabled by default. |
| `qwen3.5-plus`, `qwen3.5-flash` | On | Thinking enabled by default. |
| `qwen3.8-27b`, `qwen3.8-omni-flash` | On | Hybrid thinking; preserve the model default unless explicitly overridden. |
| `qwen3.8-2.4t-a95b` | Always on | Thinking-only; streaming is required. |

Preserve each model's default. Do not set `enable_thinking` unless the user explicitly asks to change it, and do not disable thinking merely because a task looks simple. Thinking-only models cannot disable thinking.

## Compatibility and limits

- With DashScope, `qwen4-max` requires the multimodal-generation endpoint even for text-only input.
- All general-purpose text-generation models support function calling. For GLM models, `tool_stream` controls whether tool-call arguments are returned incrementally when `stream: true`; it defaults to true for `glm-5.3` and false for the other listed GLM models. With `stream: false`, it has no effect.
- `thinking_budget` is supported by Qwen4.0, Qwen3.8, Qwen3.7, Qwen3.6, Qwen3.5, Qwen3-VL, Qwen3, GLM, Kimi (except `kimi-k3.1-pro` and `kimi-k3`), and Qwen3.8 open-source models in Chat Completions and DashScope, but not in the Responses API.
- When thinking mode is enabled, `max_tokens` must be between 1 and 32,768; `max_completion_tokens` limits the complete output and is not subject to that cap.
- For `qwen4-max`, `reasoning_effort` supports `low`, `high`, and `xhigh` and defaults to `high`; its default `thinking_budget` is 131,072. For `qwen3.8-max`, `reasoning_effort` supports `low`, `medium`, and `xhigh` and defaults to `xhigh`. Do not set `reasoning_effort` and `thinking_budget` together for Qwen4-Max, Qwen3.8 Max, Flash, Omni-Flash, Qwen3.6 Flash, or the listed open-source variants.
- Thinking tokens are billed as output tokens.
- `qwen3.8-27b` and `qwen3.8-omni-flash` use hybrid thinking enabled by default. `qwen3.8-2.4t-a95b` is thinking-only and requires streaming. None of these exact IDs is a Token Plan model.

Verified: 2026-11-19.
