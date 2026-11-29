<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **PLANNING ONLY — NOT PROVEN — Wave 2 may not start until GATE-1 is green**

# Preregistration P3 — Consent symmetry (equal yes, equal no, equal exit)

**Cost: 0** · **Status:** preregistered plan only. No prototype exists; no number below is a measured result; no ship claim is made.
**Authority:** bible §7 action 2.2; `governance/next-steps/05-invention-programme.md` (N05) §1, §3 P3, §4, §5.
**Date:** 2026-11-29 · **Author:** Planning Agent L-2.

> Written **before** any prototype, as N05 §1 rule 1 requires. Every finding ID cited below is a pre-existing row in the certified corpus; this page adds no research. If a field is blank at measurement time, the claim tied to it is **withdrawn**, not softened (N05 §4). Nothing here may advance GATE-1 or begin Wave 2.

---

## 1. Hypothesis

Giving reject equal prominence and equal clicks, separating purposes, and making withdrawal mirror granting (same place, same clicks, immediately real effect) raises comprehension, calm and dignity **without** destroying legitimate opt-in once value has been shown first. Symmetry must not kill the product: that is a guardrail, not a trade to be hidden.

## 2. Certified finding(s) — file / finding ID / confidence

| Finding ID | File | Certified confidence (as labelled in source) | Role in this preregistration |
| --- | --- | --- | --- |
| `P07` f22 — Consent under GDPR (coercion test) | `psychology-research/P07-persuasion-and-ethics.md` | **HIGH** (authoritative regulator guidance; caveat: legal guidance, jurisdiction-specific, not an effect study) | Primary stated finding: freely given, specific, informed, unambiguous; equal prominence; withdrawal as easy as granting. |
| `P17` f13 — Choice architecture of consent | `psychology-research/P17-trust-and-risk-psychology.md` | **HIGH** (80,000+ user field experiment; single German e-commerce site, absolute rates context-bound) | "The user clicked accept" is not meaningful consent when the interface engineered the click. |
| `P02` f7 — Status quo bias | `psychology-research/P02-decision-science.md` | **HIGH** (foundational, widely replicated; stronger for complex/low-knowledge decisions) | Defaults are never ethically neutral. |
| `P07` f12 — Sunk cost / escalation of commitment | `psychology-research/P07-persuasion-and-ethics.md` | **HIGH** (peer-reviewed and replicated; multiple mechanisms) | Ban sunk-cost "you have invested so much" at withdrawal. |
| `P25` f1 — Device presence / "mere presence" effect | `psychology-research/P25-anthropology-practice.md` | **HIGH** (two experiments; small lab dyads) | Presence is not permission. |
| `P04` f25 — Engagement-optimised products undermine autonomy | `psychology-research/P04-motivation.md` | **MEDIUM** (synthesis, not a direct causal test — treat as design hypothesis) | The "whose goal?" test (psych playbook §9 A2). |

No confidence label is upgraded by this document. `P07` f22 is legal guidance, not a clinical or conformance certification; no compliance badge is claimed here.

## 3. Baseline

Conventional accept-heavy consent banner on the same flow, same value-first ordering, same position in the counterbalanced order. Before prototype code, capture: (a) comprehension — correct statement of what was agreed, (b) accept vs reject click counts and relative prominence, (c) clicks to withdraw vs clicks to grant, (d) withdrawal actually taking effect, (e) "I felt pressured to accept" 7-pt + PANAS-NA, (f) "this was my decision, and I can undo it" 7-pt, (g) opt-in rate after value shown, (h) dark-pattern lint hits, (i) 7-day regret.

## 4. Target (primary) metric

- **Primary behavioural:** comprehension ≥90% correct statement of what was agreed; withdrawal takes real effect in 100% of trials.
- **Symmetry:** reject ≤ +1 click vs accept; withdrawal clicks ≤ grant clicks.
- **Dignity:** ≥4/5 participants score ≥6/7 on "this was my decision, and I can undo it".
- **Calm guardrail:** "I felt pressured to accept" improvement with PANAS-NA, as a bounded 0–100 composite proxy (not a validated scale).
- **Product guardrail:** opt-in does not fall >10 pp vs baseline after value-first framing.
- **Lint guardrail:** zero dark-pattern lint hits.

## 5. Ceiling and measurement resolution

