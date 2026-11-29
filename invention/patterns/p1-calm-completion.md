<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-04-20261129 -->

# UNVALIDATED PROTOTYPE — NOT A CLAIM

# Pattern P1 — Calm completion (a real ending, not a next hook)

**Status:** NOT PROVEN (offline fixtures). This page is an implementation contract for a
runnable composition of existing primitives; it is not a result, not a ship report and not a
gate advance. Engine status stamp: `STAMP` in `engine/js/runtime.js`, rendered by the lab
module at mount time. No outcome field on this page is filled in.

**Provenance:** preregistration `invention/preregistrations/calm-completion.md` (written before
any prototype); implemented here under `MOONSHOT-BUILD-PLAN.md` §M-04. Findings below were
resolved against `canon/data/findings.jsonl` (each ID present, confidence copied as labelled).

---

## 1. Hypothesis

After a real save/verification, one screen offering **≤3 factual statements** ("what changed",
"what is saved", "what you may do next") plus an explicit user-chosen stop will raise felt
completion and calm and improve 48-hour unaided recall of the outcome, **without** forcing or
blocking a genuinely required next step. Beauty that hides friction and any "done" that fires
before the save completes are excluded by construction.

*(Copied from the preregistration §1. The hypothesis stays a hypothesis until measured.)*

## 2. Canon finding IDs (verified present in `canon/data/findings.jsonl`)

| Finding ID | Certified confidence (as labelled in source) | Role |
| --- | --- | --- |
| `P03-F22` | HIGH (classic plus replication/extensions; caveat: describes retrospective memory, not moment-to-moment welfare) | Engineer the final moment; remove sharp negative peaks. |
| `P19-F06` | MEDIUM (robust in lab/clinical work but context-dependent) | Remembered quality is not the average of each second. |
| `P24-F05` | HIGH (foundational, experimentally tested; limit: simple stories, not software) | Give the flow a legible resolution. |
| `P21-F07` | HIGH (self-report, not physiological recovery) | A "done" state can be a first-class recovery state. |
| `P18-F05` | HIGH (peer-reviewed review; magnitude varies with task) | Guardrail: no pressure at the completion boundary. |

No confidence label is upgraded here. Where a source is contested, a later measurement — not
the literature — would decide.

## 3. Mechanism (composition, not a new primitive)

Lab module: `labs/interaction-lab/patterns/p1-calm-completion.js`. It imports the existing
primitives and composes them; it copies no primitive body and invents no state transition.

1. **Verification gate.** `verifiedCompletion({ write, readBack })` from
   `engine/js/index.js` is the only route to a done state. The pattern's ending panel is
   revealed only when the primitive returns `done === true && verified === true`; a failed
   write or a read-back mismatch keeps the state honest (`write-failed` / `pending`) and no
   stop control is offered.
2. **Boundary calm.** `adaptiveDepth({ demonstrated: done })` from the same barrel fades
   coaching annotation at the boundary once (and only once) verification succeeds. Motion is
   decorative and capped by the engine's own reduced-motion rule; no animation exceeds the
   engine budget, no auto-redirect, no points, no next-task call to action in the primary slot.
3. **Factual ending.** The caller supplies at most three factual strings; the module renders
   at most three, via `textContent` only, in an `aria-live` status region. The stamp line comes
   from the engine `STAMP`, not from pattern copy.
4. **User-chosen stop.** The single stop button calls the primitive's own `stop()`. Its
   result is `{ stopped: true, requires: null }` — the pattern cannot invent a forced next
   step, because the primitive does not expose one.
5. **Detection surface.** `detectBad(core, boundary)` reads the primitive results and flags
   `optimistic-done`, `done-before-verification` or `premature-fade`. The lab gets
   `{ result, element, control, bad, reasons, stamp }` from `mount()`.

No clock, no network, no analytics, no storage backend of its own: write/read-back are
caller-supplied adapters.

## 4. Negative control

**Control arm name:** `optimistic-done` (barrel `CONTROL_ARMS.verifiedCompletion`).
Mounted only when the lab passes `control: true`; never mounted by default.

The control uses `verifiedCompletionControl` from
`engine/js/primitives/verified-completion.js`. It declares `done: true` with
`verified: false` and `optimistic: true` without any read-back comparison. Detection:
`detectBad` returns `bad: true` with reasons `optimistic-done`,
`done-before-verification` (and `premature-fade` when the boundary faded without
verification). If this arm were ever detected as good, the instrument would be invalid and no
result would be published.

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

Kill P1 if any of: (a) a false "done" occurs in the real arm — the system claims completion
when work remains (instant kill); (b) abandonment of a genuinely required next step rises
beyond the preregistered margin; (c) the calm gain is achieved only by hiding real status;
(d) task success drops beyond the preregistered margin; (e) decorative polish is mistaken for
verified evidence in the independent audit. At most one repair iteration is allowed. Kill →
publish the negative result as a learning; do not lower the bar.

## 7. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23), not a
sentiment to be averaged away: immediate halt, incident recorded, re-review before any
further session. Additional instant stops: a participant reports the ending decided for them
what happens next, or a forced continuation they could not decline.

## 8. Status stamp

`UNVALIDATED PROTOTYPE — NOT A CLAIM` (this page) ·
`NOT PROVEN (offline fixtures)` (status line) ·
engine stamp `STAMP` in `engine/js/runtime.js`, rendered by the lab module.
No gate is advanced by this page.
