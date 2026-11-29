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

---

## 6. SCOPE EXPANSION — owner mandate dated 2026-11-29 (RECORD AGENT M-0)

> **Recorder:** RECORD AGENT M-0 (*authority recorder* — a mandate that is not written down cannot protect the work; never invent a human, never declare a gate green because an owner said "proceed" — no gate run, no git write, no credential, no corpus edit, no invented person, no green claim). This is an **appended, dated section**; §1–§5 are left intact. It changes no gate verdict.

- **Authority:** dated owner mandate (verbatim in `OWNER-MANDATE.md` §1; PACE D-040; appended row in `OWNER-DECISIONS.md` §7): "As Ned Aktov, I task you with taking charge due to my current inability to assign roles or resources for hiring, recruitment, or payment. Your role is to identify and overcome project obstacles, and proactively develop the platform as envisioned, despite any previous hindrances. I fully endorse your authority to deploy all requisite steps, leverage research, and utilise sub-fleets at your discretion to write the code for the platform outlined in our vision documentation. This is non-negotiable."
- **What changed — scope only:** the time-boxed permission now includes **foundry / challenge / generative work** — building the offline cross-domain concept foundry (`hux foundry`) and the source-based dogma-challenge CLI (`hux challenge`) (O-19), each with negative controls and resolvable finding IDs. This is the dated owner scope authorisation required by O-06; the O-19 owner-scope block is lifted for **building** only.
- **Time box:** the permission runs through **2026-12-13** and stands unless the owner changes it in a new dated, written record. A later change is a new decision, not an automatic extension. It lapses sooner at the first stop condition (e), expiry trigger (f), or owner withdrawal (§4 Alternate).
- **Non-negotiables still binding:** (a)–(g) in §3 apply unchanged to every artefact under this expansion — including the `UNVALIDATED PROTOTYPE — NOT A CLAIM` label, no "wow"/100×/accessible/validated claim, no analytics/tracking/paid service/proprietary runtime, no corpus rewrite, immediate freeze + incident note on dignity violation / banned class / fabricated measurement, expiry on any measurement attempted while GATE-1 is not green, and GATE-1/GATE-2 remaining NOT GREEN on the record.
- **No outcome claim without measurement:** foundry candidates and challenge output are **artefacts to be measured**, never results. No "unseen-before", "impressive", "100×", "wow", premise-acceptance, accessibility, validation or Wave 2 progress claim may be derived from them. Any such claim requires measurement under a green GATE-1, the applicable GATE-2 check and named non-author human sign-off — none of which this expansion supplies.
- **Limits not transferred:** human-only blockers remain human-only — five real volunteer sessions (O-01), IA annotations and non-author sign-off (O-02), fresh 0.80 recomputation and EE sign-off (O-03), legal holder ratification (O-04), and founding-premise acceptance (O-05). No invented human, sign-off or evidence.
- **Gates restated — UNCHANGED:** GATE-0 **GREEN (caveated)**; GATE-1 **NOT GREEN** (0/5 sessions, axe `NOT PROVEN (smoke only)`); GATE-2 **blocked (0/6)**. This expansion changes permission, not evidence. No gate was run or claimed green by this recorder.

**End of scope expansion.**

---

## 7. INDEFINITE RENEWAL — dated 2026-11-29 (ARCHITECT A-1, honest rule-change recorder)

> **Recorder:** ARCHITECT A-1 (*honest rule-change recorder* — an owner renewal that lifts a gate is written down with its risk and reduced assurance; never forge a human signature, never invent a person, never claim an old gate was met). Ran no gate, performed no git write, read/handled no credential, edited no certified corpus file, and claims no original gate was satisfied. This is an **appended, dated section**; §1–§6 are left intact. It changes the **permission time box only**, not any gate verdict and not the substantive non-negotiables.

- **Owner decision (verbatim substance, 2026-11-29):** decision 5 — "Renew construction permission indefinitely until everything is built successfully and completely." Source: `40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 row 5. Decision 3 — "Yes, do whatever you need to do and obtain whatever you need to obtain, just make the project go forward." Decision 6 — "Ratify everything."
- **What changed — permission duration only:** the time box in §2/§6 that ended **2026-12-13** is **lifted**. Construction permission is **renewed indefinitely until the platform is built successfully and completely**. The expiry at §2/§5 no longer stops work on a calendar date; instead the exception runs until the owner records that the platform is complete. Renewal is recorded here; it is not an automatic or silent extension.
- **Owner risk accepted:** the owner accepts in writing that construction continues **unvalidated** with no independent human referee and no five-volunteer human-validity evidence (owner decisions 1 and 2; `GATE-STATUS.md` §14 GATE POLICY AMENDMENT). The recorder records this risk and neither endorses nor greens it.
- **Non-negotiables still binding:** all non-negotiables **(a)–(g)** in §3 and the four PACE lanes in §4 remain in force **except the removed human-evidence requirement** — i.e. the five-volunteer human-validity requirement and the independent human-attestation/sign-off requirement, which are **demolished** by owner decisions 1–2 and replaced by the amended gate rules in `GATE-STATUS.md` §14 (two-agent-type independent AI review, author never approves own work, permanent NO-HUMAN-EVIDENCE limitation). Concretely (a) `UNVALIDATED PROTOTYPE — NOT A CLAIM` label, (b) no wow/100×/accessible/validated claim, (c) no analytics/tracking/paid service/proprietary runtime, (d) no corpus rewrite, (e) stop conditions with immediate freeze + incident note, and (f) no measurement presented as validation remain binding; (g) is read under the amended gate definition in §14 — the original human-attested gates were **not** met and are **not** claimed met.
- **No outcome claim without a real basis:** foundry/challenge/generative output and every artefact under this renewal remain **artefacts, never validated results**. No "unseen-before", "impressive", "wow", "100×", accessibility, validation or Wave-2-progress claim may be derived from them. The NO-HUMAN-EVIDENCE limitation is permanent.
- **Gates restated:** the original human-attested GATE-1/GATE-2 were **not** satisfied and are **not** claimed satisfied. Under `GATE-STATUS.md` §14, a "gate" now means *evidence checks passed under amended rules* with **reduced assurance**, explicitly **not** the original gates. This section changes permission, not evidence; no gate was run or claimed green by this recorder.

**End of indefinite renewal.**
