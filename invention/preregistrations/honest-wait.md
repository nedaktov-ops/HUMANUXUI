<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **PLANNING ONLY — NOT PROVEN — Wave 2 may not start until GATE-1 is green**

# Preregistration P2 — Honest wait (real work, real steps, real cancel)

**Cost: 0** · **Status:** preregistered plan only. No prototype exists; no number below is a measured result; no ship claim is made.
**Authority:** bible §7 action 2.2; `governance/next-steps/05-invention-programme.md` (N05) §1, §3 P2, §4, §5.
**Date:** 2026-11-29 · **Author:** Planning Agent L-2.

> Written **before** any prototype, as N05 §1 rule 1 requires. Every finding ID cited below is a pre-existing row in the certified corpus; this page adds no research. If a field is blank at measurement time, the claim tied to it is **withdrawn**, not softened (N05 §4). Nothing here may advance GATE-1 or begin Wave 2.

---

## 1. Hypothesis

Replacing an indeterminate spinner with a truthful account of the system's **actual** work, its **real** ordinal step, and a **working cancel** reduces felt wait and uncertainty and improves time calibration — without faking progress, inventing steps, shortening real work, or distorting elapsed-time cues.

## 2. Certified finding(s) — file / finding ID / confidence

| Finding ID | File | Certified confidence (as labelled in source) | Role in this preregistration |
| --- | --- | --- | --- |
| `P19` f17 — Endowed progress / archetypal fake progress | `psychology-research/P19-waiting-time-perception.md` | **HIGH** (field experiment plus lab studies; ethical red flag, reported as a warning not a recommendation) | Primary stated finding and **hard ban**: no invented progress, phantom steps or unearned badges. |
| `P19` f13 — Progress indicators: preference and perceived duration diverge | same file | **HIGH** (three peer-reviewed experiments; lab task, short waits) | Information-rich feedback is preferred even when it does not shorten felt duration. |
| `P19` f24 — "Time flies when you're having fun" is a two-way inference | same file | **MEDIUM** (meta-analytic moderation by paradigm and measure) | Do not distort time cues to fake delight. |
| `P19` f7 — Boredom and slowed felt time | same file | **MEDIUM** (theory plus supporting studies; large individual differences) | Mechanism for why blind waiting hurts. |
| `P15` f4 — Legible state changes | `psychology-research/P15-visual-perception.md` | **HIGH** (peer-reviewed, foundational, robust paradigm; caveat: laboratory flicker paradigms may under- or over-state real-world effect sizes) | Supporting: make the real state change visible. |

The N05 §5.3 negative control below is the operational test of f17's ban; a timer-driven bar that advances without state is deception and is never a shipped arm.

## 3. Baseline

Current indeterminate spinner on the real DOI-resolution step (Crossref → OpenAlex → PubMed), 3–8 s, same task, same position in the counterbalanced order. Before prototype code, capture from raw logs: (a) measured latency per trial, (b) participant's estimated wait, (c) unexplained dead time (blind waiting with no information), (d) correct metadata retrieved, (e) completion rate, (f) "I knew what was happening" and "I felt stuck waiting" 7-pt items, (g) PANAS-NA, (h) cancel-integrity failures, (i) count of unverifiable progress claims.

## 4. Target (primary) metric

- **Primary:** calibration error = |estimated wait − measured wait| ÷ measured wait. Target **≤25%** (baseline typically ≥50% per N05 §3 P2 — the actual baseline value must be measured, not assumed).
- **100×-eligible companion:** unexplained dead time, not total wait (N05 §4 family 2).
- **Comprehension guardrail:** ≥90% can name what the system is doing; zero unverifiable progress claims in audit.
- **Calm guardrail:** ≥0.4 SD better than control on the calm composite (project-defined proxy, not a validated scale).
- **Integrity guardrail:** cancel works in 100% of trials with no corrupt state.

## 5. Ceiling and measurement resolution

