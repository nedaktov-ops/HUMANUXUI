<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **PLANNING ONLY — NOT PROVEN — Wave 2 may not start until GATE-1 is green**

# Preregistration P1 — Calm completion (a real ending, not a next hook)

**Cost: 0** · **Status:** preregistered plan only. No prototype exists; no number below is a measured result; no ship claim is made.
**Authority:** bible §7 action 2.2; `governance/next-steps/05-invention-programme.md` (N05) §1, §3 P1, §4, §5.
**Date:** 2026-11-29 · **Author:** Planning Agent L-2.

> Written **before** any prototype, as N05 §1 rule 1 requires. Every finding ID cited below is a pre-existing row in the certified corpus; this page adds no research. If a field is blank at measurement time, the claim tied to it is **withdrawn**, not softened (N05 §4). The gate named in the banner is GATE-1; nothing here may advance it or begin Wave 2.

---

## 1. Hypothesis

After a real save/verification, one screen offering **≤3 factual statements** ("what changed", "what is saved", "what you may do next") plus an explicit user-chosen stop will raise felt completion and calm and improve 48-hour unaided recall of the outcome, **without** forcing or blocking a genuinely required next step. Beauty that hides friction and any "done" that fires before the save completes are excluded by construction.

## 2. Certified finding(s) — file / finding ID / confidence

| Finding ID | File | Certified confidence (as labelled in source) | Role in this preregistration |
| --- | --- | --- | --- |
| `P03` f22 — Peak-end rule / duration neglect | `psychology-research/P03-emotional-psychology.md` | **HIGH** (classic plus replication/extensions; caveat: describes retrospective memory, not moment-to-moment welfare) | Primary stated finding: engineer the final moment and remove sharp negative peaks. |
| `P19` f6 — Duration neglect | `psychology-research/P19-waiting-time-perception.md` | **MEDIUM** (robust in lab/clinical work but context-dependent) | Supporting: remembered quality is not the average of each second. |
| `P24` f5 — Story schema / explicit "done" | `psychology-research/P24-narrative-and-meaning.md` | **HIGH** (foundational, experimentally tested; limit: simple stories, not software — file itself rated MEDIUM VALUE in PSYCHOLOGY-FINAL-REPORT §10.2) | Supporting: give the flow a legible resolution. |
| `P21` f7 — Recovery Experience Questionnaire | `psychology-research/P21-wellbeing-stress-digital-overload.md` | **HIGH** (validated, total N=930; self-report, not physiological recovery) | Supporting: a "done" state can be a first-class recovery state. |
| `P18` f5 — Post-error slowing / do not rush recovery | `psychology-research/P18-error-feedback-learning.md` | **HIGH** (peer-reviewed review; magnitude varies with task) | Guardrail: no pressure at the completion boundary. |

No confidence label above is upgraded by this document. Where a source is contested, the prototype result — not the literature — would decide (N05 §1 rule 3).

## 3. Baseline

The current plain save/verification artefact in the repo, run with the **same task** and shown in the **same position in the counterbalanced order**. Baseline is captured from that artefact before prototype code; it is not estimated here. Required baseline records before any comparison: (a) proportion who correctly state what was saved, (b) completion time, (c) recovery-action count, (d) PANAS-NA and the "I felt rushed" 7-pt item, (e) 48 h unaided recall, (f) count of false-done states by the false-done audit rule.

## 4. Target (primary) metric

- **Primary, bounded experience score:** calm composite (PANAS-NA plus "I felt rushed", normalised 0–100). It is a **project-defined proxy**, not a validated "calm" scale (N05 §5.1; no validated dedicated calm instrument exists). Target: PANAS-NA ≥ 0.4 SD lower than control.
- **Co-primary behavioural:** ≥90% state the saved outcome correctly; ≥80% choose to stop when offered a stop (proves the ending is not coercive).
- **Memory guardrail:** 48 h unaided recall non-inferior or better than baseline.
- **Task-success guardrail:** no drop >5 pp vs baseline; no dark-pattern lint hits.

## 5. Ceiling and measurement resolution

