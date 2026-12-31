# QwenCloud Audio TTS Models

> Catalog checked: 2026-11-19. Only models released on or after 2025-09-01 are included.

## Defaults

| Scope | Default or recommendation | Configured default voice | Protocol and availability |
|-------|-----------------|--------------------------|---------------------------|
| Overall default | `qwen-audio-3.0-tts-plus` | `longanlingxin` | WebSocket or HTTP; Token Plan + PAYG |
| Overall quality recommendation | `qwen-audio-3.1-tts-plus` | `longanlingxin_v3.1` | WebSocket or HTTP; PAYG-only |
| Qwen-Audio low-latency recommendation | `qwen-audio-3.1-tts-flash` | `longanfengyue_v3.1` | WebSocket or HTTP; PAYG-only |
| Qwen3-TTS HTTP | `qwen3-tts-flash` | `Cherry` | HTTP with optional SSE; non-streaming calls return an audio URL; PAYG-only |
| Qwen3-TTS real-time | `qwen3-tts-flash-realtime` | `Cherry` | WebSocket; PAYG-only |
| CosyVoice with system voices | `cosyvoice-v3-plus` | `longanyang` | WebSocket; HTTP in China North 2 (Beijing); PAYG-only |
| CosyVoice custom-voice recommendation | `cosyvoice-v3.5-plus` | Cloned or designed voice ID | WebSocket or HTTP; China North 2 (Beijing) only; PAYG-only |

`qwen-audio-3.0-tts-plus` remains the overall default because it is the only speech-synthesis model in the current Token Plan exact allowlists. For PAYG use, the official overview recommends `qwen-audio-3.1-tts-plus` for quality-oriented content production and `qwen-audio-3.1-tts-flash` for low-latency interaction; all four listed Qwen-Audio-TTS models support WebSocket and HTTP access. Among CosyVoice models with system voices, `cosyvoice-v3-plus` is the quality-oriented default; `cosyvoice-v3.5-plus` has no system voices and remains the custom-voice recommendation. `Cherry` is the configured voice for the Qwen3-TTS HTTP and real-time aliases. The `nrt_default_voices` mapping supplies `longanlingxin` for the HTTP route of `qwen-audio-3.0-tts-plus`; explicit model and voice selections are not replaced.

## Model catalog

| Model | Use | Protocol | Plan scope |
|-------|-----|----------|------------|
| `qwen-audio-3.1-tts-plus` | **Overall quality recommendation.** High-fidelity synthesis, system voices, voice cloning, and voice design | WebSocket or HTTP | PAYG-only |
| `qwen-audio-3.1-tts-flash` | **Low-latency recommendation.** Multilingual synthesis with instruction control, system voices, voice cloning, and voice design | WebSocket or HTTP | PAYG-only |
| `qwen-audio-3.0-tts-plus` | **Overall default.** Quality-oriented speech synthesis | WebSocket or HTTP | Token Plan + PAYG |
| `qwen-audio-3.0-tts-flash` | Low-latency speech synthesis and voice cloning | WebSocket or HTTP | PAYG-only |
| `qwen-audio-3.1-tts-next` | Unified audio generation for speech, dialogue, podcasts, music, sound effects, and ambient sound | Audio generation API | PAYG-only |
| `qwen3-tts-flash` | Multilingual synthesis with system voices | HTTP with optional SSE; non-streaming calls return an audio URL | PAYG-only |
| `qwen3-tts-flash-realtime` | Real-time multilingual synthesis with system voices | WebSocket | PAYG-only |
| `cosyvoice-v3.5-plus` | **Custom-voice quality recommendation.** Voice cloning and voice design; no system voices | WebSocket or HTTP; China North 2 (Beijing) only | PAYG-only |
| `cosyvoice-v3.5-flash` | Low-latency custom-voice synthesis; no system voices | WebSocket or HTTP; China North 2 (Beijing) only | PAYG-only |
| `cosyvoice-v3-flash` | Fast CosyVoice synthesis with system, cloned, or designed voices | WebSocket; HTTP in China North 2 (Beijing) | PAYG-only |
| `cosyvoice-v3-plus` | **System-voice default.** Quality-oriented CosyVoice synthesis with system, cloned, or designed voices | WebSocket; HTTP in China North 2 (Beijing) | PAYG-only |

`qwen3-tts-flash-realtime` uses the separate Qwen3-TTS WebSocket protocol and cannot use the Qwen3-TTS HTTP path. The HTTP alias supports optional SSE streaming; a non-streaming caller returns/downloads the resulting audio URL, while streaming chunks require an SSE-capable caller.

`qwen-audio-3.1-tts-next` is an audio-generation model rather than a fixed-script TTS replacement. It can combine speech with dialogue, music, sound effects, and ambient sound, accepts up to three reference clips, and is billed by generated audio duration.

