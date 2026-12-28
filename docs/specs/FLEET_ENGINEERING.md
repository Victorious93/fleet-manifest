# Fleet engineering roadmap

23 December 2026 · [Status matrix](../../ROADMAP.md) · [Ownership decision](https://github.com/Victorious93/victorious-fleet/blob/main/docs/architecture/ADR-001-control-plane.md)

These are engineering targets. R1 and R2 are in progress. Keep each app usable independently. Work in its source repository and cite the row ID in the PR. Record the tested revision, device or environment, measurements, failures and rollback path before changing status. Only phone evidence can promote an APK to LIVE.

## Release evidence · 27 December 2026

- R1 · [Validator](../../scripts/check_release.py) and [regression CI](../../.github/workflows/pr-check.yml) merged. Trusted producers and current required-check verification remain open.
- R2 · [VictorFiles #96](https://github.com/Victorious93/VictorFiles/pull/96) merged after [API 34 smoke, unit, build and lint checks](https://github.com/Victorious93/VictorFiles/actions/runs/51471909621). Install and cold-start failures now stop the monkey run.
- R2 · Track [DroidCommand #599](https://github.com/Victorious93/droidcommand-AI/pull/599) for emulator artifact identity, [VictorSMS #237](https://github.com/Victorious93/victorsms/pull/237) for connected test evidence and [VictorBots #198](https://github.com/Victorious93/VictorBots/pull/198) for build revision and digest. Confirm each CI verdict and merge before counting coverage. No physical-device promotion follows from these checks.

## Start here

1. R1 and R2 first. Pilot with VictorFiles and DroidCommand, then VictorSMS and VictorBots. Track install regressions and missed crashes. Expand to the other Android apps after reproducing both a pass and an intentional failure.
2. R3–R5 next. Measure routing without changing answers, then enable opt-in per-bot decisions. R6–R8 can proceed with synthetic tasks once action receipts exist.
3. R9–R11 provide measurements for model promotion. R12–R16 can ship independently after R1. Keep experiments switchable and retain the existing path on failure.

## Release and routing

| ID and owner | Work | Acceptance |
|---|---|---|
| R1 · fleet-manifest | [Release report contract](RELEASE_REPORT.md). Bind test evidence to a commit and APK. Next connect trusted CI producers and verify current required checks immediately before merge. | A new push, replaced APK or pending job invalidates approval. No changes to feed generation or trust pins. |
| R2 · Android app maintainers | Use Appium for cross-app smoke tests alongside native instrumentation. Use Playwright for dashboards, Trivy for dependency and configuration review, Fastlane for staged release packaging. Evaluate Docker Android and OpenSTF for device scheduling, scrcpy for observed debugging and Agentic QE for test ideas. | Test clean install and upgrade with seeded data on emulator and real hardware. Include denial, recreation, offline start, navigation and crash checks. A draft handoff must never send. Preserve redacted failure logs. |
| R3 · VictorRoute | Study [CascadeFlow](https://github.com/lemony-ai/cascadeflow), OmniRoute, 9router and LLM Pricing. Check task, tool permissions, privacy, model capability, evaluation history, context, latency, cost, network, RAM, VRAM, heat and battery at each step. Respect manual model selection. | Replay a fixed set with local, PC and optional teacher routes. Log reason and cost. Test offline, exhausted budgets, unavailable pinned model and forbidden cloud. Ask before overriding a pin. |
| R4 · VictorBots | Extend existing budgets and scheduling with [Mercury](https://github.com/cosmicstack-labs/mercury-agent) style per-bot persona, model, fallback, private memory, tools, apps, device, internet, hours, concurrency, training, approvals and token or spend limits. | Two bots running concurrently cannot read each other's memory or overspend the shared cap. Reserve before dispatch and reconcile on restart or cancellation. |
| R5 · VictorLinux coordinator and VictorBots | Study Hermes skills, LangGraph checkpoints, CrewAI roles, Paperclip oversight, n8n workflows, Trigger.dev retries, Goose adapters and Mem0/Hindsight recall. One coordinator owns leases. Bots own conversations. | Interrupt a job and resume from its last safe checkpoint. Deduplicate retries, stop on ambiguous side effects, expire grants and verify deletion of recalled data. |

## Agent execution and developer tools

| ID and owner | Work | Acceptance |
|---|---|---|
| R6 · DroidCommand-AI | Connect existing audit events to a task timeline with request summary, model, device, actions, approvals, changed files, errors, retries, tokens, cost and outcome. Compare DroidPilot, OpenDroid, Operit and Nod workflows. | Stop, deny and revoke during a task. The target device enforces policy even when disconnected. Show redacted history after restart. |
| R7 · VictorLinux | Evaluate newest reviewed star [NVIDIA NOCA](https://github.com/NVIDIA/NOCA) with [OpenShell](https://github.com/NVIDIA/OpenShell), OpenHands and Playwright. Start with one disposable desktop VM. Separate credentials, restrict network and writable paths, expose browser and terminal tasks through existing leases. Study Stagehand for browser interaction. | Build a sample project, inspect logs and retrieve only approved artifacts. Verify denied host access, cancellation and VM cleanup. Measure host memory before parallel trials. Disable adapter if unsupported. |
| R8 · Developer Mode and VictorSuite | Evaluate [Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp), Repomix and [Context Mode](https://github.com/mksglu/context-mode). Index approved workspaces by revision, search local tool output, compare Headroom and RTK compression. Study Aether, AndroidHarness and Taixu for mobile editing, terminal sessions and rootless Linux workspaces. Use SuperCLI only as catalog design inspiration. | Compare full versus selected tests and token usage on seeded changes. Detect stale indexes, preserve failure text, exclude secrets, clear deleted workspaces and fall back to full tests when uncertain. |

## Models, messaging and voice

[Project roadmap index](MOBILE_AI.md#project-roadmaps--26-december-2026) covers Training Center, VictorRoute, messaging, files, launcher and curriculum work. The RAM checks and trial kit are merged. Physical-device evidence is pending.

| ID and owner | Work | Acceptance |
|---|---|---|
| R9 · VictorLinux and DroidCommand | Benchmark [Tessera](https://github.com/kindlingai/tessera) against existing llama.cpp Vulkan and HIP where supported. Verify AMD gfx1030 separately. Compare PocketPal model library and Cactus mobile inference. Review Model Optimizer only for supported hardware. | Fix model, quantization, prompts and context. Record load time, first token, tokens/s, peak RAM and VRAM, battery, quality, long-context failures and concurrency. Publish unsupported results and keep working defaults. |
| R10 · Night School and VictorSMS | Persona Studio → explicit Teach Mode → individual example approval → redact and deduplicate → hold out one third by conversation → Unsloth or LlamaFactory candidate → compare against baseline → owner promotion and rollback. Study Prompt Optimizer. | Use the 90% target on held-out routing tasks, plus separate persona and privacy review. Never train on exam data. Verify revoked consent blocks queued use, retain model provenance and restore prior adapter. Final send always requires phone review. |
| R11 · Voice assistant | Compare offline Vosk with existing recognition. Evaluate LuxTTS and Voicebox for licensed voices and direct private phone-to-PC audio. | Test offline commands, interruption, latency, mute and disconnection. No silent cloud fallback or retained audio by default. |

## Android, workstation and learning

| ID and owner | Work | Acceptance |
|---|---|---|
| R12 · VictorFiles | Compare two APKs using LibChecker and App Manager concepts. Diff permissions, libraries, SDKs, components, signer certificates, ABIs, size and resources. Study Universal Patch Manager compatibility UX. | Compare known pairs, split packages and corrupt files without executing or changing inputs. Distinguish unknown signer from mismatch. |
| R13 · VictorRoot and DreamOS | Extend existing detection with separate Magisk, KernelSU, KernelSU-Next, SukiSU-Nova and APatch compatibility records. Track firmware, original image verification, module dependencies, updates, backups, recovery readiness and history. Study ZKM, MMRL, MagiskModuleManager, ShizuTools, ShizukuPlus, DeviceInsight and Awesome Android Root. Archived LSPatch is historical context for package diagnostics and isolated tests only. | Test multiple manager detections and an unknown firmware fixture. Never infer active root from package presence. Verify a Nord Project Infinity X profile against its exact build before compatibility claims. Keep the dashboard read-only. |
| R14 · VictorFiles and VictorSuite | Study ImageToolbox batch conversion and metadata, Yazi and nnn navigation and PlainApp network access. | Preview changes, preserve originals, handle duplicate names, cancel a batch and revoke a folder grant mid-operation. |
| R15 · VictorLinux, Victorious Mesh and RustDeskV | Extend existing Headscale enrollment and desktop control. Dashboard for devices, models, GPU, memory, temperatures, jobs, bots, approvals, training, builds and failures. Evaluate Podman, Distrobox, Ansible, Ventoy and Project N.O.M.A.D. for reproducible offline workstations. Optional Ollama Python, ComfyUI, Open Notebook, RAGFlow and WeKnora trials. | Disconnect a phone, flag stale readings, reconnect without duplicate work and verify independent offline boot. Keep heavy services optional and private connectivity off until enrolled. |
| R16 · Victorious Academy | Manim or Motion Canvas for recorded lessons, Compose or Konva for interactive exercises. Evaluate Lottie Web, Anime.js, Two.js, Lume and gifenc only for specific web or export needs. Cover NSA/SA, LTE/NR, frequency, circuits, transistors, boot, kernel, tokenization, training, MQTT, HTTP, adapters and MCP. | Ship an offline NSA/SA lesson with accessible labels, reduced motion and a comprehension exercise. Keep optional animation experiments for Fracture animatics separate from the Android runtime. |

## Adoption rules

The public scan returned 883 unique entries against 918 displayed. The remaining 35 were unresolved. Named projects are research references. Before importing anything, verify exact upstream identity, maintenance, license, transitive dependencies, platform support, build provenance and a pinned revision. Prefer one provider per role with optional adapters. Avoid redundant agent stacks, unreviewed skill packs, unofficial proxies, modified binaries, abandoned runtimes and unrelated offensive tools. Keep private data, signing material and real message content out of this public tracker.
