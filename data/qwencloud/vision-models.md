# QwenCloud Vision Models

> Scope: models released on or after the `2025-09-01` cutoff and still named by the trusted sources below. Release notices and dated snapshots establish the cutoff evidence.

## Defaults

| Task | Runtime default | Reason |
|---|---|---|
| Image or video understanding | `qwen4-max` | Newest production flagship; PAYG and Token Plan Personal/Team. |
| Visual reasoning | `qwen4-max` | Highest-quality current Qwen model with native vision and reasoning under both billing modes. |
| OCR | `qwen4-max` | Cross-plan default. Use a dedicated OCR model only when PAYG is available and the user chooses it. |

Token Plan uses an exact-string allowlist. Use `qwen4-max` for the current production default. For Qwen3.8, `qwen3.8-max` maps to `qwen3.8-max-0902` since 2026-09-05; the snapshot ID itself is PAYG only.

## Current model families

| Model ID | Post-cutoff evidence in the current sources | Primary use | Token Plan Personal | Token Plan Team |
|---|---|---|---:|---:|
| `qwen4-max` | Released 2026-11-16. | Current highest-quality flagship for text, image, and video understanding; 1M context. | Yes | Yes |
| `qwen4-35b-a3b` | Released 2026-12-04. | Open-source sparse vision-language model with text, image, and video inputs. | No | No |
| `qwen3.8-max` | Released 2026-08-03; current snapshot `qwen3.8-max-0902` released 2026-09-02. | Flagship text, image, and video understanding; 1M context. | Yes | Yes |
| `qwen3.8-flash` | Released 2026-08-26. | Faster text, image, and video understanding; 1M context. | Yes | Yes |
| `qwen3.8-omni-flash` | QwenCloud release entry dated 2026-09-18. | Text, image, audio, and video understanding with text output; 1M context. | No | No |
| `qwen3.8-27b` | Released 2026-08-17. | Open-source dense visual-language model. | No | No |
| `qwen3.7-max-2026-06-08` | Released 2026-06-09 as the visual-capable Max snapshot. | Pinned Max snapshot with image and video input. | No | No |
| `qwen3.7-plus` | Released 2026-06-01; snapshot `qwen3.7-plus-2026-05-26`. | General multimodal understanding and reasoning. | Yes | Yes |
| `qwen3.7-flash` | Released 2026-07-25; snapshot `qwen3.7-flash-2026-07-15`. | Faster multimodal work. | No | No |
| `qwen3.6-plus` | Released 2026-04-02; snapshot `qwen3.6-plus-2026-04-02`. | General multimodal understanding and reasoning. | No | Yes |
| `qwen3.6-flash` | Released 2026-04-16; snapshot `qwen3.6-flash-2026-04-16`. | Faster multimodal work. | Yes | Yes |
| `qwen3.6-35b-a3b` | Published through the official ModelScope repository on 2026-04-16. | Open-source sparse vision-language model for agentic coding, reasoning, spatial intelligence, and localization. | No | No |
| `qwen3.6-27b` | Published through the official ModelScope repository on 2026-04-22. | Open-source dense vision-language model for coding, STEM reasoning, video understanding, OCR, and visual agents. | No | No |
| `qwen3.5-plus` | Snapshots `qwen3.5-plus-2026-02-15` and `qwen3.5-plus-2026-04-20`. | General multimodal understanding. | No | No |
| `qwen3.5-flash` | Snapshot `qwen3.5-flash-2026-02-23`. | Faster multimodal understanding. | No | No |
| `qwen3.5-omni-plus` / `qwen3.5-omni-flash` | Current rolling IDs correspond to snapshots dated 2026-03-15. | Text, image, audio, and video understanding with text or audio output. | No | No |
| `qwen3.5-397b-a17b` | Published through the official ModelScope repository on 2026-02-16. | Open-source flagship native vision-language model for text, image, video, and GUI tasks. | No | No |
| `qwen3.5-122b-a10b` | Published through the official ModelScope repository on 2026-02-24. | Open-source sparse native vision-language model. | No | No |
| `qwen3.5-35b-a3b` | Published through the official ModelScope repository on 2026-02-24. | Open-source sparse native vision-language model. | No | No |
| `qwen3.5-27b` | Published through the official ModelScope repository on 2026-02-24. | Open-source dense native vision-language model. | No | No |
| `qwen3.5-ocr` | Released 2026-06-16. | Newer dedicated OCR, document parsing, localization, and information extraction; Beijing only. | No | No |
| `qwen3-vl-plus` | Released 2025-09-23 with snapshot `qwen3-vl-plus-2025-09-23`. | Localization and document/webpage parsing. | No | No |
| `qwen-vl-ocr` | Current rolling ID listed in the OCR availability table; release date not stated. | OCR and structured extraction from text-heavy images. | No | No |
| `qwen-vl-ocr-2025-11-20` | Snapshot released 2025-11-20. | OCR and structured extraction from text-heavy images. | No | No |
| `kimi-k3` | Released 2026-07-16. | Flagship text and image understanding; 1M context. | No | No |
| `kimi-k3.1-pro` | Released 2026-10-24. | Newer Kimi flagship for text and image understanding; 1M context. | No | No |

