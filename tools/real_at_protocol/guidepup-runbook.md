<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED PROTOTYPE — NOT A CLAIM**

> **NO MEASUREMENT — NOT PROVEN.** This runbook *describes* Guidepup commands; it executes none. Guidepup is named as a free, open-source tool only. No driver has been installed and no assistive technology has been run.

**Cost: 0** · **Status:** description only. Every step below is `NOT RUN`.

# Guidepup runbook (described, never executed)

## 1. Scope

Guidepup is an open-source Node library for driving real screen readers — NVDA on Windows, VoiceOver on macOS, and Orca on Linux — through their actual speech output. This file describes how a real, consented session *would* drive them under `protocol.md`. It is a description, not an execution and not a result. Nothing here may be reported as a "validated with AT" outcome or a "WCAG AA achieved" badge.

This scaffold does not and will not run `npm install`, create a `node_modules` directory, or produce a `package-lock` file. No dependency is provisioned here. Any future install is a deliberate, human, out-of-scope decision made when real sessions are actually scheduled — not part of this Cost: 0 documentation.

## 2. Hard prohibitions (read before any step)

- Do not execute any command in this runbook as part of this scaffold. All steps are `NOT RUN`.
- Do not install a package, add a dependency, or create a lockfile in this directory.
- Do not relabel an axe-core / pa11y-ci result as real-AT detection. Automation is necessary but insufficient.
- Do not publish a conformance claim, a "human first" completion claim, or any "accessible" result claim from an automated run.
- Do not invent a participant, transcript, rating, or session outcome.

## 3. Environment (described, not provisioned)

| Item | What a future operator would need | State here |
| --- | --- | --- |
| NVDA (Windows) + Guidepup Windows driver | real NVDA, configured | NOT INSTALLED / NOT RUN |
| VoiceOver (macOS) + Guidepup macOS driver | real VoiceOver, configured | NOT INSTALLED / NOT RUN |
| Orca (Linux) + Guidepup Linux driver | real Orca, configured | NOT INSTALLED / NOT RUN |
| Node runtime + Guidepup package | installed by a human, out of scope | NOT INSTALLED / NOT RUN |
| Browser under test | local, no analytics/tracking added | NOT RUN |

No version is recorded because nothing was installed. No command has been run.

## 4. Steps a future session would follow (all NOT RUN)

Each step is a described instruction only. Its state is `NOT RUN`.

1. **Open the screen reader** for the seat's platform (NVDA / VoiceOver / Orca) via the Guidepup driver. — NOT RUN
2. **Capture speech output** as a verbatim transcript into `session-log-template.md` §4, with publication permission recorded per seat. — NOT RUN
3. **Run the three fixed tasks** (find; check by title/author/year; describe a correction dry run) with keyboard-only as the primary path; add switch-access simulation where applicable. — NOT RUN
4. **Exercise keyboard-only navigation** across all interactive elements; log any element that cannot be reached or any keyboard trap. — NOT RUN
5. **Set zoom to 200%, then 400%**; observe overlap and horizontal scrolling. — NOT RUN
6. **Enable reduced motion** (`prefers-reduced-motion`); observe that motion respects the setting. — NOT RUN
7. **Observe ARIA live regions** — status and error updates announced without moving focus; record in `session-log-template.md` §5. — NOT RUN
8. **Run the negative control** (keyboard-trap / silent-live-region arm, labelled and non-default) and check the measures flag it. — NOT RUN
9. **Apply the dignity-violation stop condition**: halt immediately as a severity-1 defect on manipulation/ineffectiveness/isolation, or if sighted help is required. — NOT RUN
10. **Record findings** with stable issue IDs and named regression checks in `session-log-template.md` §8. — NOT RUN
11. **Obtain two-reviewer confirmation** (one independent of the author) before any publication; verdict CONFIRMED / NEEDS WORK. — NOT RUN

## 5. Evidence rules for a future run

- Verbatim speech-output transcript is the evidence artifact; keep it exact and permissioned.
- Paired observations target n ≥ 24 and five think-alouds — all currently `NOT RUN`.
- An unrun regression check is `NOT RUN`, never `PASS`.
- No badge, conformance claim or result is issued from automation alone.

## 6. Current state of this runbook

**NO MEASUREMENT — NOT PROVEN.** No Guidepup driver installed, no AT run, no command executed, no transcript captured, no measurement taken. **Cost: 0.**
