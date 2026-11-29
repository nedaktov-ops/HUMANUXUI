<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **PLANNING ONLY — NOT PROVEN — Wave 2 may not start until GATE-1 is green**

# Commissioning brief G4 — Assistive technology in depth

**Cost: 0** · **Status:** brief only. No scan run, no prototype built, no result, no ship claim.
**Authority:** bible §7 action 2.1; `governance/next-steps/05-invention-programme.md` (N05) §2 G4, §1, §5; PSYCHOLOGY-FINAL-REPORT §10.1 gap 4, §10.2; `docs/user-test/{volunteer-call,consent,reciprocity}.md`.
**Date:** 2026-11-29 · **Author:** Planning Agent L-2.

> Findings cited are pre-existing certified rows; this brief adds no research. WCAG/NVDA references in the corpus are **not** evidence of tested conformance. No AT-conformance badge and no "human first" completion claim may be made from automated checks alone. Nothing here may advance GATE-1 or begin Wave 2.

---

## 1. Hypothesis

A flow co-designed screen-reader-first reaches task-success parity with the sighted mouse path and raises dignity. The current corpus cannot claim "human first" until real AT users confirm this; no AT session has been run in the corpus (`PSYCHOLOGY-FINAL-REPORT` §10.1.4; P12 honesty note).

## 2. Certified findings — IDs + confidence tags

| Finding ID | File | Confidence tag (as certified) | Caution carried forward |
| --- | --- | --- | --- |
| `P12` f2–f5 — difficulty lives in the mismatch | `psychology-research/P12-neurodiversity.md` | **f5 (majority-side accommodation): MEDIUM** (small experimental study; replication needed) | Change the majority, not the minority. |
| `P12` f16, f7, f14 — persistent per-user sensory settings from OS defaults | same file | as labelled in source | Settings, not one-off fixes. |
| `P12` f10 — no forced video-on / eye-contact | same file | as labelled in source | Remove forced sensory modes. |
| `P12` f8, f25 — detail and overview views | same file | as labelled in source | Do not "correct" local focus. |
| `P12` f11–f12 — variable capacity | same file | as labelled in source | Capacity is not a fixed trait. |
| NVDA as free open-source AT | `psychology-research/P12-neurodiversity.md` tools | tool listing, not a conformance finding | Real AT, not an axe-core proxy. |
| Path 03 Accessibility as the Default; Path 41.3 real AT testing | `research/FINAL-REPORT.md` §9.1 | as recorded in source | Research path, not a tested result. |

No tag is upgraded here. `P25` HIGH means canonical status/verifiability, not a replicated effect size (PSYCHOLOGY-FINAL-REPORT §10.2).

## 3. One-pass 4-hour corpus scan cap

**One pass, 4 hours maximum, existing corpora only** (`canon/`, `research/`, `psychology-research/`, `future-stack/`). The scan may only confirm the IDs, confidence tags and the honesty note that no AT session exists in the corpus. No new literature, no "research more" status update (N05 §0, §6). The cap is not extended.

## 4. Prototype scope

The same one flow as G1–G3, rebuilt with **NVDA + keyboard-only + switch-access simulation as the primary path**, then checked with mouse. This brief follows the commissioning instruction: **five volunteer (unpaid) AT co-designers who use AT daily**, recruited under the existing volunteer model (`docs/user-test/volunteer-call.md`: no payment, no remuneration, no gift card, no voucher, acknowledgement or skill exchange only — `reciprocity.md`). Consent and attribution choices (named / session ID / uncredited) are recorded per `consent.md`; verbatim quotes are published only with permission. An unfilled seat is logged NOT RUN, never replaced by an assumption. Any later decision to pay co-designers is an owner expenditure decision outside this Cost: 0 planning file.

## 5. Measurement

- Task success: unaided completion rate for AT users vs mouse baseline; gap ≤5 pp; time-on-task ratio ≤1.5×; error recovery without sighted help.
- Calm: post-task "I had to fight the interface" item + PANAS-NA; forced reliance on a sighted helper logged as a failure.
- Dignity: "I was treated as the expected user, not an exception" 7-pt; target ≥4/5 scoring ≥6.
- Verification: NVDA speech-output transcript captured as evidence; ARIA live regions checked; axe-core/pa11y-ci are **necessary but insufficient** (automation cannot prove usability).
- Participants: five volunteer AT co-designers; n ≥ 24 paired observations where the design permits; **5 think-alouds** per pattern. Co-designer verbatims are evidence, not averaged sentiment.
- Negative control: a keyboard-trap / silent-live-region variant that the completion and dignity measures must flag (N05 §5.3).

## 6. Acceptance

5/5 AT co-designers complete the task unaided; AT-vs-mouse success gap ≤5 pp; ≥4/5 rate dignity ≥6/7; zero blocking live-region/keyboard-trap defects; co-designers approve publication of their verbatim quotes. No conformance badge or "validated with AT" claim is published from automation alone.

## 7. Kill

Any participant needs sighted assistance to complete → not shippable. If real AT co-design cannot be recruited, **stop and label the artefact "untested with AT"** — do not publish an AT-validated claim from automated checks. If accessibility fixes degrade calm or dignity for other users, escalate to a joint redesign, not a silent trade-off. Dignity violation ("felt manipulated / ineffective / isolated", `P04` f3/f23) halts the pattern immediately as a severity-1 defect.

## 8. Independent-audit requirement (per domain)

Before any G4 claim is published, an **independent auditor distinct from the author** checks: (a) each finding ID resolves with its original confidence label; (b) before/after numbers recompute from raw logs and AT transcripts; (c) any 100× formula follows N05 §4 with all required fields; (d) the negative control was detected; (e) instrument licences/attributions recorded; (f) certification status and date published; (g) five volunteer co-designers actually participated unaided, consent/attribution records exist, and no conformance or clinical badge was issued. Verdict CONFIRMED / NEEDS WORK (N05 §5.4).

## 9. Bans / non-goals

No "WCAG AA achieved" badge, no AT-conformance claim, no "human first" completion claim, no axe-core/Lighthouse relabelling as real-AT detection (ADR §D4 ban), no causal overclaim, no new research deliverable consuming a sprint day, no shipped artefact before GATE-2.
