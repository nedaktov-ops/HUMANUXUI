<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-04-20261129 -->

# UNVALIDATED PROTOTYPE — NOT A CLAIM

# Pattern P4 — Blameless error recovery

**Status:** NOT PROVEN (offline fixtures). This page is an implementation contract for a
runnable composition of existing primitives; it is not a result, not a ship report and not a
gate advance. Engine status stamp: `STAMP` in `engine/js/runtime.js`, rendered by the lab
module at mount time. No outcome field on this page is filled in.

**Provenance:** named follow-on in `invention/BACKLOG.md` ("Blameless error recovery") and
psych playbook §9 rule 11, commissioned for implementation by `MOONSHOT-BUILD-PLAN.md` §M-04
as the first follow-on. **A full preregistration in the required-field format is still
pending an owner decision and is not supplied by this page.** Findings below were resolved
against `canon/data/findings.jsonl` (each ID present, confidence copied as labelled).

---

## 1. Hypothesis

When a failure occurs, attributing it to a specific changeable **system condition** rather than
to the person, preserving the user's input verbatim, and offering one clear next action with a
working sandbox/undo path before any blocking will support recovery without shame or data
loss. This is a design hypothesis carried from the backlog and playbook rule 11; it is not a
preregistered hypothesis and no effect is asserted.

## 2. Canon finding IDs (verified present in `canon/data/findings.jsonl`)

| Finding ID | Certified confidence (as labelled in source) | Role |
| --- | --- | --- |
| `P18-F01` | HIGH | An error is usually the consequence of system conditions, not the cause of an accident. |
| `P18-F06` | HIGH | Feedback is not reliably beneficial; a substantial share of feedback interventions reduced performance. |
| `P18-F16` | HIGH | Reactions to failure depend on attribution: controllable, unstable causes sustain persistence and hope. |
| `P18-F07` | HIGH | Feedback that changes thinking or behaviour is nonevaluative, supportive, timely and specific. |

No confidence label is upgraded here. No new ID, DOI or status upgrade is introduced.

## 3. Mechanism (composition, not a new primitive)

Lab module: `labs/interaction-lab/patterns/p4-blameless-error-recovery.js`. It imports existing
primitives and composes them; it copies no primitive body and invents no recovery state.

1. **Condition attribution.** `blamelessError({ condition, nextAction, input })` from
   `engine/js/index.js` supplies `attribution: 'condition'`, `personBlame: false`, the preserved
   input and exactly one next action. The message names the condition, never a person.
2. **Working recovery paths.** `recoveryGuarantee({ condition, input, actions, recurring })`
   is composed in so that a sandbox and an undo action always exist *before* any blocking,
   with no input loss; a recurring condition escalates to a human without blame.
3. **Rendering.** An `aria-live="assertive"` alert region, one next-action button, a preserved
   input field, and buttons wired to the primitive's own `run()` functions — all via
   `textContent` on caller-supplied roots, with the engine stamp line. No network, no analytics,
   no clock, no auto-redirect, no gamified points.
4. **Detection surface.** `detectBad(message, recovery)` flags `person-blame`,
   `input-lost`, `blocking-before-undo`, `no-working-action` and `wrong-attribution`.
   `mount()` returns `{ result, element, control, bad, reasons, stamp }`.

## 4. Negative control

**Control arm name:** `person-blame` (barrel `CONTROL_ARMS.blamelessError`).
Mounted only when the lab passes `control: true`; never mounted by default.

The control imports `blamelessErrorControl` from
`engine/js/primitives/blameless-error.js` and `recoveryGuaranteeControl` from
`engine/js/primitives/recovery-guarantee.js`. It blames the person, discards the input, blocks
before offering undo and exposes no working action. Detection: `detectBad` returns `bad: true`
with the corresponding reasons above. If this arm were detected as good, the instrument would
be invalid and no result would be published.

## 5. Measurement fields — ALL EMPTY

| Field | Value |
| --- | --- |
| Named metric | *(empty — to be fixed by a future preregistration)* |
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

No baseline, after-value, effect size, sample count or participant is recorded here. Because
no preregistration exists yet, no publication line is claimable for this pattern. No
measurement command is run.

## 6. Kill criterion — pending full preregistration

No preregistered kill criterion exists for this follow-on; the backlog's condition to advance
requires one before any measurement. Candidate kill conditions carried from playbook rule 11
and the backlog (design hypotheses, not preregistered decisions): person-blaming copy reaches
the real arm; user input is lost; blocking occurs before a working undo; a recurring condition
fails to escalate to a human; or a claim is made without a full preregistration. Kill → publish
the negative result as a learning; do not lower the bar.

## 7. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23), not a
sentiment to be averaged away: immediate halt, incident recorded, re-review before any further
session. Additional instant stops: a participant is blamed for the failure, loses their input,
or is blocked with no reversible path.

## 8. Status stamp

`UNVALIDATED PROTOTYPE — NOT A CLAIM` (this page) ·
`NOT PROVEN (offline fixtures)` (status line) ·
engine stamp `STAMP` in `engine/js/runtime.js`, rendered by the lab module.
No gate is advanced by this page.
