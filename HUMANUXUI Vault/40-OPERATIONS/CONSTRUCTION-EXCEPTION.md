<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# CONSTRUCTION-EXCEPTION — time-boxed Wave 2 permission under recorded risk (2026-11-29)

> **Recorder:** RECORD AGENT R-6 (*exception recorder* — an owner instruction that overrides a gate is written down with its risk, scope and stop conditions; never silently repaint a gate green. Ran no gate, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer file, invented no person, made no green claim.)
> **Authority for the exception:** owner instruction (verbatim, 2026-11-29) in `OWNER-DECISIONS.md` §6: "As the project's owner, I am instructing you to initiate construction of the project without delay, adhering to our previously agreed vision."
> **This document is an exception record, not a gate.** It permits narrowly scoped construction; it does not change, satisfy or green any gate.

## 1. Gate truth at time of exception (explicitly NOT GREEN — unchanged)

- **GATE-1 — NOT GREEN.** 0 of 5 volunteer sessions run (`docs/user-test/round-1-record.md:17`, seats S1–S5 `NOT RUN`); axe-core is `NOT PROVEN (smoke only)` (`evidence/axe-smoke.md:3,90`). No human-validity, accessibility or conformance result exists.
- **GATE-2 — blocked (0/6).** No Wave 2 tree existed at the gate record (`GATE-STATUS.md` §0/§2); this exception is what permits a scoped Wave 2 tree to be created — it does **not** open GATE-2.
- **Consequence:** every artefact produced under this exception is **unvalidated by construction**. The owner accepts this risk in writing (`OWNER-DECISIONS.md` §6); the recorder records it and claims no green.

## 2. Scope of permission

- **Permitted:** Wave 2 construction limited to **three prototypes + three original tools**, and nothing more.
- **Time box (recorder-set guardrail, not an owner-supplied date):** from 2026-11-29, bounded to **14 calendar days (through 2026-12-13)** or to the first expiry/stop trigger below, whichever comes first. The exception lapses on expiry unless the owner renews it in a new dated, written record. Renewal is a new decision, not an automatic extension.
- **Not permitted:** branching into any other wave, running any gate, issuing any certification, or publishing any claim about the work.

## 3. Non-negotiables (a)–(g) — binding on every artefact under this exception

| # | Non-negotiable |
|---|---|
| (a) | Every prototype is explicitly labelled **"UNVALIDATED PROTOTYPE — NOT A CLAIM"** in the artefact itself, at a visible location — not only in this record. |
| (b) | No "wow", "100×", "accessible", "validated" or conformance claim, and no new certification badge, is made anywhere about work under this exception. |
| (c) | No analytics, tracking, telemetry, paid service, hosted audit service, lockfile or proprietary runtime is introduced. Cost stays 0; dependencies stay free and named. |
| (d) | No corpus rewrite: the 78 certified files stay byte-identical; no corpus, evidence-baseline or provenance file is edited to make an artefact look better. |
| (e) | **Stop conditions — immediate freeze + incident note:** a dignity violation, a banned class (framework / site generator / backend / database / CI workflow / analytics before its named ADR trigger), or any fabricated measurement (invented session, synthetic participant, made-up score, or raw output not actually run) triggers an **immediate freeze** of all writes and pushes, quarantine of the affected artefacts, a dated incident note in `40-OPERATIONS/`, and notification of the owner. Never self-resolve. |
| (f) | **Expiry:** this exception expires immediately if any measurement is attempted while GATE-1 is not green — no measurement, audit, score or "result" may be run or presented as validation under this exception. Measurement requires a green GATE-1 first. |
| (g) | **GATE-1 and GATE-2 remain NOT GREEN on the record.** This exception changes no gate verdict; no artefact, label or record may imply otherwise. |

## 4. PACE lanes for this instruction

- **Primary (P) — build under exception:** create only the three prototypes + three original tools, each labelled per (a), within the time box and under non-negotiables (a)–(g); record every artefact as unvalidated; advance no gate.
- **Alternate (A) — guardrail-only if exception withdrawn:** if the owner withdraws the exception, stop all construction immediately and produce guardrails only (labels, honest `NOT PROVEN` strips, stop-condition checklist); no prototype is built or extended. Reversible and logged; no gate advance.
- **Contingency (C) — quarantine:** if construction cannot meet a non-negotiable, place any prototypes in a clearly quarantined folder (e.g. `quarantine/`), marked "UNVALIDATED PROTOTYPE — NOT A CLAIM", unpublished, not counted as Wave 2 progress, never advancing a gate.
- **Emergency (E) — freeze on stop condition:** on any trigger in (e), freeze all writes and pushes, quarantine the affected artefacts, open a dated incident note in `40-OPERATIONS/`, and notify the owner; never self-resolve.

## 5. Close-out

- This exception **expires** at the time box (2026-12-13), at the first stop condition (e) or expiry trigger (f), or on any owner withdrawal (Alternate).
- Nothing here is a certification gate. Gate truth on the record is unchanged: **GATE-1 NOT GREEN**, **GATE-2 blocked (0/6)**. No "wow"/100×/accessible/validated claim; no green claim by this recorder.
