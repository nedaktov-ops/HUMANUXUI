<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **PLANNING ONLY — NOT PROVEN — Wave 2 may not start until GATE-1 is green**

# Commissioning brief G3 — Clinical / behavioural addiction and problematic technology use

**Cost: 0** · **Status:** brief only. No scan run, no prototype built, no result, no ship claim.
**Authority:** bible §7 action 2.1; `governance/next-steps/05-invention-programme.md` (N05) §2 G3, §1, §5; PSYCHOLOGY-FINAL-REPORT §10.1 gap 3, §9 B; ADR §D4 banned classes (no clinical badge).
**Date:** 2026-11-29 · **Author:** Planning Agent L-2.

> Findings cited are pre-existing certified rows; this brief adds no research. This is a **design hypothesis, not a clinical treatment claim**. Clinician review is required; five think-alouds and n ≥ 24 pairs are required if and when Wave 2 is green. Nothing here may advance GATE-1 or begin Wave 2.

---

## 1. Hypothesis

An **exit-first** interaction — visible stop point, frictionless leave, digest-by-default, no variable rewards, plus one self-audit prompt at a natural boundary ("are you using this, or is it using you?") — reduces compulsion indicators over 7 days without reducing task success.

## 2. Certified findings — IDs + confidence tags

| Finding ID | File | Confidence tag (as certified) | Caution carried forward |
| --- | --- | --- | --- |
| `P05` f21 — Habit ↔ compulsion ethical boundary | `psychology-research/P05-habit-and-behaviour-change.md` | **HIGH** (authoritative peer-reviewed review; caveat: it concerns *drug* addiction — software application is a mechanistic analogy, not proof apps cause addiction) | Never optimise for compulsion. |
| `P23` f7–f11 — Loot boxes and problem-gambling severity | `psychology-research/P23-play-gamification.md` | as labelled in source (**associated**, precautionary ban; no causal claim; downgrade preserved) | Do not upgrade association to causation. |
| `P21` f14–f18 — Digital-wellbeing associations | `psychology-research/P21-wellbeing-stress-digital-overload.md` | small/inconsistent; **f17 explicitly downgraded**; f18 is an **HIGH** RCT (short duration, convenience sample) | No universal night-mode mandate; batch checking is the causal-supported move. |
| `P13` f20 — Adolescent vulnerability to reward-heavy design | `psychology-research/P13-developmental-lifespan-psychology.md` | **HIGH** (peer-reviewed review; group-average pattern, "immature brain" narrative over-generalised) | Minors excluded from first test; separate guarded variant later. |
| `P10` f2 — Wanting ≠ liking | `psychology-research/P10-neuroscience-of-interaction.md` | **HIGH** (animal-model causal core) | Success is not engagement. |
| `P04` f25 — Engagement-optimised products undermine autonomy | `psychology-research/P04-motivation.md` | **MEDIUM — synthesis, not a direct causal test** | Test it; do not assert it. |

No tag is upgraded here; the downgrade on `P21` f17 and the non-causal reading of `P23` f7–f11 are preserved.

## 3. One-pass 4-hour corpus scan cap

**One pass, 4 hours maximum, existing corpora only** (`canon/`, `research/`, `psychology-research/`, `future-stack/`). The scan may only confirm the IDs, confidence tags and the explicit gap that no dedicated clinician-informed treatment of problematic use exists in the corpus. No new literature, no "research more" status update (N05 §0, §6). The cap is not extended.

## 4. Prototype scope

One flow with an explicit "done" boundary, no infinite scroll, no red badges, digest-by-default delivery, a working pause that really pauses, and the self-audit prompt placed only after a save/between steps (`P20` f1, f6, f11). **Clinician advisor reviews all copy and escalation wording before any session.** Minors are excluded from the first test and receive a separate guarded variant later. A clinician-reported severe self-report triggers referral language, not a design tweak.

## 5. Measurement

- Task success: completion accuracy and abandonment; non-inferiority −5 pp.
- Calm: PANAS-NA + "felt unable to stop / felt nagged" items; project-defined proxy.
- Dignity: autonomy/competence/relatedness probe from `P04` f1–f2; "felt manipulated" as severity-1 defect.
- Primary behavioural: unprompted repeat opens and check frequency at 7 days vs baseline (target −30%), plus "would I accept being nudged this way?" post-choice test (`P07` f17–f18).
- Sample: **n ≥ 24 paired sessions**, 7-day diary subset, **5 think-alouds** per pattern.
- Negative control: an exit-first skin that secretly adds friction to the user's goal — the task-success and dignity measures must flag it (N05 §5.3).
- Dark-pattern lint pass must verify zero variable-ratio or streak-loss mechanics.

## 6. Acceptance

≥30% reduction in unprompted repeat checks at 7 days; zero variable-ratio/streak-loss mechanics; task success within −5 pp; no dignity regression; self-audit prompt understood as supportive by ≥4/5 in interviews. Clinician sign-off on copy and escalation wording recorded before sessions. No number published without sample size, date and certification status.

## 7. Kill

Task success drops >5 pp; the prompt is experienced as nagging (dignity drop); the effect comes only from hiding content or adding friction to the user's goal; **any claim that the prototype "treats addiction" appears in copy (immediate halt)**; negative control not detected. **Ethics stop condition:** severe self-report → refer, pause testing for that participant, re-review with the clinician. Kill → publish the negative result as a learning.

## 8. Independent-audit requirement (per domain)

Before any G3 claim is published, an **independent auditor distinct from the author** checks: (a) each finding ID resolves with its original confidence label, including the preserved downgrades; (b) before/after numbers recompute from raw logs; (c) any 100× formula follows N05 §4 with all required fields (note: 7-day check counts below the ≥100-event floor are **below measurement resolution** — report −30%, and say 100× is not claimable); (d) the negative control was detected; (e) instrument licences/attributions recorded; (f) certification status and date published; (g) clinician review of copy/escalation actually occurred. Verdict CONFIRMED / NEEDS WORK (N05 §5.4).

## 9. Bans / non-goals

No clinical treatment claim, no clinical badge, no diagnosis, no advice to stop medication or treatment; no causal claim from `P23` f7–f11 or the downgraded `P21` f17; minors excluded from first test; no new research deliverable consuming a sprint day; no shipped artefact before GATE-2.
