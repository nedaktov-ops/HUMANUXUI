<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Unvalidated prototypes (construction exception)

UNVALIDATED PROTOTYPE — NOT A CLAIM

> This page is a **packaging index** for the six artefacts permitted under the
> recorded construction exception (`40-OPERATIONS/CONSTRUCTION-EXCEPTION.md`,
> `40-OPERATIONS/CONSTRUCTION-PLAN.md` §2, packet C-07). It lists paths and
> honest status labels only. It publishes **no claim about the work**.
>
> Gate truth, copied and not re-assessed: **GATE-1 NOT GREEN** (0/5 volunteer
> sessions, `NOT RUN`; axe-core smoke only, `NOT PROVEN`), **GATE-2 blocked
> (0/6)**. Every artefact below is **UNVALIDATED / NOT PROVEN**. No "wow",
> "100×", "accessible", "validated" or conformance claim is made here.
> WCAG 2.2 AA semantics/keyboard/reduced-motion is a design floor, not a
> conformance claim.

## Prototypes (3)

1. **calm completion** — `prototypes/calm-completion/` — **UNVALIDATED / NOT PROVEN**. Local save verified by read-back before a calm "done"; negative-control arm labelled and non-default. No measured outcome; n ≥ 24 pairs and 5 think-alouds remain `NOT RUN`.
2. **honest wait** — `prototypes/honest-wait/` — **UNVALIDATED / NOT PROVEN**. State-derived steps, honest elapsed time and a working cancel; fake-progress negative-control arm labelled and non-default. No timing result; calibration/dead-time metrics remain `NOT RUN`.
3. **consent symmetry** — `prototypes/consent-symmetry/` — **UNVALIDATED / NOT PROVEN**. Equal accept/reject prominence and clicks, separate unchecked purposes and real withdrawal; accept-heavy negative-control arm labelled and non-default. No compliance badge; comprehension/opt-in metrics remain `NOT RUN`.

## Tools (3)

4. **dark-pattern lint** — `tools/dark_pattern_lint.py` (seeded fixtures under `tools/fixtures/dark_pattern_seeded/`) — **UNVALIDATED / NOT PROVEN**. Text-source scanning tool; self-checked on seeded known-positive/known-negative fixtures only. It was **not** run against the three prototypes to produce any PASS or "zero hits" result.
5. **real-AT protocol scaffold** — `tools/real_at_protocol/` — **UNVALIDATED / NOT PROVEN**. Blank templates and runbook only; no assistive-technology session was run, no transcript or participant exists. Five volunteer AT seats are `NOT RUN`; this is a scaffold, not a test.
6. **calm instrument** — `tools/calm_instrument/` — **UNVALIDATED / NOT PROVEN**. A project-defined proxy, **not** a validated calm scale; `--self-test` uses embedded synthetic sentinel vectors only (`SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN`). No participant data is shipped and no real score is presented.

---

*Packaging only. Publication of this index is not validation of any artefact and does not advance GATE-1 or GATE-2. No build was run and no push was made by the writing agent.*
