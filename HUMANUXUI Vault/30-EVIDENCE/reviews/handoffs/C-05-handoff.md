<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# C-05 handoff — real-AT protocol scaffold (evidence-chain closer)

> **Agent ID:** C-05 (*AT-protocol scaffold keeper*). **Packet:** real-AT protocol scaffold.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT C-F1 (evidence-chain closer) — closes reviewer defect D1.
> **Provenance of the output below:** the raw commands were **re-run read-only on the host on 2026-11-29 by the recorder**, from the on-disk artefacts. They are not a claim that the original code agent ran them at build time, and no human signature or supervisor approval is implied. `ROOT=/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** `PROVEN — implementation only`. **Cost: 0. Trade-off: read-only structural greps re-run at zero cost, no remuneration offered, no credential touched, no measurement run.**
> **Gate truth (explicit):** **GATE-1 NOT GREEN / GATE-2 blocked (0/6) / NOT A VALIDITY CLAIM.** This handoff closes an evidence-persistence defect; it does not certify the packet, run a gate or make any claim about human validity.

---

## 1. Exact deliverables (per `CONSTRUCTION-PLAN.md` §2, C-05)

`ROOT/tools/real_at_protocol/protocol.md` · `session-log-template.md` · `guidepup-runbook.md` · `README.md` — all SPDX-headed, documentation and blank templates only. Five volunteer AT seats by role, never by person; fixed tasks; keyboard-only + switch-access conditions; ARIA live-region rows; verbatim-transcript template; negative control (keyboard trap / silent live region); dignity-violation stop; unfilled seats `NOT RUN`. Guidepup named as free/open-source but **not installed or run**.

## 2. Acceptance commands (as specified in `CONSTRUCTION-PLAN.md` §2, C-05)

`grep -RniE 'NOT RUN|participant|session|transcript|validated with AT|WCAG AA achieved|5/5|human first|npm install|node_modules|package-lock' ROOT/tools/real_at_protocol/` — claim strings must appear only as prohibitions; install strings only as explicit prohibitions. `find tools/real_at_protocol -type f` = four files. Supervisor confirms "scaffold, not run".

## 3. Raw output as observed (verbatim re-run; head 60 lines of the grep)

```
### C-05 AT protocol status greps
tools/real_at_protocol/guidepup-runbook.md:6:**Cost: 0** · **Status:** description only. Every step below is `NOT RUN`.
tools/real_at_protocol/guidepup-runbook.md:12:Guidepup is an open-source Node library for driving real screen readers — NVDA on Windows, VoiceOver on macOS, and Orca on Linux — through their actual speech output. This file describes how a real, consented session *would* drive them under `protocol.md`. It is a description, not an execution and not a result. Nothing here may be reported as a "validated with AT" outcome or a "WCAG AA achieved" badge.
tools/real_at_protocol/guidepup-runbook.md:14:This scaffold does not and will not run `npm install`, create a `node_modules` directory, or produce a `package-lock` file. No dependency is provisioned here. Any future install is a deliberate, human, out-of-scope decision made when real sessions are actually scheduled — not part of this Cost: 0 documentation.
tools/real_at_protocol/guidepup-runbook.md:18:- Do not execute any command in this runbook as part of this scaffold. All steps are `NOT RUN`.
tools/real_at_protocol/guidepup-runbook.md:21:- Do not publish a conformance claim, a "human first" completion claim, or any "accessible" result claim from an automated run.
tools/real_at_protocol/guidepup-runbook.md:22:- Do not invent a participant, transcript, rating, or session outcome.
tools/real_at_protocol/guidepup-runbook.md:28:| NVDA (Windows) + Guidepup Windows driver | real NVDA, configured | NOT INSTALLED / NOT RUN |
tools/real_at_protocol/guidepup-runbook.md:29:| VoiceOver (macOS) + Guidepup macOS driver | real VoiceOver, configured | NOT INSTALLED / NOT RUN |
tools/real_at_protocol/guidepup-runbook.md:30:| Orca (Linux) + Guidepup Linux driver | real Orca, configured | NOT INSTALLED / NOT RUN |
tools/real_at_protocol/guidepup-runbook.md:31:| Node runtime + Guidepup package | installed by a human, out of scope | NOT INSTALLED / NOT RUN |
tools/real_at_protocol/guidepup-runbook.md:32:| Browser under test | local, no analytics/tracking added | NOT RUN |
tools/real_at_protocol/guidepup-runbook.md:36:## 4. Steps a future session would follow (all NOT RUN)
tools/real_at_protocol/guidepup-runbook.md:38:Each step is a described instruction only. Its state is `NOT RUN`.
tools/real_at_protocol/guidepup-runbook.md:40:1. **Open the screen reader** for the seat's platform (NVDA / VoiceOver / Orca) via the Guidepup driver. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:41:2. **Capture speech output** as a verbatim transcript into `session-log-template.md` §4, with publication permission recorded per seat. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:42:3. **Run the three fixed tasks** (find; check by title/author/year; describe a correction dry run) with keyboard-only as the primary path; add switch-access simulation where applicable. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:43:4. **Exercise keyboard-only navigation** across all interactive elements; log any element that cannot be reached or any keyboard trap. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:44:5. **Set zoom to 200%, then 400%**; observe overlap and horizontal scrolling. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:45:6. **Enable reduced motion** (`prefers-reduced-motion`); observe that motion respects the setting. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:46:7. **Observe ARIA live regions** — status and error updates announced without moving focus; record in `session-log-template.md` §5. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:47:8. **Run the negative control** (keyboard-trap / silent-live-region arm, labelled and non-default) and check the measures flag it. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:48:9. **Apply the dignity-violation stop condition**: halt immediately as a severity-1 defect on manipulation/ineffectiveness/isolation, or if sighted help is required. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:49:10. **Record findings** with stable issue IDs and named regression checks in `session-log-template.md` §8. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:50:11. **Obtain two-reviewer confirmation** (one independent of the author) before any publication; verdict CONFIRMED / NEEDS WORK. — NOT RUN
tools/real_at_protocol/guidepup-runbook.md:54:- Verbatim speech-output transcript is the evidence artifact; keep it exact and permissioned.
tools/real_at_protocol/guidepup-runbook.md:55:- Paired observations target n ≥ 24 and five think-alouds — all currently `NOT RUN`.
tools/real_at_protocol/guidepup-runbook.md:56:- An unrun regression check is `NOT RUN`, never `PASS`.
tools/real_at_protocol/guidepup-runbook.md:61:**NO MEASUREMENT — NOT PROVEN.** No Guidepup driver installed, no AT run, no command executed, no transcript captured, no measurement taken. **Cost: 0.**
tools/real_at_protocol/protocol.md:4:> **NO MEASUREMENT — NOT PROVEN.** This document is a fixed protocol to be followed *if and when* real AT sessions are scheduled. It has not been followed. No session, transcript, measurement or result exists.
tools/real_at_protocol/protocol.md:6:**Cost: 0** · **Status:** promise to test, not a test. All targets below are unrun (`NOT RUN`).
tools/real_at_protocol/protocol.md:12:This is a specification, not a record. It states what a future real-assistive-technology study would do. Running none of it, this file asserts nothing about the site. It does not establish conformance, an AT result, or a "human first" completion claim. No "WCAG AA achieved" badge and no "validated with AT" claim may be issued from this document or from automated checks alone.
tools/real_at_protocol/protocol.md:18:Five unpaid volunteer AT co-designers who use their AT daily (G4 §4), recorded by session ID and role only — never by name. No seat is filled by an author of the corpus or of this protocol. An unfilled seat is logged `NOT RUN` and the artefact described as "untested with AT"; an assumption never fills it.
tools/real_at_protocol/protocol.md:22:| S1 | Product/UX designer who reads documentation | Screen reader (NVDA / VoiceOver / Orca) | NOT RUN |
tools/real_at_protocol/protocol.md:23:| S2 | Developer new to this repository (outsider) | Screen reader + keyboard-only | NOT RUN |
tools/real_at_protocol/protocol.md:24:| S3 | Daily AT user, volunteer co-researcher | Primary AT + switch-access simulation | NOT RUN |
tools/real_at_protocol/protocol.md:25:| S4 | Constrained device / low-bandwidth user | Screen reader under constrained conditions | NOT RUN |
tools/real_at_protocol/protocol.md:26:| S5 | Neurodivergent person with lived experience, volunteer co-researcher | AT + reduced-motion / zoom settings | NOT RUN |
tools/real_at_protocol/protocol.md:28:Consent and attribution (named / session ID / uncredited) are recorded per `consent.md`. Recording is a separate yes/no. Verbatim quotes are published only with permission. Reciprocity is acknowledgement or skill exchange only — no payment of any kind.
tools/real_at_protocol/protocol.md:30:## 3. Fixed tasks (identical for every seat; all NOT RUN)
tools/real_at_protocol/protocol.md:38:Every task occurrence is recorded as `NOT RUN` in `session-log-template.md` until actually performed. Forced reliance on a sighted helper is logged as a failure, not a success.
tools/real_at_protocol/protocol.md:40:## 4. Interaction conditions to cover (all NOT RUN)
tools/real_at_protocol/protocol.md:48:- No analytics, cookies, tracking or session replay are added for this study.
tools/real_at_protocol/protocol.md:50:## 5. Measurement targets (defined, not measured — all NOT RUN)
tools/real_at_protocol/protocol.md:54:| Task success (AT vs mouse) | unaided gap ≤ 5 pp | NOT RUN |
tools/real_at_protocol/protocol.md:55:| Time-on-task ratio | ≤ 1.5× | NOT RUN |
tools/real_at_protocol/protocol.md:56:| Error recovery | without sighted help | NOT RUN |
tools/real_at_protocol/protocol.md:57:| Dignity item ("treated as expected user") | ≥ 4 of 5 rate ≥ 6 of 7 | NOT RUN |
tools/real_at_protocol/protocol.md:58:| Calm item ("had to fight the interface") + PANAS-NA | recorded, not averaged away | NOT RUN |
tools/real_at_protocol/protocol.md:59:| Paired observations | n ≥ 24 where design permits | NOT RUN |
tools/real_at_protocol/protocol.md:60:| Think-alouds | five | NOT RUN |
tools/real_at_protocol/protocol.md:64:## 6. Negative control (must be detected; NOT RUN)
tools/real_at_protocol/protocol.md:66:A deliberately flawed variant with a **keyboard trap** and a **silent live region** is prepared as a non-default labelled arm. The completion and dignity measures must flag it. If the measures fail to flag the negative control, the study instrument is invalid. Current state: negative control `NOT RUN` — not built, not executed.
tools/real_at_protocol/protocol.md:70:A dignity violation ("felt manipulated / ineffective / isolated", `P04` f3/f23) halts the pattern immediately as a **severity-1 defect**. Any participant needing sighted assistance to complete → not shippable. If AT co-designers cannot be recruited, stop and label the artefact "untested with AT" — do not publish an AT-validated claim from automated checks. If fixes degrade calm or dignity for other users, escalate to joint redesign, not a silent trade-off. No stop event has occurred; this is a rule, not an observation.
tools/real_at_protocol/protocol.md:76:- Each issue ID carries a named **regression check** for a future re-run. An unrun check is `NOT RUN`, never `PASS`.
tools/real_at_protocol/protocol.md:77:- Independent audit must confirm: IDs resolve with original confidence labels; before/after numbers recompute from raw logs and AT transcripts; negative control was detected; instrument licences/attributions recorded; five co-designers actually participated unaided with consent records; and no conformance or clinical badge was issued.
tools/real_at_protocol/protocol.md:81:No "WCAG AA achieved" badge, no AT-conformance claim, no "human first" completion claim, no axe-core/Lighthouse result relabelled as real-AT detection, no causal overclaim, no new research deliverable consuming a sprint day, no shipped artefact before GATE-2. A protocol is a promise to test, never the test itself.
tools/real_at_protocol/README.md:4:> **NO MEASUREMENT — NOT PROVEN.** This is a protocol scaffold: a promise to test, never the test itself. No assistive technology has been installed or run, no session has happened, and no result is recorded here.
tools/real_at_protocol/README.md:6:**Cost: 0** · **Status:** documentation and blank templates only. No AT execution, no install, no session, no transcript, no participant, no result, no ship claim.
tools/real_at_protocol/README.md:14:This directory holds the *plan* for a future real-assistive-technology (AT) study. It does not hold the study. Every result field is blank or marked `NOT RUN`. Nothing here may be read as a measurement, a conformance result, or evidence that anyone used the site with a screen reader.
tools/real_at_protocol/README.md:20:| `README.md` | This orientation note | Documentation only — NOT RUN |
PIPE_EXIT=141

### C-05 files
tools/real_at_protocol/guidepup-runbook.md
tools/real_at_protocol/protocol.md
tools/real_at_protocol/README.md
tools/real_at_protocol/session-log-template.md
```

## 4. Recorder note

`PIPE_EXIT=141` is SIGPIPE from `head -60` truncating grep, **not** a grep failure. Every claim/install string appears inside an explicit prohibition; five seats S1–S5 are `NOT RUN` by role only; no participant, transcript, session, install or measurement exists. Scaffold, not run.
