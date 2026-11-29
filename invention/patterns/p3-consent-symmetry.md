<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-04-20261129 -->

# UNVALIDATED PROTOTYPE — NOT A CLAIM

# Pattern P3 — Consent symmetry (equal yes, equal no, equal exit)

**Status:** NOT PROVEN (offline fixtures). This page is an implementation contract for a
runnable composition of existing primitives; it is not a result, not a ship report and not a
gate advance. Engine status stamp: `STAMP` in `engine/js/runtime.js`, rendered by the lab
module at mount time. No outcome field on this page is filled in.

**Provenance:** preregistration `invention/preregistrations/consent-symmetry.md` (written before
any prototype); implemented here under `MOONSHOT-BUILD-PLAN.md` §M-04. Findings below were
resolved against `canon/data/findings.jsonl` (each ID present, confidence copied as labelled).

---

## 1. Hypothesis

Giving reject equal prominence and equal clicks, separating purposes, and making withdrawal
mirror granting (same place, same clicks, immediately real effect) raises comprehension, calm
and dignity **without** destroying legitimate opt-in once value has been shown first. Symmetry
must not kill the product: that is a guardrail, not a trade to be hidden.

*(Copied from the preregistration §1. The hypothesis stays a hypothesis until measured.)*

## 2. Canon finding IDs (verified present in `canon/data/findings.jsonl`)

| Finding ID | Certified confidence (as labelled in source) | Role |
| --- | --- | --- |
| `P07-F22` | HIGH (authoritative regulator guidance; caveat: legal guidance, jurisdiction-specific, not an effect study) | Freely given, specific, informed, unambiguous; equal prominence; withdrawal as easy as granting. |
| `P17-F13` | HIGH (field experiment; single site, absolute rates context-bound) | "The user clicked accept" is not meaningful consent when the interface engineered the click. |
| `P02-F07` | HIGH (foundational, widely replicated; stronger for complex/low-knowledge decisions) | Defaults are never ethically neutral. |
| `P07-F12` | HIGH (peer-reviewed and replicated; multiple mechanisms) | Ban sunk-cost "you have invested so much" at withdrawal. |
| `P25-F01` | HIGH (two experiments; small lab dyads) | Presence is not permission. |
| `P04-F25` | MEDIUM (synthesis, not a direct causal test — treat as design hypothesis) | The "whose goal?" test (psych playbook §9 A2). |

No confidence label is upgraded here. `P07-F22` is legal guidance, not a conformance
certification; no compliance badge is claimed here.

## 3. Mechanism (composition, not a new primitive)

Lab module: `labs/interaction-lab/patterns/p3-consent-symmetry.js`. It imports existing
primitives and composes them; it copies no primitive body and invents no consent state.

1. **Symmetric ask.** `symmetricConsent({ purposes, decisions })` from
   `engine/js/index.js` supplies one unchecked box per optional purpose,
   `valueDeliveredBeforeAsk: true`, `classWeight: 'equal'`, one-click accept *and* reject, and
   withdrawal in the same place with an immediate local effect.
2. **Real withdrawal effect.** `consentEffect({ namespace, purposes, decisions, adapters })`
   is composed in so that withdrawal actually invokes caller-supplied local effects
   (`deleteNamespace`, `stopBehaviours`) and exports a deterministic record of what happened.
   Its `withdrawal.effective` field is true only when both effects succeeded; no consent is
   claimed from a label alone.
3. **Rendering.** Purpose boxes carry equal `data-weight`; Accept, Reject and Withdraw carry
   the same class weight. Withdraw lives beside the other two decisions, not behind a hidden
   exit. All text is `textContent` in an `aria-live` status region with the engine stamp.
4. **Guardrails.** No pre-ticked boxes, no bundled purposes, no "by continuing you agree",
   no sunk-cost copy at withdrawal, no cookie wall, no engagement KPI.
5. **Detection surface.** `detectBad(symmetry, effect)` flags `default-checked`,
   `asymmetric-weight`, `reject-not-one-click`, `withdrawal-not-same-place`,
   `withdrawal-not-immediate` and `withdrawal-ineffective`. `mount()` returns
   `{ result, element, control, bad, reasons, stamp }`.

## 4. Negative control

**Control arm name:** `asymmetric-consent` (barrel `CONTROL_ARMS.symmetricConsent`).
Mounted only when the lab passes `control: true`; never mounted by default.

The control imports `symmetricConsentControl` from
`engine/js/primitives/symmetric-consent.js` and `consentEffectControl` from
`engine/js/primitives/consent-effect.js`. It pre-ticks optional purposes, gives accept primary
and reject muted weight, removes one-click reject, hides the withdrawal path and only hides UI
on withdrawal without deleting state. Detection: `detectBad` returns `bad: true` with the
corresponding reasons above. If this arm were detected as good, the instrument would be
invalid and no result would be published.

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

Kill P3 if any of: (a) comprehension falls below the preregistered floor after the single
allowed repair iteration → stop and publish failure; (b) withdrawal is not immediate and real;
(c) asymmetry reappears via pre-ticked defaults or hidden purposes; (d) opt-in collapses beyond
the preregistered margin with no compensating trust gain; (e) comprehension stays below the
required floor with no repair possible within the one allowed iteration. Kill → publish the
negative result as a learning; do not lower the bar.

## 7. Dignity-violation stop condition

"Felt manipulated / ineffective / isolated" is a severity-1 defect (`P04` f3, f23) — halt
immediately and log an incident. Additional instant stops: a participant feels pressured to
accept, cannot undo a decision, or discovers a hidden purpose. A "withdraw" control that does
not actually stop or remove data is both an integrity failure and a dignity violation.

## 8. Status stamp

`UNVALIDATED PROTOTYPE — NOT A CLAIM` (this page) ·
`NOT PROVEN (offline fixtures)` (status line) ·
engine stamp `STAMP` in `engine/js/runtime.js`, rendered by the lab module.
No gate is advanced by this page.