`Yes` means that exact rolling ID appears in the corresponding Token Plan allowlist. No dedicated Qwen3-VL, Qwen-VL, OCR, Omni, open-source, or snapshot vision ID appears in either allowlist.

`qwen3.5-plus`, its two listed snapshots, and `qwen3.5-397b-a17b` retire on 2027-01-19; use `qwen3.8-flash` for new deployments.

## Selection guidance

| Need | Model | Notes |
|---|---|---|
| Default, highest capability, or visual reasoning | `qwen4-max` | Newest production flagship; PAYG and both Token Plans. |
| Faster current-generation analysis | `qwen3.8-flash` | PAYG and both Token Plans. |
| Image, audio, and video understanding together | `qwen3.8-omni-flash` | PAYG only; produces text output. |
| Dedicated localization or document parsing | `qwen3-vl-plus` | PAYG only. |
| Dedicated OCR in Beijing | `qwen3.5-ocr` | Newer recommended OCR model with PDF and multi-turn support. |
| Dedicated OCR in international regions | `qwen-vl-ocr-2025-11-20` | Post-cutoff PAYG snapshot for Singapore, Frankfurt, and Virginia. |

## Thinking behavior

- Thinking is off by default for `qwen3-vl-plus`.
- Thinking is on by default for `qwen4-max`, `qwen3.8-omni-flash`, and the listed general Qwen3.8, Qwen3.7, Qwen3.6, and Qwen3.5 Plus/Flash models.
- A model ID ending in `-thinking` always thinks.
- Thinking tokens are billed as output tokens.

## Input limits

- Image dimensions: width and height must each be greater than 10 pixels; aspect ratio must not exceed 200:1. Keep images within 8K to reduce timeout risk.
- Formats below 4K: BMP, JPEG, PNG, TIFF, WEBP, and HEIC. From 4K through 8K, only JPEG/JPG and PNG are supported.
- Per-image size by public URL: up to 20 MB for Qwen3.8, Qwen3.7, Qwen3.6, Qwen3.5, and Qwen3-VL; 10 MB for other models covered by that limit table. A local path is limited to 10 MB. The current Qwen4 table specifies up to 16M pixels per image but does not assign a separate byte-size tier.
- Base64 input: original file up to 20 MB for those newer families and 10 MB for others; the resulting Data URI must not exceed 20 MB on OpenAI-compatible and DashScope APIs, or 32 MB on the Anthropic-compatible API. The total request body across all images must not exceed 64 MB.
- Image count by URL/local path: up to 2,048 for `qwen4-max`, Qwen3.8 Max/Flash/Omni-Flash, `qwen3.7-max-2026-06-08`, Qwen3.7 Plus, and Qwen3.5 Omni Plus/Flash; up to 256 for Qwen3.7 Flash, Qwen3.6 Plus/Flash and open-source models, Qwen3.5 Plus/Flash and open-source models, Qwen3-VL, and Qwen-VL-OCR. Base64 input supports up to 250 images for those models.
- Video image lists: 4-8,000 frames for Qwen3.8, Qwen3.7, Qwen3.6, and Qwen3.5; 4-2,000 for `qwen3-vl-plus`.
- Video file size by public URL: up to 2 GB for `qwen4-max`, Qwen3.8, Qwen3.7, Qwen3.6, Qwen3.5, and Qwen3-VL.
- Video file size by Base64: the encoded string must be less than 10 MB.
- Video file size by local path: up to 100 MB when passed as a local file path through the DashScope SDK. A local file encoded as Base64 is subject to the Base64 limit instead.
- Video duration: 2 seconds-2 hours for `qwen4-max`, Qwen3.8, Qwen3.7, Qwen3.6, and Qwen3.5 Plus/Flash; 2 seconds-1 hour for Qwen3.5 Omni Plus/Flash and `qwen3-vl-plus`.
- Up to 64 videos can be supplied per request for `qwen4-max`, the listed Qwen3.8 models, `qwen3.7-max-2026-06-08`, Qwen3.7 Plus/Flash, Qwen3.6, and Qwen3.5 Plus/Flash/open-source models; Qwen3.5 Omni Plus/Flash support up to 512. Vision-only models sample frames and do not understand the audio track; use `qwen3.8-omni-flash` when audio understanding is required.

## OCR limits

- `qwen3.5-ocr`: 65,536-token context, 49,152 maximum input tokens, and 16,384 maximum output tokens; available only in China North 2 (Beijing).
- `qwen-vl-ocr-2025-11-20`: 38,192-token context, 30,000 maximum input tokens, and 8,192 maximum output tokens.
- `qwen-vl-ocr-2025-11-20` uses 32 x 32 pixels per visual token; other OCR models use 28 x 28.

Verified: 2026-11-19.
