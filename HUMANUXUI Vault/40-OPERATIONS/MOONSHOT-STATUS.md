<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-10-20261129 -->

# MOONSHOT-STATUS — what the moonshot build is, and what it is not

**Author:** CODE AGENT M-10 (*single-surface integrator + record keeper* — a moonshot tool not reachable from `hux verify` or the lab does not exist for users; no gate claimed green because an owner mandated progress). **Date:** 2026-11-29. **Cost: 0.**

> **Report label:** NOT PROVEN (offline fixtures) / NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-0 **GREEN (caveated)** · GATE-1 **NOT GREEN** (0/5 sessions `NOT RUN`, axe `NOT PROVEN (smoke only)`) · GATE-2 **blocked (0/6)**. No gate was run, advanced or recoloured. Wave 2 stays closed.
> **Authority:** `OWNER-MANDATE.md` §1–§5, PACE **D-040**, `CONSTRUCTION-EXCEPTION.md` §6 (O-06/O-19 lifted to **build** only), PACE **D-041**. Permission is recorded; it is never evidence.

## 1. What was built (implementation only)

| Packet | Runnable surface on disk | Status |
| --- | --- | --- |
| M-01 | `scripts/hux_foundry.py` + `hux foundry`; seeded cross-domain candidates with contract checks and negative fixture | PROVEN — implementation only |
| M-02 | `scripts/hux_challenge.py` + `hux challenge`; §7 register, verbatim canon fields, refusal of unknown IDs and `--upgrade` | PROVEN — implementation only |
| M-03 | `labs/interaction-lab/**` — one static host, 17 default arms + 17 inert control hosts via `bootHux`, no network, label visible | PROVEN — implementation only |
| M-04 | `invention/patterns/p1…p5.md`, five lab pattern modules, five detected control arms; all measurement fields empty | PROVEN — implementation only |
| M-05 | `scripts/hux_{prereg,capture,claim_gate}.py`; skeleton fields empty, seats stay `NOT RUN`, refusals exit 2 | PROVEN — implementation only |
| M-06 | `engine/evidence-bindings/moonshot-patterns.json` — 23 canon-resolved entries, no promoted verdict | PROVEN — implementation only |
| M-07 | `scripts/hux_simulate.py` + five labelled synthetic fixtures; `--as-human` refuses | PROVEN — implementation only |
| M-08 | `engine/js/README.md` import surface, `docs/how-to/run-the-interaction-lab.md`, one nav link in `mkdocs.yml` (demo host only) | PROVEN — implementation only |
| M-09 | Fail-closed Python/JS suites and corrupted-fixture negative controls | PROVEN — implementation only |
| M-10 | One entry point (`hux.py`: doctor/verify/build/status/foundry/challenge/prereg/capture/claim-gate/simulate + opt-in `verify-engine`, `verify-moonshot`), 7 invocable just targets, merged evidence map, handoffs, D-041 | PROVEN — implementation only |

**Integration facts, not outcomes:** the core `verify` aggregate's step-and-verdict trace is byte-identical before and after integration (SHA-256 `3912018e80c41beb59b95bbf4ff95f750ba33186e10bcceffde6d0c9fc490f5b`). The 23 moonshot entries are merged into `engine/evidence-map.json` as a dedicated top-level `moonshot` section; the core `bindings` object still has **29 keys / 161 entries**, its `label` and the seven-file `sources` list, so no primitive key was widened. The validator accepts the real map (exit 0) and rejects the one-field drift fixture (exit 1). Seven `verify*` targets were added; the Bats count amendment 23 → 30 is dated in `ENGINE-DECISIONS.md`. Strict `mkdocs build` exits 0. All handoffs are in `VAULT/30-EVIDENCE/reviews/handoffs/`.

## 2. What is still NOT PROVEN