| Metric | Ceiling | Measurement resolution as administered | 100× eligibility |
| --- | --- | --- | --- |
| Unexplained dead time | 0 s (natural zero) | 0.1 s from raw latency logs | Eligible under N05 §4 family 2 **only** if baseline has ≥60 s of blind waiting; `after ≤ baseline ÷ 100` |
| Total real work time | — (honest floor, not a target) | 0.1 s | **Not eligible** — must not shrink by faking progress; all remaining real steps are disclosed (f17) |
| Calibration error | 0% | 1 percentage point from logged estimates | Not in a N05 §4 family — report delta, not 100× |
| "Name what the system is doing" | 100% | one binary response per participant | **Not eligible** — bounded ceiling effect |
| Unverifiable progress claims | 0 (natural zero) | 1 counted event by the same audit rule in both arms | Eligible under family 1 only with ≥100 baseline events or a ≥30-day window |

If baseline blind waiting is <60 s, 100× is **not claimable**: report the absolute delta and effect size and say so explicitly. Real work time stays honest in every arm.

## 6. Sample — n ≥ 24 counterbalanced pairs

Within-subject counterbalanced A/B, **n ≥ 24 completed pairs** (N05 §5.2), real latency logged per trial. n ≥ 12 only with effect ≥1 SD, labelled **lower-confidence**. Panel composition recorded; no generalisation beyond it (WEIRD caveat, `P14` f1).

## 7. Five think-alouds

Five moderated think-aloud sessions per pattern, same task, same prompt set, verbatim with consent. Listen specifically for "I thought it was stuck", "it said almost done but it wasn't", and whether cancel is discovered unaided. Any claim of progress that cannot be derived from real system state is a severity-1 defect, not a comment.

## 8. Negative control

A deliberately bad arm: a fake progress bar advancing on a timer. Calibration, trust and the unverifiable-progress audit must flag it. If the negative control is **not** detected, the instrument is invalid and no P2 result is published until fixed (N05 §5.3).

## 9. Kill criterion

Kill P2 if any of: (a) disclosure increases anxiety (calm worse than the spinner); (b) any progress label cannot be derived from real system state; (c) cancel breaks operation integrity; (d) the pattern "works" only by shortening real work rather than making it honest; (e) calibration error fails to reach ≤25% after the single allowed repair iteration. Kill → publish the negative result; do not lower the bar (bible §7 action 2.2).

## 10. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23; N05 §0) — halt immediately and log an incident. Also halt if a participant reports being kept in the dark about a real step, or feels the cancel control was a placebo. A cancel that does not cancel in a real trial is both an integrity failure and a dignity violation.

## 11. Exact 100× publication rule (every required field)

N05 §4 mandatory publication line, copied verbatim:

> "100× on [named metric]: baseline [value, n, observation window, instrument] → after [value, n]; formula [formula applied]; ceiling [value]; independent re-audit [verdict, date]; unsampled/unmeasured components [list]."

Every field is mandatory:

1. **named metric** — here "unexplained dead time" is the only eligible candidate; never total wait or calibration error.
2. **baseline value, n, observation window, instrument** — all four, from raw latency logs.
3. **after value, n** — both, from raw logs.
4. **formula applied** — `after ≤ baseline ÷ 100` for the natural-zero dead-time family; bounded-score formula `(after − baseline) ÷ (ceiling − baseline) ≥ 0.99` **and** `after ≥ ceiling − 1` if a 0–100 calm score is ever claimed (requires ≥40 points headroom).
5. **ceiling** — 0 s for dead time; 100 for a bounded score.
6. **independent re-audit verdict, date** — CONFIRMED / NEEDS WORK, auditor distinct from author (N05 §5.4).
7. **unsampled / unmeasured components** — explicit list (e.g. waits outside the 3–8 s real step, non-DOI paths).

If **any** field is missing, the claim is **withdrawn**, not softened. Task success is never claimed at 100×. Where the baseline is below resolution or lacks a ≥60 s blind-wait window, write "100× not claimable" and report absolute delta + effect size. No denominator is shrunk by redefining dead time.

## 12. Analysis rule and non-goals

Analysis rule fixed before results: paired within-subject comparison from raw logs; latency + estimate captured per trial; cancel integrity checked per trial; one primary metric; no post-hoc metric switching. Not in scope: new literature, engagement/session-length KPIs, fake or endowed progress (f17 — hard ban), confetti, "almost done" claims, physiological data without separate consent, or a ship claim before GATE-2.
