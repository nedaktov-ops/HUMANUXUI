<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-04-20261129 -->

# UNVALIDATED PROTOTYPE — NOT A CLAIM

# Pattern P5 — Competence-adaptive depth dial

**Status:** NOT PROVEN (offline fixtures). This page is an implementation contract for a
runnable composition of existing primitives; it is not a result, not a ship report and not a
gate advance. Engine status stamp: `STAMP` in `engine/js/runtime.js`, rendered by the lab
module at mount time. No outcome field on this page is filled in.

**Provenance:** named follow-on in `invention/BACKLOG.md` ("Competence-adaptive depth dial")
and psych playbook §9 rule 14, commissioned for implementation by `MOONSHOT-BUILD-PLAN.md`
§M-04 as the second follow-on. **A full preregistration in the required-field format is still
pending an owner decision and is not supplied by this page.** Findings below were resolved
against `canon/data/findings.jsonl` (each ID present, confidence copied as labelled).

---

## 1. Hypothesis

A worked example before an empty form, an annotation layer that fades on **demonstrated**
success, and a user-controlled detail dial will fit both novices and more experienced users
without assuming expertise from self-report. The crossover point must be measured, not
assumed; no advantage is asserted here. This is a design hypothesis carried from the backlog
and playbook rule 14, not a preregistered hypothesis.

## 2. Canon finding IDs (verified present in `canon/data/findings.jsonl`)

| Finding ID | Certified confidence (as labelled in source) | Role |
| --- | --- | --- |
| `P09-F11` | HIGH (expertise reversal; caveat: crossover depends on task and measure) | What helps a novice can harm a more experienced person; one fixed depth cannot fit all. |
| `P09-F14` | MEDIUM (tutor support synthesis) | Support fades as competence is demonstrated. |
| `P01-F23` | HIGH (domain-specific chunking) | Expertise is domain-specific, so depth must not be inferred from a global label. |

No confidence label is upgraded here. No new ID, DOI or status upgrade is introduced.

## 3. Mechanism (composition, not a new primitive)

Lab module: `labs/interaction-lab/patterns/p5-competence-adaptive-depth-dial.js`. It imports
existing primitives and composes them; it copies no primitive body and invents no expertise
score.

1. **Adaptive depth.** `adaptiveDepth({ demonstrated, level })` from `engine/js/index.js`
   supplies `workedExampleFirst`, `depth`, `fade` on demonstrated success, a user-controlled
   dial, and persistent sensory/motion/density settings with OS defaults. The dial is real:
   changing it re-calls the primitive with the new `level`; nothing is forced.
2. **Concrete scent.** `informationScent({ labels, targets, context })` is composed in so that
   the dial and worked-example labels name their destinations concretely and exactly one
   salient action is declared per view — no vague "more" label, no hidden destination.
3. **Rendering.** A worked-example region shown first while undemonstrated, an annotation layer
   whose fade state is written as `data-fade` (decorative motion only, respecting the engine's
   reduced-motion rule), a dial input wired to `adaptiveDepth`, and the engine stamp line — all
   via `textContent` on caller-supplied roots. No network, no analytics, no clock, no points.
4. **Detection surface.** `detectBad(depth, demonstrated)` flags `dial-not-user-controlled`,
   `no-fade-on-demonstrated-success`, `forced-settings` and `settings-not-persistent`.
   `mount()` returns `{ result, element, control, bad, reasons, stamp }`.

## 4. Negative control

**Control arm name:** `fixed-depth-no-fade` (barrel `CONTROL_ARMS.adaptiveDepth`).
Mounted only when the lab passes `control: true`; never mounted by default.

The control imports `adaptiveDepthControl` from
`engine/js/primitives/adaptive-depth.js`. It ignores the demonstrated flag and the user dial,
fixes depth at its maximum, never fades annotations and forces sensory/motion/density settings
with no persistence. Detection: `detectBad` returns `bad: true` with the corresponding reasons
above. If this arm were detected as good, the instrument would be invalid and no result would
be published.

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
requires one before any measurement. Candidate kill conditions carried from playbook rule 14
and the backlog (design hypotheses, not preregistered decisions): expertise is assumed from a
self-report label; the dial is ignored or forced; annotations never fade after demonstrated
success; the crossover point is asserted rather than measured; or a claim is made without a
full preregistration. Kill → publish the negative result as a learning; do not lower the bar.

## 7. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23), not a
sentiment to be averaged away: immediate halt, incident recorded, re-review before any further
session. Additional instant stops: a participant is labelled incompetent by the interface,
cannot control the detail dial, or has sensory/motion preferences overridden.

## 8. Status stamp

`UNVALIDATED PROTOTYPE — NOT A CLAIM` (this page) ·
`NOT PROVEN (offline fixtures)` (status line) ·
engine stamp `STAMP` in `engine/js/runtime.js`, rendered by the lab module.
No gate is advanced by this page.