1. **No human outcome.** Zero real sessions; S1–S5 remain `NOT RUN`. Synthetic rows are `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM` and are never a seat.
2. **No measurement.** No baseline/after value, effect size, ceiling comparison, dispersion result or instrument validation was computed. The preregistration fields are present but empty; `claim-gate` refuses everything and exits 2.
3. **No gate.** GATE-1 is NOT GREEN; GATE-2 is blocked (0/6). No packet ran a gate, advanced one or recoloured one.
4. **No novelty / impressiveness finding.** The foundry emits hypotheses to be measured later. "Unseen-before", "impressive", "100×" and "wow" are absent from every claim field; the vision's unmet generative demand is **not** closed by writing code.
5. **No accessibility or conformance claim.** axe remains `NOT PROVEN (smoke only)`; WCAG 2.2 AA is a design floor, not a conformance result.
6. **No human sign-off.** AS-1/AS-2/AS-3 verdicts are advisory; a named, non-author human sign-off is required at a real gate and was not supplied.
7. **Whole-tree `reuse lint` is not clean** (13 pre-existing unlicensed JSON fixture/output files; zero bad or missing licenses); only the SPDX-bearing changed files plus the new fixture sidecar were verified with `reuse lint-file`. `SPDX-FileCopyrightText` holder string is still unratified (O-04).
8. **Exception clock.** The construction permission lapses **2026-12-13** unless renewed by a dated owner record. Quarantine and count no Wave 2 progress after that.
9. **Strict build scope.** The nav link makes the lab findable on the site, but the site is a **demo host only**; a linked page is residue, not the deliverable and not evidence.

## 3. Six owner decisions still open

These are human-only and were not transferred, delegated, simulated or answered by an agent:

| # | Open decision | Current record |
| --- | --- | --- |
| **O-01** | Five real consented sessions S1–S5 with verbatim raw logs; explicit owner authorisation is needed to recruit others | 0/5 sessions; `docs/user-test/round-1-record.md:17`; D-024/D-028/D-031 |
| **O-02** | Supply 10 signed IA correction annotations with zero misses and a dated non-author re-auditor sign-off | GATE-0 caveat accepted, artefacts absent |
| **O-03** | Recompute `(PASS + 0.5×WEAK)/total ≥ 0.80` in a fresh session with raw output and a named EE sign-off | NOT PROVEN on the gate record |
| **O-04** | Ratify the exact `SPDX-FileCopyrightText` holder string and close GATE-1 #9 | "HUMANUXUI Project Contributors" remains a proposal |
| **O-05** | Commission and accept the dedicated founding-premise check, published even if it weakens the narrative | Commissioned, not done; GATE-1 #10 |
| **O-06** | Renew the construction time box before 2026-12-13 and/or authorise foundry-class work beyond the current scope | BLOCKED on a dated owner-written amendment; build-only lifting in `CONSTRUCTION-EXCEPTION.md` §6 does not renew it |

O-19's **build** permission was lifted for this programme; its **result/claim** path still needs green GATE-1, GATE-2 #3 and O-05. No agent may book, proxy or invent a participant, a sign-off or a measurement.

## 4. Exact honesty statement

**No wow/validated/accessible claim is made.** Every artefact is `UNVALIDATED PROTOTYPE — NOT A CLAIM` or `NOT PROVEN`; no score, badge, outcome, participant, sign-off or gate-green result is asserted. Evidence is re-runnable offline and recorded with raw output and EXIT in the named handoffs. The 12-year gap is not closed by this build; it closes only if the lab and foundry are measured under a green GATE-1, the applicable GATE-2 check and a named non-author human sign-off. Until then: **NOT PROVEN**.

*End of MOONSHOT-STATUS.md. D-041 is an implementation record, not a gate pass; mirror decisions into the ADR and on-disk governance files only via the five-step procedure. Never leave two live defaults.*

## Dated correction — REUSE status (2026-11-29)

Any earlier note recording `reuse lint` exit 1 is historical. After fixture sidecars were added, whole-project `reuse lint` exits 0 with 538/538 files licensed. Gates unchanged; no outcome claim.