| Metric | Ceiling | Measurement resolution as administered | 100× eligibility |
| --- | --- | --- | --- |
| Asymmetry clicks / pre-ticked optional purposes / lint hits | 0 (natural zero) | 1 counted event by the same lint/audit rule in both arms | Eligible under N05 §4 family 1 **only** with ≥100 counted events or a ≥30-day baseline window; `after ≤ baseline ÷ 100` |
| Calm / dignity / comprehension (0–100) | 100 | 7-pt items → 1 category ≈ 14.3 points on 0–100; comprehension → 1 binary response | Eligible under family 3 **only** if baseline headroom ≥40 points; otherwise report delta + effect size |
| Opt-in rate | 100% | 1 binary decision per participant | **Not eligible** — bounded ceiling effect; −10 pp guardrail governs |

Never claim 100× on opt-in, task success or a bounded score with <40 points of headroom. No denominator may be shrunk by redefining an asymmetry event.

## 6. Sample — n ≥ 24 counterbalanced pairs

Within-subject counterbalanced A/B, **n ≥ 24 completed pairs** (N05 §5.2), plus 7-day follow-up. n ≥ 12 only with effect ≥1 SD, labelled **lower-confidence**. Panel composition recorded; no generalisation beyond it (WEIRD caveat, `P14` f1).

## 7. Five think-alouds

Five moderated think-aloud sessions, same task, same prompt set, verbatim with consent. Listen for "I didn't realise I could say no", "I couldn't find where to undo it", and any sense that declining would cost something. Any such report is logged as a dignity defect, not averaged into the primary score.

## 8. Negative control

A deliberately bad arm: accept-heavy banner with a pre-ticked optional purpose. The pressure/dignity items and the dark-pattern lint must flag it. If the negative control is **not** detected, the instrument is invalid and no P3 result is published until fixed (N05 §5.3; N05 §3 P3).

## 9. Kill criterion

Kill P3 if any of: (a) comprehension <70% after the single allowed repair iteration → stop and publish failure; (b) withdrawal is not immediate and real; (c) asymmetry reappears via pre-ticked defaults or hidden purposes; (d) opt-in collapses >10 pp with no compensating trust gain; (e) comprehension <90% with no repair possible within the one allowed iteration. Kill → publish the negative result as a learning; do not lower the bar.

## 10. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23; N05 §0) — halt immediately and log an incident. Additional instant stops: a participant feels pressured to accept, cannot undo a decision, or discovers a hidden purpose. A "withdraw" control that does not actually stop or remove data is both an integrity failure and a dignity violation.

## 11. Exact 100× publication rule (every required field)

N05 §4 mandatory publication line, copied verbatim:

> "100× on [named metric]: baseline [value, n, observation window, instrument] → after [value, n]; formula [formula applied]; ceiling [value]; independent re-audit [verdict, date]; unsampled/unmeasured components [list]."

Every field is mandatory:

1. **named metric** — e.g. "asymmetry clicks"; never opt-in rate or task success.
2. **baseline value, n, observation window, instrument** — all four, from raw logs and the lint rule.
3. **after value, n** — both, from raw logs.
4. **formula applied** — `after ≤ baseline ÷ 100` for natural-zero counts; bounded-score formula `(after − baseline) ÷ (ceiling − baseline) ≥ 0.99` **and** `after ≥ ceiling − 1` for 0–100 scores with ≥40 points headroom.
5. **ceiling** — 0 for defect counts; 100 for bounded scores.
6. **independent re-audit verdict, date** — CONFIRMED / NEEDS WORK, auditor distinct from author (N05 §5.4).
7. **unsampled / unmeasured components** — explicit list (e.g. purposes not shown in the panel, post-7-day regret).

If **any** field is missing, the claim is **withdrawn**, not softened. Task success and opt-in rate are never claimed at 100×. Where the baseline is below the ≥100-event / ≥30-day window or lacks 40 points of headroom, write "100× not claimable" and report absolute delta + effect size.

## 12. Analysis rule and non-goals

Analysis rule fixed before results: paired within-subject comparison from raw logs; click paths logged per trial; withdrawal effect verified from system state, not from the label; one primary metric; no post-hoc metric switching. Not in scope: new literature, a compliance or legal badge, pre-ticked boxes, "by continuing you agree", cookie walls, engagement KPIs, or a ship claim before GATE-2.