## Limits and request compatibility

- `qwen-audio-3.1-tts-plus`, `qwen-audio-3.1-tts-flash`, `qwen-audio-3.0-tts-plus`, and `qwen-audio-3.0-tts-flash` support both WebSocket and HTTP. Token Plan support remains a separate exact allowlist and currently includes only `qwen-audio-3.0-tts-plus` for speech synthesis.
- The Qwen-Audio 3.1 system, cloned, and designed voices support natural-language instruction control; Qwen-Audio 3.0 supports instruction control for its system, cloned, and designed voices.
- `cosyvoice-v3.5-plus`, `cosyvoice-v3.5-flash`, `cosyvoice-v3-flash`, and `cosyvoice-v3-plus` support non-real-time HTTP synthesis in China North 2 (Beijing). WebSocket access is also available; `cosyvoice-v3.5-plus` and `cosyvoice-v3.5-flash` are Beijing-only.
- `cosyvoice-v3.5-plus` and `cosyvoice-v3.5-flash` have no system voices; callers must supply a compatible cloned or designed voice ID.
- Qwen3-TTS HTTP models accept at most 600 characters of synthesis text per request.
- Qwen3-TTS non-streaming output URLs expire after 24 hours.
- `language_type` applies to the Qwen3-TTS HTTP path. WebSocket models use their own model-specific parameters and voices.
- A cloned or designed voice must be synthesized with the same target model used to create it.

## Qwen-Audio system voices

Voices are model-specific and cannot be interchanged without verification.

| Model | Supported system voices |
|-------|-------------------------|
| `qwen-audio-3.1-tts-plus` | `longanlingxin_v3.1`, `xunanchuan_v3.1`, `longanhuan_v3.1`, `longanfengyue_v3.1` |
| `qwen-audio-3.1-tts-flash` | See the complete grouped lists below. |
| `qwen-audio-3.0-tts-plus` | `longanlingxin`, `longanlufeng` |
| `qwen-audio-3.0-tts-flash` | `longanfengyue`, `longanyuanfei`, `longanlingxi`, `longanxiaoxin`, `longanhuan_v3.6`, `longjielidou_v3.6`, `longpaopao_v3.6`, `longhuohuo_v3.6`, `longchuanshu_v3.6`, `loongmary`, `loongeva_v3.6`, `loongjohn` |

For `qwen-audio-3.1-tts-flash`, the current system-voice groups are:

