<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED PROTOTYPE — NOT A CLAIM**

> **NO MEASUREMENT — NOT PROVEN.** This document is a fixed protocol to be followed *if and when* real AT sessions are scheduled. It has not been followed. No session, transcript, measurement or result exists.

**Cost: 0** · **Status:** promise to test, not a test. All targets below are unrun (`NOT RUN`).

# Real-AT test protocol (promise only)

## 1. Status and intent

This is a specification, not a record. It states what a future real-assistive-technology study would do. Running none of it, this file asserts nothing about the site. It does not establish conformance, an AT result, or a "human first" completion claim. No "WCAG AA achieved" badge and no "validated with AT" claim may be issued from this document or from automated checks alone.

Sources: `invention/briefs/G4-at.md` §4/§5/§6/§7/§9; `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §10.1 gap 4; `docs/user-test/{volunteer-call,consent,reciprocity}.md`.

## 2. Seats — five volunteers, by role only

Five unpaid volunteer AT co-designers who use their AT daily (G4 §4), recorded by session ID and role only — never by name. No seat is filled by an author of the corpus or of this protocol. An unfilled seat is logged `NOT RUN` and the artefact described as "untested with AT"; an assumption never fills it.

| Seat | Role | Atlas/AT focus | Status |
| --- | --- | --- | --- |
| S1 | Product/UX designer who reads documentation | Screen reader (NVDA / VoiceOver / Orca) | NOT RUN |
| S2 | Developer new to this repository (outsider) | Screen reader + keyboard-only | NOT RUN |
| S3 | Daily AT user, volunteer co-researcher | Primary AT + switch-access simulation | NOT RUN |
| S4 | Constrained device / low-bandwidth user | Screen reader under constrained conditions | NOT RUN |
| S5 | Neurodivergent person with lived experience, volunteer co-researcher | AT + reduced-motion / zoom settings | NOT RUN |

Consent and attribution (named / session ID / uncredited) are recorded per `consent.md`. Recording is a separate yes/no. Verbatim quotes are published only with permission. Reciprocity is acknowledgement or skill exchange only — no payment of any kind.

## 3. Fixed tasks (identical for every seat; all NOT RUN)

The same one flow used across the study, with NVDA + keyboard-only + switch-access simulation as the primary path, then a mouse check (G4 §4). Fixed tasks (from `volunteer-call.md`):

1. **Find** a catalogued entry and two findings. Primary path: screen reader + keyboard only; switch-access simulation where applicable; then mouse.
2. **Check** a finding by title, author and year.
3. **Describe** how you would submit a correction, as a dry run; think-aloud is optional and never scored.

Every task occurrence is recorded as `NOT RUN` in `session-log-template.md` until actually performed. Forced reliance on a sighted helper is logged as a failure, not a success.

## 4. Interaction conditions to cover (all NOT RUN)

- Screen reader: NVDA, VoiceOver and Orca, via Guidepup as a free/open-source driver (named only — not installed or run here).
- Keyboard-only navigation for every interactive element and user journey.
- Switch-access simulation.
- Zoom at 200% and 400%; no content overlap or horizontal scrolling.
- `prefers-reduced-motion`: verify motion respects the setting; reduced-motion rest state.
- ARIA live regions: observe whether status/error updates are announced without moving focus.
- No analytics, cookies, tracking or session replay are added for this study.

## 5. Measurement targets (defined, not measured — all NOT RUN)

| Measure | Target criterion (G4 §5/§6) | Observed |
| --- | --- | --- |
| Task success (AT vs mouse) | unaided gap ≤ 5 pp | NOT RUN |
| Time-on-task ratio | ≤ 1.5× | NOT RUN |
| Error recovery | without sighted help | NOT RUN |
| Dignity item ("treated as expected user") | ≥ 4 of 5 rate ≥ 6 of 7 | NOT RUN |
| Calm item ("had to fight the interface") + PANAS-NA | recorded, not averaged away | NOT RUN |
| Paired observations | n ≥ 24 where design permits | NOT RUN |
| Think-alouds | five | NOT RUN |

These are criteria to evaluate against a real log. No value above has been observed. Co-designer verbatims are evidence, not averaged sentiment.

## 6. Negative control (must be detected; NOT RUN)

A deliberately flawed variant with a **keyboard trap** and a **silent live region** is prepared as a non-default labelled arm. The completion and dignity measures must flag it. If the measures fail to flag the negative control, the study instrument is invalid. Current state: negative control `NOT RUN` — not built, not executed.

## 7. Dignity-violation stop condition

A dignity violation ("felt manipulated / ineffective / isolated", `P04` f3/f23) halts the pattern immediately as a **severity-1 defect**. Any participant needing sighted assistance to complete → not shippable. If AT co-designers cannot be recruited, stop and label the artefact "untested with AT" — do not publish an AT-validated claim from automated checks. If fixes degrade calm or dignity for other users, escalate to joint redesign, not a silent trade-off. No stop event has occurred; this is a rule, not an observation.

## 8. Two-reviewer confirmation and traceability (for a future run)

- Before any result is published, two reviewers confirm it, at least one independent of the author; verdict CONFIRMED / NEEDS WORK. No self-certification; ≥2 approvals, most-recent-push approver different from pusher.
- Each defect or gap is recorded with a stable **issue ID**, including "no issue found" rows.
- Each issue ID carries a named **regression check** for a future re-run. An unrun check is `NOT RUN`, never `PASS`.
- Independent audit must confirm: IDs resolve with original confidence labels; before/after numbers recompute from raw logs and AT transcripts; negative control was detected; instrument licences/attributions recorded; five co-designers actually participated unaided with consent records; and no conformance or clinical badge was issued.

## 9. Bans / non-goals (G4 §9)

No "WCAG AA achieved" badge, no AT-conformance claim, no "human first" completion claim, no axe-core/Lighthouse result relabelled as real-AT detection, no causal overclaim, no new research deliverable consuming a sprint day, no shipped artefact before GATE-2. A protocol is a promise to test, never the test itself.

**NO MEASUREMENT — NOT PROVEN. Cost: 0.**
