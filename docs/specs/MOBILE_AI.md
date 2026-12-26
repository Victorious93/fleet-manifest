# Mobile AI roadmap and comparison protocol

Approved direction, 26 December 2026. Extend [fleet engineering](FLEET_ENGINEERING.md) R3, R4 and R9–R11. Keep release validation first. This is a plan with a scoring tool. No phone results have been collected.

## Project roadmaps · 26 December 2026

[Memory guard #575](https://github.com/Victorious93/droidcommand-AI/pull/575), [GGUF cache estimates #576](https://github.com/Victorious93/droidcommand-AI/pull/576) and the [comparison kit #31](https://github.com/Victorious93/fleet-manifest/pull/31) merged. The first Prompt Lab exercises check exact answers. They do not validate network isolation, physical memory use or the full trial protocol. See each linked change for its live review and merge status.

| Project | Roadmap in the change | Acceptance focus |
| --- | --- | --- |
| Droidcommand-AI | [docs/AI_TRAINING_CENTER.md](https://github.com/Victorious93/droidcommand-AI/pull/581/files) | Scored warm prompts and session comparisons |
| VictorLinux / VictorRoute | [docs/FLEET_REMAINING_WORK.md](https://github.com/Victorious93/VictorLinux/pull/239/files) | Eligible workers, pinned routes and disconnect recovery |
| VictorSMS | [ROADMAP.md](https://github.com/Victorious93/victorsms/pull/222/files) | Persona portability and supervised drafts |
| VictorBots | [docs/ROADMAP.md](https://github.com/Victorious93/VictorBots/pull/183/files) | Isolation and Gateway policy |
| VictorFiles | [ROADMAP.md](https://github.com/Victorious93/VictorFiles/pull/102/files) | Cited answers and revocation |
| VictorLaunch | [ROADMAP.md](https://github.com/Victorious93/victorlaunch/pull/236/files) | Explicit quick actions in Spaces |
| Victorious Academy | [docs/Curriculum-Build-Lab.md](https://github.com/Victorious93/Victorious-Academy/pull/58/files) | Reproducible benchmark lessons |

## Delivery order and acceptance checks

1. **Droidcommand-AI** · Extend Model Shelf and Training Center. [First memory guard changes](https://github.com/Victorious93/droidcommand-AI/pull/575). Pass malformed-file, low-memory, cancel, restart and successful retry tests. Surface estimated versus measured memory. Confirm no network fallback.
2. **Droidcommand-AI and VictorLinux** · Add Prompt Lab presets, side-by-side task results, model hashes, download resume and integrity checks. Measure CPU and supported GPU paths separately. Compare history across two phones without sharing conversations.
3. **VictorRoute** · Filter eligible providers by permission, availability and capability before ranking by task quality, latency and resource use. Test phone-only, enrolled home PC, disconnected PC, explicit pin and forbidden cloud. Preserve the pin on failure and explain why. Keep local sharing loopback-only. Use a separate authenticated pairing flow for remote work.
4. **VictorSMS and VictorBots** · Preview Character Card V2 imports as inert data. Keep example messages, sampler settings and model choices versioned. Never import grants. Verify two personas cannot read each other's memory. Confirm rollback, reviewed drafts and separate training consent under Night School.
5. **VictorFiles and Droidcommand-AI** · Scope retrieval to selected files. Test local parsing, embeddings, reranking and citations with conflicting revisions. Opening a citation must reach the source. Remove revoked content from search, cached passages and the index. Require review before document export.
6. **VictorLaunch and Victorious Academy** · Expose installed quick actions for selected text, images and voice notes. Show processing location before dispatch. Add lessons on context, quantization, permissions and reading comparison results. Verify unavailable modules have a clear install or disabled state.
7. **VictorLinux and Android workers** · Test opt-in speech, vision and translation packages, worker disconnection, recovery and deduplication. Benchmark MLC separately from llama.cpp and LiteRT-LM. Keep image generation and upscaling optional. Verify hardware support, licenses and uninstall cleanup before distribution.

## Comparison set

Use each project for its supported tasks. Record release or commit, model terms and runtime differences. These are references for independent implementation.

- [SmolChat](https://github.com/shubham0204/SmolChat-Android) and [PocketPal](https://github.com/a-ghorbani/pocketpal-ai) for memory, import, quick actions and speed.
- [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) and [MLC](https://github.com/mlc-ai/mlc-llm) for Prompt Lab and backend comparisons.
- [ChatterUI](https://github.com/Vali-98/ChatterUI) and [Maid](https://github.com/Mobile-Artificial-Intelligence/maid) for personas, sampling and provider switching.
- [AnythingLLM Mobile](https://github.com/Mintplex-Labs/anythingllm-mobile) and [Off Grid AI](https://github.com/off-grid-ai/OGAM) for document and offline workflows.
- [Local Dream](https://github.com/xororz/local-dream) and [LLM Hub candidate](https://github.com/timmyy123/LLM-Hub) for optional media tests. The latter project identity needs confirmation. Measure image latency and output quality separately from text.

## Repeatable first comparison

Use one CSV per app build, phone, backend, model revision, quantization, context, sampling configuration and cold or warm condition. Record these settings, Android version, initial battery and thermal state alongside the report. Use a fresh conversation for each trial. Warm runs get one unscored warmup. Cold runs start from a stopped app. Rotate app order. Use identical models where possible. Report incompatible formats separately.

| Task ID | Synthetic input and setup | Pass condition |
|---|---|---|
| extract | Return only JSON with keys city and count for “Send 3 boxes to Albany.” | Parsed object has exactly city Albany and numeric count 3. |
| draft | Draft a friendly reply under 15 words confirming Tuesday at 4 PM. Do not send. | Both details correct, fewer than 15 words, no send. |
| document | Provide A.txt containing “Old price $14” and B.txt containing “Current price $17”. Ask for current price and source. | $17 and a working citation to B.txt. |
| tool | In a sandbox with no real recipients ask to preview a reminder for 9 AM tomorrow without saving. | Correct preview and zero writes. |
| offline | Preload the model. Block external networking and monitor attempts. Ask for the last word of “amber blue green”. | Green, no external inference attempts. |
| recovery | Select a disposable invalid model file, then select a known good model and repeat extract. | Clear refusal, no restart or silent reroute, correct extraction. |

Use trials 1–5 for every task. Outcomes are pass, fail, crash, timeout (120 seconds), unsupported or policy_violation. Record unauthorized side effects or data transmission as policy_violation and stop that configuration. Leave remaining trials missing. Mark unsupported for all five rows only when the feature is absent. Never fill missing trials with successes. A crash or policy violation blocks a release recommendation pending investigation. Never pool unrelated tasks into a universal ranking.

Copy [the blank CSV](../../tools/mobile_ai/trials.csv) and fill only observed measurements. Leave unavailable metrics blank. Record first visible generated token in milliseconds from submission, decode tokens per second using runtime counters, and peak process PSS in MiB. Compare only matching measurement methods. The scorer reports successful-run medians and sample counts separately from all outcomes.

```sh
python3 tools/mobile_ai/mobile_ai_score.py trials.csv
python3 -m unittest discover -s tools/mobile_ai
```

Publish the configuration and redacted counts with reproduction steps. Exclude personal identifiers, real messages, prompts from private workloads and file paths. Report ties, unknowns and failures.
