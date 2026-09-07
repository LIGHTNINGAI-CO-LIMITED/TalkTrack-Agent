# Turn-Taking and ASR

Use for domestic smart-Agent symptoms involving interruptions, unfinished sentences, noise or recognition. Source: 2026-08-27 training notes reviewed 2026-09-07; exact current API fields and precedence remain to be verified. These are tuning choices, not a preset to force on all IVRs.

| Mechanism | Meaning / tradeoff |
| --- | --- |
| Intelligent waiting / 防抢话 | Semantically detects unfinished speech; training suggests 3000ms. Different from no-speech waiting. |
| Acoustic VAD endpointing | Silence-based end of utterance; different from semantic waiting. |
| Ordinary interruption | Stops playback according to ordinary interruption settings. |
| Intelligent interruption | Judges whether the interruption is meaningful; waiting for a complete utterance may increase latency. |
| Front interruption timing | Training describes initial 0–1000ms and suggests 500ms; inspect actual UI/implementation before interpreting direction or setting values. Not the old first-N-seconds no-interruption setting. |
| Noise filtering | Can suppress TV/third-party speech but delay the first ASR partial and interruption. Not a default-to-off instruction. |

## Symptom-Led Procedure

1. Identify the actual symptom and current settings from readback, recordings and existing logs where available. Distinguish failure to recognize from recognition arriving too late.
2. Inspect only relevant current controls/API fields. An editor hidden in Debug does not itself prove absence of API support; verify it rather than guessing.
3. Propose/change the smallest relevant setting within the authorized task. Preserve existing explicit values and provider selection unless the task calls for adjustment. Recommendations above are not unconditional defaults.
4. Check precedence, including a knowledge-base-specific interruption waiting timeout where configured; training says it can override the node value.
5. For actual behavior validation, compare unfinished address/number speech, a meaningful interruption, irrelevant background speech and a quiet normal answer. Use voice tests for smart nodes, not text tests as proof of timing behavior.

## Provider-Specific ASR

- Training lists Tencent, Alibaba, Doubao and self-built options. Its favorable Tencent/dialect observations do not require switching every project. Unset settings inherit global defaults per the notes.
- Higher front VAD thresholds filter more noise but may miss quiet speech. Training says front VAD defaults on; verify current values before making a change.
- Dialect fusion, dynamic VAD and filler filtering are provider-specific. Don't send one provider's parameters to another.
- Hotword options include ordinary, super and homophone replacement. Super hotwords are a training recommendation, not a universal mandate. The documented 100-hotword-per-IVR limit is dated product evidence; verify the current limit when relevant.
- Do not force acoustic waits, semantic waits and interruption values to the same number, and do not promise a noise change will improve every case.