- **Multilingual and dialect:** `longanhuan_v3.1`, `longanlingxin_v3.1`, `longanfengyue_v3.1`, `xunanchuan_v3.1`.
- **Premium Chinese:** `yuxiaoyun_v3.1`, `qiaoxiaojiao_v3.1`, `xiaxiaochen_v3.1`, `anmingyuan_v3.1`, `wenhuaiqing_v3.1`, `anxiaolan_v3.1`, `xieshurou_v3.1`, `baiqinglan_v3.1`, `xuyuyuan_v3.1`, `anruorou_v3.1`, `wenhuaizhi_v3.1`, `xiaoxingzhi_v3.1`, `guyunshu_v3.1`, `huozhuoshi_v3.1`, `yeqinghe_v3.1`, `yunhuanhuan_v3.1`, `xuxiaoqiao_v3.1`, `baianran_v3.1`, `xuyanchu_v3.1`, `yezhiqing_v3.1`, `andi_v3.1`, `anyuqing_v3.1`, `linxiaoling_v3.1`, `longfeifei_v3.1`, `longjing_v3.1`, `longqiang_v3.1`, `longyan_v3.1`, `longxiaobai_v3.1`, `longyue_v3.1`, `longcheng_v3.1`, `longlaotie_v3.1`, `longshao_v3.1`, `longshu_v3.1`, `longze_v3.1`, `longhao_v3.1`, `longjin_v3.1`, `longnan_v3.1`, `longshuo_v3.1`, `longtian_v3.1`, `longxiaocheng_v3.1`, `longke_v3.1`, `loongbella_v3.1`.
- **Premium English:** `Emily_v3.1`, `Luna_v3.1`, `Eric_v3.1`, `Luca_v3.1`, `Abby_v3.1`, `Annie_v3.1`, `Ava_v3.1`, `Beth_v3.1`, `Betty_v3.1`, `Cally_v3.1`, `Cindy_v3.1`, `Donna_v3.1`, `Andy_v3.1`, `Brian_v3.1`, `David_v3.1`.
- **Other system voices:** `longanyuanfei_v3.1`, `longjielidou_v3.1`, `longanlingxi_v3.1`, `longhuohuo_v3.1`, `longyingtao_v3.1`, `longanya_v3.1`, `longwan_v3.1`, `longxing_v3.1`, `longhua_v3.1`, `longhan_v3.1`, `longanzhi_v3.1`, `longzhe_v3.1`, `longanyang_v3.1`, `libai_v3.1`, `longling_v3.1`, `longniuniu_v3.1`, `longshanshan_v3.1`, `longpaopao_v3.1`, `loongstella_v3.1`, `longyuan_v3.1`, `longmiao_v3.1`, `longsanshu_v3.1`, `longanli_v3.1`, `longanwen_v3.1`, `longanlang_v3.1`, `longxiaoxia_v3.1`, `longanchong_v3.1`.
- **Language-specific:** `qwen-audio-3.1-tts-flash-zora_bg`, `qwen-audio-3.1-tts-flash-linde_nl`, `qwen-audio-3.1-tts-flash-hajnal_hu`, `qwen-audio-3.1-tts-flash-senin_ro`, `qwen-audio-3.1-tts-flash-birk_da`, `qwen-audio-3.1-tts-flash-lipa_hr`, `qwen-audio-3.1-tts-flash-avgi_el`, `qwen-audio-3.1-tts-flash-jitrenka_cs`, `qwen-audio-3.1-tts-flash-solglimt_nn`, `qwen-audio-3.1-tts-flash-glimma_sv`, `qwen-audio-3.1-tts-flash-svar_hi`, `qwen-audio-3.1-tts-flash-iskra_sk`, `qwen-audio-3.1-tts-flash-aava_fi`, `qwen-audio-3.1-tts-flash-sahar_ur`, `qwen-audio-3.1-tts-flash-jasna_sr`, `qwen-audio-3.1-tts-flash-brisa_es_mx`, `qwen-audio-3.1-tts-flash-ausra_lt`, `qwen-audio-3.1-tts-flash-rasa_lv`, `qwen-audio-3.1-tts-flash-deniz_tr`, `qwen-audio-3.1-tts-flash-ava_fa`, `qwen-audio-3.1-tts-flash-or_he`, `qwen-audio-3.1-tts-flash-ayalguu_mn`, `qwen-audio-3.1-tts-flash-zarja_sl`, `qwen-audio-3.1-tts-flash-ishiq_az`, `qwen-audio-3.1-tts-flash-zorza_pl`, `qwen-audio-3.1-tts-flash-alba_ca`, `qwen-audio-3.1-tts-flash-romduol_km`, `qwen-audio-3.1-tts-flash-aurora_pt_br`, `qwen-audio-3.1-tts-flash-dao_lo`, `qwen-audio-3.1-tts-flash-tsiskari_ka`, `qwen-audio-3.1-tts-flash-lente_af`, `qwen-audio-3.1-tts-flash-kiran_ne`, `qwen-audio-3.1-tts-flash-zorka_be`, `qwen-audio-3.1-tts-flash-nilaav_ml`, `qwen-audio-3.1-tts-flash-staer_lb`, `qwen-audio-3.1-tts-flash-drita_sq`, `qwen-audio-3.1-tts-flash-nila_ta`, `qwen-audio-3.1-tts-flash-aruna_si`, `qwen-audio-3.1-tts-flash-vennela_te`, `qwen-audio-3.1-tts-flash-sade_et`, `qwen-audio-3.1-tts-flash-bituon_ceb`, `qwen-audio-3.1-tts-flash-vedrina_bs`, `qwen-audio-3.1-tts-flash-layaung_my`, `qwen-audio-3.1-tts-flash-luys_hy`, `qwen-audio-3.1-tts-flash-lumen_la`, `qwen-audio-3.1-tts-flash-birta_is`, `qwen-audio-3.1-tts-flash-zerniq_mt`, `qwen-audio-3.1-tts-flash-nuru_sw`, `qwen-audio-3.1-tts-flash-arai_kk`, `qwen-audio-3.1-tts-flash-zetwal_crs`, `qwen-audio-3.1-tts-flash-zoria_uk`.

The multilingual/dialect, premium English, and language-specific Qwen-Audio 3.1 Flash voices are available in Singapore and Beijing; its premium Chinese and other system-voice groups are Beijing-only. Both Qwen-Audio 3.0 models also provide model-specific base voices generated through voice cloning. Use the exact model prefix documented in the official voice list.

## Qwen3-TTS system voices

The HTTP and real-time aliases expose the same current 48-voice set. Language support is voice-specific, especially for dialect voices.

### `qwen3-tts-flash` and `qwen3-tts-flash-realtime` (48 each)

`Cherry`, `Serena`, `Ethan`, `Chelsie`, `Momo`, `Vivian`, `Moon`, `Maia`, `Kai`, `Nofish`, `Bella`, `Eldric Sage`, `Mia`, `Mochi`, `Bellona`, `Vincent`, `Bunny`, `Neil`, `Elias`, `Arthur`, `Nini`, `Seren`, `Pip`, `Stella`, `Jennifer`, `Ryan`, `Katerina`, `Aiden`, `Bodega`, `Sonrisa`, `Alek`, `Dolce`, `Sohee`, `Ono Anna`, `Lenn`, `Emilien`, `Andre`, `Radio Gol`, `Jada`, `Dylan`, `Li`, `Marcus`, `Roy`, `Peter`, `Sunny`, `Eric`, `Rocky`, and `Kiki`.

