<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-04-20261129 -->

# UNVALIDATED PROTOTYPE — NOT A CLAIM

# Pattern P2 — Honest wait (real work, real steps, real cancel)

**Status:** NOT PROVEN (offline fixtures). This page is an implementation contract for a
runnable composition of existing primitives; it is not a result, not a ship report and not a
gate advance. Engine status stamp: `STAMP` in `engine/js/runtime.js`, rendered by the lab
module at mount time. No outcome field on this page is filled in.

**Provenance:** preregistration `invention/preregistrations/honest-wait.md` (written before
any prototype); implemented here under `MOONSHOT-BUILD-PLAN.md` §M-04. Findings below were
resolved against `canon/data/findings.jsonl` (each ID present, confidence copied as labelled).

---

## 1. Hypothesis

Replacing an indeterminate spinner with a truthful account of the system's **actual** work,
its **real** ordinal step, and a **working cancel** reduces felt wait and uncertainty and
improves time calibration — without faking progress, inventing steps, shortening real work,
or distorting elapsed-time cues.

*(Copied from the preregistration §1. The hypothesis stays a hypothesis until measured.)*

## 2. Canon finding IDs (verified present in `canon/data/findings.jsonl`)

| Finding ID | Certified confidence (as labelled in source) | Role |
| --- | --- | --- |
| `P19-F17` | HIGH (field experiment plus lab studies; ethical red flag, reported as a warning not a recommendation) | Primary stated finding and hard ban: no invented progress, phantom steps or unearned badges. |
| `P19-F13` | HIGH (three peer-reviewed experiments; lab task, short waits) | Information-rich feedback is preferred even when it does not shorten felt duration. |
| `P19-F24` | MEDIUM (meta-analytic moderation by paradigm and measure) | Do not distort time cues to fake delight. |
| `P19-F07` | MEDIUM (theory plus supporting studies; large individual differences) | Mechanism for why blind waiting hurts. |
| `P15-F04` | HIGH (peer-reviewed, foundational, robust paradigm; caveat: laboratory flicker paradigms may under- or over-state real-world effect sizes) | Make the real state change visible. |

No confidence label is upgraded here. The negative control below is the operational test of
the f17 ban; a timer-driven bar that advances without state is deception and is never a
shipped arm.

## 3. Mechanism (composition, not a new primitive)

Lab module: `labs/interaction-lab/patterns/p2-honest-wait.js`. It imports existing primitives
and composes them; it copies no primitive body and invents no work units.

1. **Work-based progress.** `honestProgress({ units, completed })` from
   `engine/js/index.js` supplies `value`, `max` and the label. `completed` comes only from the
   caller-supplied `report()`; the module never reads a clock and never fills the bar from
   elapsed time. The primitive's label names the real ordinal step, including its stamp.
2. **Separate wait record.** `waitQuality({ start, end, usefulWork, ratingCollected })` keeps
   objective latency (caller timestamps) separate from the retrospective rating. A rating
   control is enabled only when `askedAfterCompletion === true`; a rating cannot be collected
   during the wait. Real work time is disclosed, never shortened.
3. **Working cancel.** The cancel button calls the `honestProgress` primitive's own `cancel()`,
   returning `{ cancelled: true, discarded: true }`. Partial work is discarded; no corrupt
   state is left behind by the pattern.
4. **Rendering.** `progress` element with `aria-valuenow`/`aria-valuemax`, an `aria-live` label,
   the stamp line, cancel and rating controls — all via `textContent` on caller-supplied roots.
   No network, no analytics, no timer, no confetti, no "almost done" claim.
5. **Detection surface.** `detectBad(progress, wait)` flags `timer-driven`,
   `fake-progress`, `early-rating` and `separate-measures-collapsed`. `mount()` returns
   `{ result, element, control, bad, reasons, stamp }`.

## 4. Negative control

**Control arm name:** `timer-driven` (barrel `CONTROL_ARMS.honestProgress`).
Mounted only when the lab passes `control: true`; never mounted by default.

The control imports `honestProgressControl` from
`engine/js/primitives/honest-progress.js` and `waitQualityControl` from
`engine/js/primitives/wait-quality.js`. It fills the bar from `elapsedMs / durationMs` alone
and reports fake progress with early rating. Detection: `detectBad` returns `bad: true` with
reasons `timer-driven`, `fake-progress` and (when a rating is requested before a terminal
timestamp) `early-rating`. If this arm were detected as good, the instrument would be invalid
and no result would be published.

## 5. Measurement fields — ALL EMPTY

| Field | Value |
| --- | --- |
| Named metric | *(empty — chosen at measurement time from the preregistration)* |
| Baseline value | *(empty)* |
| Baseline n | *(empty)* |
| Baseline observation window | *(empty)* |
| Baseline instrument | *(empty)* |
| After value | *(empty)* |
| After n | *(empty)* |
| Formula applied | *(empty)* |
| Ceiling | *(empty)* |
| Independent re-audit verdict | *(empty)* |
| Independent re-audit date | *(empty)* |
| Unsampled / unmeasured components | *(empty)* |

No baseline, after-value, effect size, sample count or participant is recorded here. The full
publication line stays as required fields in the preregistration (§11); a blank field means
the claim is withdrawn, not softened. No measurement command is run.

## 6. Kill criterion

Kill P2 if any of: (a) disclosure increases anxiety (calm worse than the spinner); (b) any
progress label cannot be derived from real system state; (c) cancel breaks operation
integrity; (d) the pattern "works" only by shortening real work rather than making it honest;
(e) calibration error fails to reach the preregistered target after the single allowed repair
iteration. Kill → publish the negative result; do not lower the bar.

## 7. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23) — halt
immediately and log an incident. Also halt if a participant reports being kept in the dark
about a real step, or feels the cancel control was a placebo. A cancel that does not cancel in
a real trial is both an integrity failure and a dignity violation.

## 8. Status stamp

`UNVALIDATED PROTOTYPE — NOT A CLAIM` (this page) ·
`NOT PROVEN (offline fixtures)` (status line) ·
engine stamp `STAMP` in `engine/js/runtime.js`, rendered by the lab module.
No gate is advanced by this page.
