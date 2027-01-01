# Victorious Fleet — APK / Status Roadmap

**Fleet matrix as of:** October 27, 2026 (America/New_York)  
**Owner:** Fleet Orchestrator (status docs for this repo)  
**Audience:** Claude Code, Cursor bots, and any agent reading the fleet

This document is **status and planning** only. The live APK update feed remains [`fleet-manifest.json`](./fleet-manifest.json) on GitHub Pages. Do not treat rows here as installable until Victorious reports phone results.

## Mobile AI · 26 December 2026

[Delivery order, acceptance checks and comparison kit](docs/specs/MOBILE_AI.md) for Android and VictorLinux. [Project roadmap index](docs/specs/MOBILE_AI.md#project-roadmaps--26-december-2026) covers Training Center, VictorRoute, messaging, files, launcher and curriculum work. The RAM checks and trial kit are merged. Physical-device evidence is pending.

## Engineering roadmap · 23 December 2026

[Implementation plan and acceptance tests](docs/specs/FLEET_ENGINEERING.md) · [APK report contract](docs/specs/RELEASE_REPORT.md)

Start with release validation, then routing, bot isolation and computer tasks. Track R1–R16 independently of the APK matrix. A consistent report alone cannot promote an app to LIVE.

## VictorSMS photo sharing

**November 29, 2026 · Android phone verification pending.** The owner chooses which folders a conversation can use. A photo inside a folder with a SEND grant can be handed to VictorSMS as a carrier MMS draft for owner review. Revoking one folder must block fresh requests for that folder while the conversation retains access to its other approved folders.

| Component | Implementation and evidence |
| --- | --- |
| DroidCommand-AI | The owner selects the conversation and folder, verifies the recipient, and grants SEND. The sender checks the grant again before handing over a bounded copy (up to 128 KiB). [Conversation picker #369](https://github.com/Victorious93/droidcommand-AI/pull/369) · [Scoped sender #376](https://github.com/Victorious93/droidcommand-AI/pull/376) · [Passing CI](https://github.com/Victorious93/droidcommand-AI/actions/runs/46305547283) |
| VictorSMS | The paired receiver resolves the recipient and queues the attachment for explicit review. [Reviewed MMS receiver #49](https://github.com/Victorious93/victorsms/pull/49) · [Passing Android CI](https://github.com/Victorious93/victorsms/actions/runs/46299134618) · [Attachment preview #50](https://github.com/Victorious93/victorsms/pull/50) |
| File-Manager | Its Android share receiver copies an incoming item to a destination the owner picks. The scoped MMS route above uses DroidCommand-AI’s Android picker grant directly. [Share receiver #73](https://github.com/Victorious93/VictorFiles/pull/73) · [Passing CI](https://github.com/Victorious93/VictorFiles/actions/runs/46207363954) |

**Next check:** On a phone, allow folders A and B for one conversation, verify an ungranted folder and a second conversation are refused, then revoke A and confirm only B can produce a new review draft. Record the tested builds and observed results in [fleet acceptance issue #15](https://github.com/Victorious93/fleet-manifest/issues/15). The [DroidCommand-AI emulator run](https://github.com/Victorious93/droidcommand-AI/actions/runs/46305547244) covered app launch. Physical handoff and carrier delivery remain unverified.

## Monorepo

**Victorious Fleet monorepo is LIVE:** [Victorious93/victorious-fleet](https://github.com/Victorious93/victorious-fleet) — 23 git submodules + a VictorCam stub (becomes a submodule once `Victorious93/victorcam` main has a commit). Clone with:

```
git clone --recurse-submodules https://github.com/Victorious93/victorious-fleet.git
```

## Standing documentation rule

Whenever you add a feature, add new code, or merge a PR that changes behavior in a fleet repo, you MUST:

1. Update that repo's README to mirror the change, so a reader knows what the project does now.
2. Record the change for the Fleet Guide handbook (the offline fleet to-do manual maintained by the Fleet Guide bot), so the handbook stays current.

This applies to every active fleet repo and to new repos added to the fleet. Each repo carries the same rule in its agent guidance files (AGENTS.md, and CLAUDE.md or CONTRIBUTING.md where present).

## Global notes

| Note | Detail |
|------|--------|
| Monorepo | [victorious-fleet](https://github.com/Victorious93/victorious-fleet) LIVE — 23 submodules + VictorCam stub. Clone `--recurse-submodules`. |
| GitHub Actions billing | **STILL ACTIVE** (confirmed in the Oct 20 morning health check) — private-repo CI fails. Workaround: make the repo public. Only Victorious can clear it under Billing & plans. |
| File-Manager | Stacked CI from #26 **RESOLVED** (Oct 25–26). Rename to `ai.victorious.filemanager` landed. Claude rewrote README. |
| README refresh | Oct 20 refresh largely merged. Oct 27 sync: profile + monorepo + ROADMAP + VictorMango/VictorTaskbar + VictorSMS feature README. |
| Merge policy | Auto-merge when CI green + clean (Victorious, Oct 18, 2026). |
| Secrets | Never commit release signing keys or plaintext signing passwords. Debug keystores are OK. |
| Remote auth | Package id + debug/release cert only. |
| LIVE gate | Victorious is the real-device tester. Nothing is **LIVE** until he reports phone results. |
| This vs feed | `fleet-manifest.json` = GitHub Pages APK install/update feed; **ROADMAP.md** = status/planning. |

## Status legend

| Status | Meaning |
|--------|---------|
| shipped | In production use / published |
| CI green | Mainline CI passing; may still need device test |
| blocked | Explicit hold (CI stack, policy, or open broken PR) |
| scaffold | Repo/PRs in progress; not fully wired |
| no-repo-yet | Needs empty repo (and Cursor grant where noted) |
| planning | Spec/design; no meaningful CI yet |

---

## CONTROLLER

| App | Package | Repo | Status | Next concrete action | Known blockers |
|-----|---------|------|--------|----------------------|----------------|
| droidcommand-AI | `ai.droidcommand.app` | [Victorious93/droidcommand-AI](https://github.com/Victorious93/droidcommand-AI) (public) | CI green / awaiting device test | Victorious runs phone tests (a)/(b)/(c) from `docs/P0_P1_HARDWARE_CHECKLIST.md`; first live controller→RootForge edge | None current. Recent merges: #237 bindings, #239 flash catalog, #240 VictorLaunch catalog, #241 P0/P1 RootForge readiness+hardware checklist, #243 VictorLaunch cert rotation **ENFORCED**, #245 VictorSuite TERMUX_IPC transport. #242 Fleet Dashboard home **OPEN** (auto-merge on green). |

---

## BOUND_COMPANION

| App | Package | Repo | Status | Next concrete action | Known blockers |
|-----|---------|------|--------|----------------------|----------------|
| HackerAI-Commander | `ai.hackerai.companion` | [Victorious93/HackerAI-Commander](https://github.com/Victorious93/HackerAI-Commander) | CI green | Wire config into `IHackerAIService` if still pending | None. `config.export`/`import` #21 MERGED. |
| Pentest-Swarm-AI | `ai.pentestswarm.companion` | [Victorious93/Pentest-Swarm-AI](https://github.com/Victorious93/Pentest-Swarm-AI) (public Go) | CI green (APK CI on main) | Keep status/backup cascade current if anything pending | None current. |
| EDL-Commander | `ai.edlcommander.companion` | [Victorious93/EDL-Commander](https://github.com/Victorious93/EDL-Commander) (public; Kotlin + Rust) | scaffold / CI | On-device confirm path; Keystore wrapping for backup files | Repo is public (checked Dec 13, 2026). In-app export with `wrapping:none` refuses Save/Share. #9 MANUAL + #10 envelope+status+backup MERGED. |

---

## EXTERNAL_NODE

| App | Package | Repo | Status | Next concrete action | Known blockers |
|-----|---------|------|--------|----------------------|----------------|
| rootforge-os | `ai.rootforge.os` | [Victorious93/rootforge-os](https://github.com/Victorious93/rootforge-os) (public) | CI green | First live link from controller (Victorious phone test). P1 first target. | None. #82 `node.status.get` + #83 config backup MERGED. |
| File-Manager | `ai.victorious.filemanager` (rename **LANDED** — confirmed in `app/build.gradle.kts`) | [Victorious93/VictorFiles](https://github.com/Victorious93/VictorFiles) (public) | CI green (stacked PRs merged) | Pin cert on DCA; device test | **Updated Oct 27:** stacked CI PRs (#23/#25/#26) merged; Claude rewrote the README Oct 25 and fixed split-size/paste/copy bugs through #46. No open PRs. Repo is public (checked Dec 13, 2026). |
| Victorious-Keyboard | `com.victorious.keyboard` | [Victorious93/Victorious-Keyboard](https://github.com/Victorious93/Victorious-Keyboard) | CI green / merging | Finish remaining media+FM PRs; package rename from florisboard namespace | MANUAL #50 / envelope+status+backup #55 / media+FM-seek #54 on auto-merging path. |
| Victorious Flash / Distro Installer | `com.victorious.flash.android` (desktop) | [Victorious93/Victorious-Flash](https://github.com/Victorious93/Victorious-Flash) (or victorious-flash) | CI green (desktop) | Device/desktop live bridge test | None. FLEET_BRIDGE #18 MERGED; catalogued on DCA as 12th member. |
| Victorious Mesh | `com.victorious.mesh` | [Victorious93/Victorious-Mesh](https://github.com/Victorious93/Victorious-Mesh) | CI green | Live mesh with Browser READ edge (`mesh.status` + `mesh.ip` only) | None. #9 status + #10 UNIFIED_BACKUP MERGED. |
| Victorious Browser | `com.victorious.browser` | [Victorious93/Victorious-Browser](https://github.com/Victorious93/Victorious-Browser) | CI green | Live `mesh.status` / `mesh.ip` path | None. Bridge #24 MERGED; sanctioned node→node READ consumer of Mesh. |
| VictorSMS | `com.victorious.sms` | [Victorious93/victorsms](https://github.com/Victorious93/victorsms) (**now PUBLIC**) | CI green / feature-rich scaffold (not device-tested) | Pin debug cert on DCA; Victorious device test | **Updated Oct 27:** PRs #1–#12 MERGED. Code has Matrix shell, native SMS + unified inbox, phone dialer (`ROLE_DIALER` + InCallService), spam call/text blocking, Twilio alias number (SIP stub), persona drafter + voice notes (PC LLM/TTS over mesh), summarizer/triage + DCA fleet-command bot, SMS remote-command trigger (forward-only, never executes), ABI splits + phone-to-phone relay, fleet bridge. README still under-describes this — sync PR opening. |
| VictorLaunch | `com.victorious.launch` | [Victorious93/VictorLaunch](https://github.com/Victorious93/VictorLaunch) | CI green | Public repo finalize; Victorious install | NEW cert `B9:9A:AF:…:4A:69` enforced on DCA #243; old `1B:06` revoked. #2 + #6 (debug key rotation) MERGED; going public. Full-control exception already Victorious-approved. |
| VictorSpoof | `com.victorious.spoof` | [Victorious93/victorspoof](https://github.com/Victorious93/victorspoof) | scaffold | Merge #1; `config.export`/`import` follow-up; release cert TBD | PR **#1 OPEN** (billing block still active for private repos — recheck CI). Debug cert `A4:84:…:FF:EE`. |
| VictorLink64 | `org.victoriousframework.victorlink64` | [Victorious93/VictorLink64](https://github.com/Victorious93/VictorLink64) | early beta / public | Product work (not fleet bridge) | **NOT_IN_FLEET_REMOTE** — game emulator; not remote-control fleet. |
| VictorCam | `com.victorious.cam` | [Victorious93/victorcam](https://github.com/Victorious93/victorcam) (public; was empty, scaffold pushing) | scaffold | Land scaffold on main; then swap the monorepo stub for a real submodule in victorious-fleet; onboard EXTERNAL_NODE standards + debug cert | Logo `victorcam-logo.jpg` exists in fleet-logos. OBS-style virtual cam. |
| VictorMango | `com.victorious.mango` | [Victorious93/victormango](https://github.com/Victorious93/victormango) (public) | scaffold | Implement stubbed router features (Wi-Fi/VPN/AdGuard/Tether/Firmware); add to monorepo as submodule | **NEW (Oct 27 sync):** Android companion for GL.iNet **Mango (GL-MT300N-V2)** / OpenWrt travel routers. GL.iNet 4.x `/rpc` auth is real; feature calls are stubbed. Debug keystore committed (OK). Not yet in `apps.yml` feed until it ships an APK. |
| VictorTaskbar | `com.victorious.taskbar` | [Victorious93/victortaskbar](https://github.com/Victorious93/victortaskbar) (public) | MVP scaffold with official logo | Pin debug cert on DCA; add to `apps.yml` once it ships an APK release | **Updated Oct 27:** desktop-style taskbar for Android. MVP scaffold (#1) + official logo/launcher icons (#3) MERGED on main. |
| VictorTrade | `com.victorious.trade` | [Victorious93/victortrade](https://github.com/Victorious93/victortrade) (**private**) | scaffold (initial commit) | Scaffold APK + debug cert for DCA pin | **NEW (Oct 27):** crypto-bots hub (exchange APIs + self-hosted + on-chain). Connection class TBD (likely EXTERNAL_NODE until ratified). Private — not in `apps.yml` poller. |

---

## TERMUX_IPC / HOST_PROCESS_TOOL

| App | Package | Repo | Connection | Status | Next concrete action | Known blockers |
|-----|---------|------|------------|--------|----------------------|----------------|
| VictorSuite | `com.termux` | [Victorious93/VictorSuite](https://github.com/Victorious93/VictorSuite) | TERMUX_IPC | CI green / building — not device-tested | Land the **AI Coding Agents** pack + confirm-flow #49; Victorious device test for TERMUX_IPC still pending | #48 envelope v1 MERGED; DCA #245 transport MERGED. AI Coding Agents pack in progress: one-tap Claude Code, Codex CLI, Ollama, Copilot CLI in Termux; root/Shizuku phone-control bridge with approval gates; token-minimizer; automatic per-task model switching. Phone-to-PC offload routing: when/how/where heavy AI work goes to Victorious's PC (wake via Pyra Claw), with fallback to on-phone or hosted if the PC is unavailable. |
| KYC-AuditLab / IdentityShield | `com.identityshield.companion` | [Victorious93/KYC-AuditLab](https://github.com/Victorious93/KYC-AuditLab) | (hold) | blocked (policy hold) | Wait Victorious explicit OK in KYC's **own** chat before any remote surface | HOLD remote-control surface + merges until Victorious OK. |
| BakerPi-Installer | n/a (host tool) | [Victorious93/BakerPi-Installer](https://github.com/Victorious93/BakerPi-Installer) (public) | HOST_PROCESS_TOOL | CI green | Keep installer current | None. #13 MANUAL MERGED. |

---

## HARDWARE

| App | Package | Repo | Connection | Status | Next concrete action | Known blockers |
|-----|---------|------|------------|--------|----------------------|----------------|
| VictorKVM | n/a (appliance) | [Victorious93/VictorKVM](https://github.com/Victorious93/VictorKVM) | HARDWARE | Private server preview | [Portable console, recovery and permissions](https://github.com/Victorious93/VictorKVM/blob/main/ROADMAP.md) | Zero 2 W target. Physical acceptance pending. |
| Pyra Claw | `com.victorious.pyraclaw` (companion) | [Victorious93/pyra-claw](https://github.com/Victorious93/pyra-claw) | HARDWARE / EXTERNAL_NODE | Pi 5 and classic ESP32 previews built | Verify wake, power isolation and Phone Rack | [Catalog](https://github.com/Victorious93/VictorBridge/blob/main/catalog/README.md#pyra-claw-hardware-downloads). Bench tests pending. |
| VictorModem | n/a (hardware; no package yet) | [Victorious93/victormodem](https://github.com/Victorious93/victormodem) (public submodule in victorious-fleet) | HARDWARE | planning / scaffold | Onboard to fleet standards | Repo is public (checked Dec 13, 2026). ESP32-S3 + cellular. Logo exists in fleet-logos. |

---

## SOCIAL

| App | Package | Repo | Connection | Status | Next concrete action | Known blockers |
|-----|---------|------|------------|--------|----------------------|----------------|
| MatchVictorious | `com.victorious.match` | [Victorious93/matchvictorious](https://github.com/Victorious93/matchvictorious) (submodule in victorious-fleet) | SOCIAL | standalone | None: standalone app with no fleet ties, not in the fleet feed | Dating hub. Logo in fleet-logos. |
| VictoryPed | `com.victorious.victoryped` | [Victorious93/VictoryPed](https://github.com/Victorious93/VictoryPed) (private submodule in victorious-fleet) | SOCIAL | scaffold / planning | Onboard to fleet standards | Private — may be billing-blocked. Bully breeds. Logo in fleet-logos (`victorpedigree-*`). |

---

## GAMES (not in fleet remote)

| App | Package | Repo | Connection | Status | Next concrete action | Known blockers |
|-----|---------|------|------------|--------|----------------------|----------------|
| VictorOps Zombies | `com.victorious.zombie` | [Victorious93/victorops-zombies](https://github.com/Victorious93/victorops-zombies) (**now PUBLIC**) | NOT_IN_FLEET_REMOTE (game; Godot 4.7.2, GDScript) | scaffold (playable slice) | Device test; keep in sync with VictorLink64 built-in version | **Updated Oct 27:** repo is public; scaffold PRs #1–#4 merged (characters, tiered gun upgrades, armor/ammo, TCP hardening + Fortify cooldown fix). Also shipped as a built-in game inside VictorLink64. targetSdk 35 / minSdk 24. |

---

## Quick matrix (connection class)

| Connection class | Members |
|------------------|---------|
| CONTROLLER | droidcommand-AI |
| BOUND_COMPANION | HackerAI-Commander, Pentest-Swarm-AI, EDL-Commander |
| EXTERNAL_NODE | rootforge-os, File-Manager, Victorious-Keyboard, Victorious Flash, Victorious Mesh, Victorious Browser, VictorSMS, VictorLaunch, VictorSpoof, VictorCam, VictorMango, VictorTaskbar, VictorTrade (TBD — likely) |
| NOT_IN_FLEET_REMOTE | VictorLink64, VictorOps Zombies |
| TERMUX_IPC | VictorSuite |
| HOST_PROCESS_TOOL | BakerPi-Installer |
| HARDWARE | Pyra Claw, VictorKVM, VictorModem |
| SOCIAL | MatchVictorious, VictoryPed |
| Policy hold | KYC-AuditLab / IdentityShield |

## Victorious Continuity

Planned · 2026-12-24 · Cross-device work across Android and VictorLinux. Existing release gates and priorities still apply. Track implementation and physical-device evidence separately from this plan.

| Phase | Owners and deliverable | Acceptance check |
| --- | --- | --- |
| 1. Trust and pairing | DroidCommand owns the “Who shares what” view and grants. VictorLinux manages concurrent workers. Victorious Mesh supports direct Android peers and optional network transport. | Pair two phones and a PC, allow files in one direction, deny SMS, revoke one peer and reconnect. The other peer keeps its own grants. Repeat phone to phone with the PC off. |
| 2. Everyday sharing | VictorFiles and VictorLinux handle drag-and-drop and selected documents. Victorious Keyboard handles text and image clips. DroidCommand filters notifications by app and destination. | Deliver once to the chosen peer after a link interruption. Suppress private clips, one-time codes and hidden notifications. |
| 3. Continue a task | Victorious Browser hands off a tab or playback position. VictorFiles tracks document revisions. VictorSMS offers drafts and notification replies for phone review. DroidCommand coordinates pending tasks. | Resume on one selected target. Decline a draft, reject expired requests and prevent duplicate execution after reconnect. |
| 4. Screens and media | RustDeskV and VictorLinux share input and test a phone as a second display. VictorCam evaluates opt-in video and microphone sessions. VictorLaunch exposes media controls and optional coordinated locking. | Verify view-only isolation, independent media consent, local stop and release of held keys on disconnect. |
| 5. AI work | VictorBots prepares approved conversation context. DroidCommand and VictorLinux use VictorRoute to suggest eligible models and workers for automation, development workspaces and Training Center jobs. | Explain exclusions, transfer a synthetic checkpoint once and recover from a lost acknowledgment without running a second job. |
| 6. Browser access and diagnostics | VictorLinux offers a paired local web dashboard. DroidCommand and Victorious Mesh explain discovery, trust, permission and transport failures. | Start read-only, revoke an active session and diagnose a blocked route without exposing secrets or changing firewall rules. |

Start with phase 1. Each later feature requires its own grant and a verified transport. Keep standalone operation available with sharing off. Pairing alone grants no data access. Scope each grant by peer, direction, capability and expiry. Enforce it at the source, log redacted decisions and invalidate outstanding requests on revocation. Never inherit root, shell, sending or capture privileges. Require no cloud relay or wireless debugging for the local path.

Use TwinDesk’s [multi-device design](https://github.com/InukaAsith/TwinDesk/blob/HEAD/docs/multi-device.md), [Android peers](https://github.com/InukaAsith/TwinDesk/blob/HEAD/docs/android-peer.md) and [ReZume](https://github.com/InukaAsith/TwinDesk/blob/HEAD/docs/rezume.md) as design references. Implement independently in existing projects. Review GPLv3 compatibility before any code reuse.

---

*Generated for Fleet Orchestrator · Oct 20, 2026 · README/status sync Oct 27, 2026 · Do not merge release keys. Victorious phone reports gate LIVE.*

## Portable console and phone integration

[VictorKVM roadmap](https://github.com/Victorious93/VictorKVM/blob/main/ROADMAP.md) tracks the shared contract. Keep hardware outside the APK feed. Validate server isolation and independent identities before desktop access, then console and boot media. [VictorLinux](https://github.com/Victorious93/VictorLinux/blob/main/docs/raspberry-pi.md) owns job scheduling and Control Center. Pyra Claw owns approved wake and per-port power. RustDeskV owns screen sessions. Require explicit approval for each capability and test revocation, stale state and loss of the private route before deployment.