| Metric | Ceiling | Measurement resolution as administered | 100× eligibility |
| --- | --- | --- | --- |
| Calm composite (0–100) | 100 | 7-pt situation items → 1 category ≈ 14.3 points on the 0–100 normalisation; PANAS-NA mean → 0.1 unit on its 10–50 range | Eligible **only** if baseline headroom ≥40 points (N05 §4 family 3) |
| "State outcome correctly" / "choose to stop" | 100% | one binary decision per participant (1 response) | **Not eligible** — bounded at 100%, ceiling effect |
| 48 h recall | 100% | one scored response per participant | **Not eligible** |
| False-done states (negative-control and audit counts) | 0 (natural zero) | 1 counted event by the same lint/audit rule in both arms | Eligible under N05 §4 family 1 only with ≥100 counted events or a ≥30-day observation window in baseline |

If baseline headroom is <40 points, 100× is **not claimable** for calm: report the absolute delta and effect size and say so explicitly (N05 §4). No denominator may be shrunk by redefining a defect.

## 6. Sample — n ≥ 24 counterbalanced pairs

Within-subject counterbalanced A/B, **n ≥ 24 completed pairs** (N05 §5.2). n ≥ 12 is acceptable only with effect ≥1 SD and must then be labelled **lower-confidence**. Five think-aloud sessions are additional and do not substitute for the 24 pairs. Panel composition is recorded; findings are not generalised beyond that panel (WEIRD caveat, `P14` f1, N05 §5.2).

## 7. Five think-alouds

Five moderated think-aloud sessions per arm condition, with the same task and the same prompt set. Recorded verbatim with consent. Used to detect coercion, false "done" and fluency-mistaken-for-evidence; not averaged into the primary score. A participant who says the ending pressured them into a next step is logged as a dignity defect, not as sentiment.

## 8. Negative control

A deliberately bad arm: a "done" screen that fires **before the save actually completes**. The measurement must detect it in (a) the false-done audit, (b) calm/dignity items and (c) outcome-stating accuracy. If the negative control is **not** detected, the instrument is invalid and no P1 result is published until it is fixed (N05 §5.3).

## 9. Kill criterion

Kill P1 if any of: (a) a false "done" occurs in the real arm — system claims completion when work remains (instant kill); (b) abandonment of a genuinely required next step rises >5 pp; (c) the calm gain is achieved only by hiding real status; (d) task success drops >5 pp; (e) wow-style polish is mistaken for verified evidence in the independent audit. At most one repair iteration is allowed (bible §7 action 2.2; N05 §3). Kill → publish the negative result as a learning; do not lower the bar.

## 10. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23; N05 §0), not a sentiment to be averaged away. Immediate halt of that pattern, incident recorded, and re-review before any further session. Additional instant stops: a participant reports the ending decided for them what happens next, or the panel discovers a forced continuation they could not decline.

## 11. Exact 100× publication rule (every required field)

N05 §4 mandatory publication line, copied verbatim:

> "100× on [named metric]: baseline [value, n, observation window, instrument] → after [value, n]; formula [formula applied]; ceiling [value]; independent re-audit [verdict, date]; unsampled/unmeasured components [list]."

Every field is mandatory:

1. **named metric** — e.g. "unexplained dead time" or "calm composite 0–100"; never task success.
2. **baseline value, n, observation window, instrument** — all four, from raw logs.
3. **after value, n** — both, from raw logs.
4. **formula applied** — for defect counts / natural-zero metrics: `after ≤ baseline ÷ 100`; for bounded 0–100 scores: `gap closed = (after − baseline) ÷ (ceiling − baseline) ≥ 0.99` **and** `after ≥ ceiling − 1`.
5. **ceiling** — the numeric ceiling used in the formula.
6. **independent re-audit verdict, date** — CONFIRMED / NEEDS WORK, by an agent distinct from the author (N05 §5.4).
7. **unsampled / unmeasured components** — explicit list.

If **any** field is missing, the claim is **withdrawn**, not softened. Task success is never claimed at 100× (bounded at 100%; report error-rate reduction with an accurate label instead). Where a metric is below measurement resolution or lacks baseline headroom, write "100× not claimable" and report absolute delta + effect size. Numbers are compiled from raw logs and a deterministic summary script, never hand-typed (N05 §1 rule 5, §5.2).

## 12. Analysis rule and non-goals

Analysis rule fixed before results: paired within-subject comparison from raw logs; non-inferiority margin −5 pp; one primary metric per hypothesis; no post-hoc metric switching. Not in scope: new literature, a validated "calm" instrument, engagement/time-on-site as a success metric, animation >200 ms, auto-redirect, a "next task" CTA in the primary position, points, or a ship claim before GATE-2.