## CosyVoice system voices

| Model | Supported system voices |
|-------|-------------------------|
| `cosyvoice-v3.5-plus` | None; cloned or designed voice required |
| `cosyvoice-v3.5-flash` | None; cloned or designed voice required |
| `cosyvoice-v3-plus` | `longanyang`, `longanhuan` |
| `cosyvoice-v3-flash` | See the complete list below. |

The current `cosyvoice-v3-flash` system voices are:

`longanyang`, `longanhuan_v3`, `longanhuan`, `longhuhu_v3`, `longpaopao_v3`, `longjielidou_v3`, `longxian_v3`, `longling_v3`, `longshanshan_v3`, `longniuniu_v3`, `longjiaxin_v3`, `longjiayi_v3`, `longanyue_v3`, `longlaotie_v3`, `longshange_v3`, `longanmin_v3`, `loongkyong_v3`, `loongriko_v3`, `loongtomoka_v3`, `loongabby_v3`, `loongandy_v3`, `loongannie_v3`, `loongava_v3`, `loongbeth_v3`, `loongbetty_v3`, `loongcally_v3`, `loongcindy_v3`, `loongdavid_v3`, `loongdonna_v3`, `loongemily_v3`, `loongeric_v3`, `loongluna_v3`, `loongluca_v3`, `loongtomoya_v3`, `loongyuuna_v3`, `loongyuuma_v3`, `loongjihun_v3`, `loongindah_v3`, `longfei_v3`, `longyingxiao_v3`, `longyingxun_v3`, `longyingjing_v3`, `longyingling_v3`, `longyingtao_v3`, `longxiaochun_v3`, `longxiaoxia_v3`, `longyumi_v3`, `longanyun_v3`, `longanwen_v3`, `longanli_v3`, `longanlang_v3`, `longyingmu_v3`, `longantai_v3`, `longhua_v3`, `longcheng_v3`, `longze_v3`, `longzhe_v3`, `longyan_v3`, `longxing_v3`, `longtian_v3`, `longwan_v3`, `longqiang_v3`, `longfeifei_v3`, `longhao_v3`, `longanrou_v3`, `longhan_v3`, `longanzhi_v3`, `longanling_v3`, `longanya_v3`, `longanqin_v3`, `longmiao_v3`, `longsanshu_v3`, `longyuan_v3`, `longyue_v3`, `longxiu_v3`, `longnan_v3`, `longwanjun_v3`, `longyichen_v3`, `longlaobo_v3`, `longlaoyi_v3`, `longjiqi_v3`, `longhouge_v3`, `longdaiyu_v3`, `longanran_v3`, `longanxuan_v3`, `longshuo_v3`, `longshu_v3`, and `loongbella_v3`.

Feature support is voice-specific. The official list marks many Chinese and dialect voices as supporting SSML and timestamps, while several international voices mark those features unsupported. Instruction support is also voice-specific:

- `cosyvoice-v3.5-plus` and `cosyvoice-v3.5-flash`: compatible cloned and designed voices support natural-language instructions.
- `cosyvoice-v3-plus`: the `longanyang` and `longanhuan` system voices use their documented fixed instruction formats; cloned and designed voices do not support instruction control.
- `cosyvoice-v3-flash`: the `longanyang`, `longanhuan_v3`, `longanhuan`, and `longhuhu_v3` system voices use documented fixed instruction formats; compatible cloned and designed voices support natural-language instructions.

## Billing and Token Plan compatibility

- Character-billed Qwen-Audio, Qwen3-TTS, and CosyVoice PAYG synthesis is billed per **10,000 input characters**; output is not charged.
- `qwen-audio-3.1-tts-flash` uses token billing: **$0.23 per million input tokens** and **$1.87 per million output tokens**.
- `qwen-audio-3.1-tts-next` is billed by the original generated audio duration rather than by input characters.
- A Chinese character, Japanese kanji, or Korean hanja counts as 2 characters. Letters, digits, punctuation, spaces, Japanese kana, and Korean letters count as 1 character. SSML tags are excluded.
- The official model pages list `qwen-audio-3.1-tts-plus` at **$0.30 per 10,000 characters** and `qwen-audio-3.0-tts-plus` at **$0.20 per 10,000 characters**; both pages list an RPM limit of **180**.
- `qwen-audio-3.0-tts-plus` is the only speech-synthesis model in the current Token Plan Individual and Team exact allowlists.
- All other models in this catalog require PAYG.
