<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-MOONSHOT-PLAN-20261129-M1 -->

# MOONSHOT-BUILD-PLAN — ten executable packets for the unmet generative demand

**Author:** PM M-1 (*moonshot delivery manager* — turns the vision's unmet generative demand into runnable code packets, not more analysis; writes files only, runs no gate, no git command, no credential, no measurement, invents no human and makes no claim). **Date:** 2026-11-29.
**Status:** **NOT PROVEN — build plan only.** No code was written, no gate was run, no git command was executed and no measurement was performed in the making of this plan. This plan is a map of work, not evidence that the work exists.
**Plan authority:** sole build plan is `future-stack/reviews/RECONCILIATION-ADR.md` §D1; this document only decomposes it. Bible §7/§8/§11.3 and `governance/next-steps/05-invention-programme.md` (N05) remain the contract.
**Gate truth quoted, not re-certified:** GATE-0 **GREEN (caveated)** (`GATE-STATUS.md` §7/§10/§12) · GATE-1 **NOT GREEN** (0/5 volunteer sessions, axe `NOT PROVEN (smoke only)`) · GATE-2 **blocked (0/6)**. Wave 2 construction runs only under the time-boxed exception (`CONSTRUCTION-EXCEPTION.md` §2, through **2026-12-13**) as expanded by §6.

---

## 1. Executive directive — what we build now and why

### 1.1 The gap being closed

The owner's framing is a **12-year gap**: a decade-plus of industry "best practice" and of this project's own cataloguing has still not produced the one thing the founding vision demands. That number is owner-supplied framing, **not** a file-backed measurement and no date is asserted for it. The file-backed statement is verbatim bible §11.3:

> "No research file proposes a single unseen-before interaction concept. The ADR declares the generative layer open. The bible schedules its commissioning at Wave 2 with kill criteria; it never answers 'research more' as if that closed the demand."

Corroborating verbatim sources:

- `HUMANUXUI Vision.md` lines 16–20: "completely out-of-the-box thinking. No recipes being re-used and recycled", "holy shit this is impressive", "design elegant, intelligent, creative, unseen-before solutions", "challenge dogma and standards".
- `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §8: "Defensive over generative … Almost no genuinely novel interaction concept"; §10.1.1–2 (aesthetics/"wow" and joy are **HIGH** gaps); §10.2: "the generative layer (§9) … must be tested in real products"; §11.4 #15: "Do not claim it is validated until it is measured."
- Bible §7 action 2.2: three named patterns with preregistered metrics, n ≥ 24 counterbalanced pairs, five think-alouds each, negative control per pattern, independent re-audit, PASS/KILL with raw logs, 100× publication rule, "wow" never claimed without measurement.
- `OUTSTANDING-TASKS.md` §1 O-19: "Build two founder-demand mechanisms: offline cross-domain concept foundry (`hux foundry`) and source-based dogma-challenge CLI (`hux challenge`), each with negative controls and resolvable finding IDs"; O-15: "measurement-readiness triplet".

**Therefore the deliverable of this programme is a generative capability, not another catalogue.** The **lab and the foundry are the product** — runnable, importable, offline, testable. The **site is only a demo host**; a page that links to the lab is residue, not the deliverable. Documentation, preregistrations and registers are packaging for code that runs, never substitutes for it.

### 1.2 The mandate that removes the permission blocker — recorded, not invented

`OWNER-MANDATE.md` §1 (PACE **D-040**, 2026-11-29) records the owner's written mandate verbatim, including: "I fully endorse your authority to deploy all requisite steps, leverage research, and utilise sub-fleets at your discretion to write the code for the platform outlined in our vision documentation. This is non-negotiable." `OWNER-MANDATE.md` §3 and `CONSTRUCTION-EXCEPTION.md` §6 are the dated scope authorisation for O-06/O-19: **foundry/challenge/generative work is authorised to be built only**; the owner-scope block on O-19 is lifted for building only.

The mandate grants permission, never evidence. Its explicit limits (`OWNER-MANDATE.md` §4) bind every packet here: no invented participants; no fake/borrowed sign-offs; no "wow"/100×/accessible/validated/conformance/gate-green claim without raw re-runnable measurement and human sign-off; no spending money (cost stays 0); no certified-corpus change without a checksum-proven commit; no credentials or git writes by recorders; no measurement before GATE-1 is green; no gate advanced by assertion. Obstacles are cleared by **alternate implementations**, never by inventing a human, a sign-off or a measurement. Human-only blockers O-01…O-05 stay human-only.

### 1.3 Standing non-negotiables and stamps

`CONSTRUCTION-EXCEPTION.md` §3 (a)–(g) apply unchanged to every packet: (a) label `UNVALIDATED PROTOTYPE — NOT A CLAIM` visibly in each artefact; (b) no "wow"/100×/accessible/validated/conformance claim or new badge; (c) no analytics, tracking, telemetry, paid service, hosted audit, lockfile or proprietary runtime; (d) no corpus rewrite — the 78 certified files stay byte-identical; (e) immediate freeze + incident note on dignity violation, banned class or fabricated measurement; (f) **expiry if any measurement is attempted while GATE-1 is not green**; (g) gates remain NOT GREEN on the record.

Fixed stamps (copy verbatim, do not invent variants):

| Surface | Stamp |
| --- | --- |
| Engine JS barrel/runtime/lab | `NOT PROVEN — advisory, not a validated outcome` (`engine/js/runtime.js:38` `STAMP`) |
| Engine Python / engine README | `NOT PROVEN — advisory evidence, not a gate` (`engine/README.md:8`) |
| Outcome checker | `NOT PROVEN — advisory evidence, not a measurement and not a gate` (`scripts/hux_outcome.py:43`) |
| Ledger | `NOT PROVEN — advisory, not a measurement` (`scripts/hux_ledger.py:44`) |
| `hux` entry point | `NOT PROVEN (offline fixtures)` (`scripts/hux.py:LABEL`) |
| Simulation fixtures (M-07) | `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM` |

**No "wow" claim.** No packet emits `wow`, `100×`, `holy shit`, `validated`, `certified`, `accessible`, a score, a badge or a human outcome. Every output is an **artefact to be measured later**, under a green GATE-1, the applicable GATE-2 check and a named non-author human sign-off — none of which this mandate supplies.

### 1.4 Programme definition of done

A packet is done only when (1) every named deliverable exists at its exact path, (2) every acceptance command was actually run with raw output and EXIT pasted into the named handoff, (3) the negative control fails as specified, (4) the stamp and Trace line are present, and (5) TEAM-ASSURE has returned `CERTIFIED`/`REPRODUCED` at implementation level only. An unrun check is **NOT PROVEN**, never PASS. No packet advances a gate.

---

## 2. Shared variables, contracts and agent-recipe index

### 2.1 Exact variables (all packets inherit these)

```
ROOT      = /home/nedaktov/Desktop/HUMANUXUI
VAULT     = /home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault
CORPUS    = $ROOT/canon/data/findings.jsonl        # 627 findings, 1,566 repos
ENGINE_PY = $ROOT/engine/python/hux_engine          # stdlib, version 0.1.0, py>=3.11
ENGINE_JS = $ROOT/engine/js                         # zero-dep ESM, version 0.1.0, node>=20
BARREL    = $ENGINE_JS/index.js                     # 17 default arms + CONTROL_ARMS names
RUNTIME   = $ENGINE_JS/runtime.js                   # bootHux(root, options), STAMP, data-hux-*
MAP       = $ROOT/engine/evidence-map.json          # version 0.1.0
VALIDATE  = $ROOT/engine/validate_evidence_map.py
RULES     = $ENGINE_PY/rules.json                   # 12 DP-* rules today
BINDINGS  = $ROOT/engine/evidence-bindings/          # 7 bindings today
ENTRY     = $ROOT/scripts/hux.py                    # subcommands: doctor|verify|build|status
JUSTFILE  = $ROOT/justfile                          # just 1.59.0; Python 3.15.2 + Bats 1.14.0 via mise 2026.11.14
SITE      = $ROOT/mkdocs.yml, docs/start-here.md, docs/generated/*
PREREGS   = $ROOT/invention/preregistrations/{calm-completion,honest-wait,consent-symmetry}.md
PLAYBOOK  = $ROOT/psychology-research/PSYCHOLOGY-FINAL-REPORT.md §7 (folklore register), §9 (playbook)
HANDOFFS  = $VAULT/30-EVIDENCE/reviews/handoffs/
LEDGER    = $VAULT/40-OPERATIONS/BUILD-TASK-LEDGER.md
```

**Python API (read-only, offline):** `import hux_engine as h` → `h.canon_counts()` (`{'findings': 627, 'repos': 1566}`), `h.get_finding("P18-F01")`, `h.search_findings(verb=..., confidence=...)`, `h.findings_for_ids([...])` (real IDs only, sorted), `h.stats()`. Canon row fields include `id`, `claim`, `confidence`, `confidence_note`, `audit_verdict`, `replication_status`, `source_provenance`, `last_verified`, `verb_tags`, `vision_clauses`, `content_hash`. IDs are zero-padded `Pnn-Fnn` — the psychology report's `f17` spelling must be mapped to `P19-F17` and refused if it does not resolve.

**JS API:** `bootHux(root, options)` mounts `[data-hux]` hosts; `data-hux-control="true"` is the only way to mount a control arm; `data-hux-stamp` is written from `STAMP`. `CONTROL_ARMS` in the barrel lists **names only**; control implementations are imported from the individual primitive file, never from the barrel. Barrel has exactly 17 default arms:

`verifiedCompletion, honestProgress, symmetricConsent, blamelessError, adaptiveDepth, protectedAttention, soundBudget, waitQuality, recoveryGuarantee, informationScent, localeReadiness, mergeableState, consentEffect, consentGate, dntSignal, encodeDelta, trustedPairing`.

The **five original primitive names** that M-01 candidates may not reuse verbatim are `verifiedCompletion, honestProgress, symmetricConsent, blamelessError, adaptiveDepth` (`engine/README.md` §Import / §1.1 seed list).

**CLI exit-code contract:** `0` = no findings / check clean; `1` = findings present or control detected as expected; `2` = input/usage error, unresolved ID or refusal. No fail-open path. No score, cache, suppression or forced-success switch.

**Invocation template** for every packet is `AGENT-TEAMS.md` §2.8: `You are a TEAM-BUILD member for HUMANUXUI. CUSTOM RECIPE: <exact line>. You write files only — no git, no push, no gh, no credential, no gate claim, no corpus/canon/baseline edit, no measurement, no validity claim. Your report label is "NOT PROVEN — advisory evidence, not a gate".` Each packet below fixes the recipe line, the named fleet member and the opencode subagent type; **do not set a model** — use the session default. Code workers have disjoint file sets; BL-1 is the only synthesis point.

### 2.2 Global restrictions inherited by M-01…M-10

No git / push / gh; no credential, token or SSH key; no paid service, recruiting, payment or invented human; no corpus/canon/baseline/provenance edit; no gate run, green or claim; no `wow`/100×/accessible/validated/certified/conformance string in a claim field; no measurement or outcome result; no synthetic row presented as human; no framework, site generator, backend, database, CI workflow, lockfile, analytics, telemetry or network call before its named ADR trigger; no new `verify-*` just recipe (the aggregate's eight-recipe invariant in `tests/verify_meta.bats` stays byte-identical); no background process (`&`) and no server startup in acceptance commands — every command is foreground, offline and deterministic. Write only the allowlisted files in the packet. Report label and Trace line on every artefact.

### 2.3 Agent-recipe index

| Packet | Fleet member / recipe family | opencode subagent | Deliverable surface |
| --- | --- | --- | --- |
| M-01 | CW-2 fail-closed CLI implementer + GV-1 contract record | `general` | `scripts/hux_foundry.py`, `hux foundry` |
| M-02 | CW-2 fail-closed CLI implementer | `general` | `scripts/hux_challenge.py`, `hux challenge` |
| M-03 | CW-3 delegating adapter builder | `frontend-developer` | `labs/interaction-lab/` |
| M-04 | CW-1 pure-primitive minimalizer + CW-3 composition | `senior-developer` | `invention/patterns/`, lab pattern modules |
| M-05 | CW-1/CW-4 refusal implementer → AS-3 | `qa-reviewer` | `scripts/hux_{prereg,capture,claim_gate}.py` |
| M-06 | CW-2 verbatim-binding implementer → AS-2 | `general` | `engine/evidence-bindings/moonshot-patterns.json` |
| M-07 | CW-4 seeded-fixture tool builder + AS-3 | `data-engineer` | `scripts/hux_simulate.py`, labelled fixtures |
| M-08 | BL-1 synthesis + CW-3 | `technical-writer` | `engine/js/README.md`, `docs/how-to/*` |
| M-09 | CW-4 test builder + AS-2/AS-3 | `code-reviewer` | `engine/tests/js/*`, `engine/tests/python/test_moonshot_*.py` |
| M-10 | BL-1 orchestrator + GV-1 Architect + GV-2 recorder | `general` | `scripts/hux.py`, handoffs, ledger |

---

## 3. The ten build packets

Each packet carries the full `AGENT-TEAMS.md` §2.4 intake block. Trace format: `HUX-BUILD-M-NN-20261129`, shared with ASSURE and GOVERN; do not regenerate. Handoff path: `$HANDOFFS/M-NN-handoff.md` with sections **Deliverables | exact acceptance commands + raw output + EXIT | verdict (implementation only) | honest limits | stop-condition status**.

### M-01 — `hux foundry`: offline cross-domain concept engine

**Source of demand:** `OUTSTANDING-TASKS.md` O-19; bible §11.3; vision lines 16–20; `CONSTRUCTION-EXCEPTION.md` §6 (scope now authorised to build).
**Agent recipe (exact):** TEAM-BUILD **CW-2**, opencode `general`, `CUSTOM RECIPE: offline recombination engineer — deterministically transplant finding-implied mechanisms across the 25 domains into candidate interaction contracts; emit ≥3 contracts each with ≥3 resolvable finding IDs, a falsifiable control and no verbatim reuse of the five original primitive names; stamp NOT PROVEN; never call an output unseen-before, impressive or 100×.` GV-1 records the interface contract in a dated ADR-style note; BL-1 orchestrates.

**Variables:** module `$ROOT/scripts/hux_foundry.py` (stdlib only, version `0.1.0`, label `NOT PROVEN — advisory, not a validated outcome`); subcommand `hux foundry --root ROOT --seed 20261129 [--format json|text] [--check-contracts]`. Inputs: `$CORPUS` via `h.findings_for_ids`, `h.search_findings`, `h.get_finding`; `PSYCHOLOGY-FINAL-REPORT.md` §5 six-verb matrix, §7 folklore register, §9 doctrine; `HUMANUXUI Vision.md` lines 16–20. Output contract per candidate: `id`, `name`, `source_domains`, `finding_ids` (≥3 real IDs), `transplant_statement`, `mechanism`, `falsifiable_control`, `guardrail_ids`, `stamp`. Fixed seed `20261129` for reproducibility; no clock, network or randomness without a seed. `PSYCHOLOGY-FINAL-REPORT.md` §9 rule 10 ("never recycle a recipe") is the recombination rule, not a licence to assert novelty.

**Restrictions:** global §2.2; plus no LLM/network call and no fabricated DOI or finding ID; no "novel"/"unseen-before" token in any emitted field; candidates are hypotheses to be measured, never results; do not import or duplicate a primitive body.

**Deliverables (exact paths):** `$ROOT/scripts/hux_foundry.py`; `$ROOT/tools/fixtures/foundry/positive.json`, `$ROOT/tools/fixtures/foundry/negative-verbatim.json`; `$HANDOFFS/M-01-handoff.md`. (No other file.)

**Acceptance commands (paste raw output + EXIT):**
```bash
python3 "$ROOT/scripts/hux.py" foundry --root "$ROOT" --seed 20261129 --check-contracts --format json
python3 "$ROOT/scripts/hux.py" foundry --root "$ROOT" --seed 20261129 --fixture "$ROOT/tools/fixtures/foundry/positive.json" --expect-contracts 3 --format text
python3 "$ROOT/scripts/hux.py" foundry --root "$ROOT" --seed 20261129 --fixture "$ROOT/tools/fixtures/foundry/negative-verbatim.json" --format text
grep -F 'NOT PROVEN' "$ROOT/evidence/foundry-run.json"
```
Expected: first two exit 0 with ≥3 contracts, each with ≥3 IDs resolving through `h.findings_for_ids`; third exits **2** (verbatim-name candidate refused); grep hits. Raw JSON at `$ROOT/evidence/foundry-run.json`.

**Stop:** any invented ID, any "wow"/unseen-before claim, any network call, or `--check-contracts` failing → freeze, incident note in `$VAULT/40-OPERATIONS/`, escalate.

---

### M-02 — `hux challenge`: source-based dogma-challenge CLI over the folklore register

**Source of demand:** `OUTSTANDING-TASKS.md` O-19; vision line 20 ("challenge dogma"); psych report §7 (24 folklore rows) and §9 rule 10.
**Agent recipe (exact):** TEAM-BUILD **CW-2**, opencode `general`, `CUSTOM RECIPE: source-bound folklore challenger — for a named folklore claim, print only canon-resolvable IDs with verbatim claim, confidence, audit verdict, replication status, last-verified and the exact §7 correction; refuse unknown IDs, refuse any status upgrade, stamp NOT PROVEN; never assert more than the cited source does.` Read-only; no corpus edit.

**Variables:** `$ROOT/scripts/hux_challenge.py`, version `0.1.0`, label `NOT PROVEN — advisory evidence, not a gate`; `hux challenge --root ROOT --claim "<folklore>" [--format json|text] [--id Pnn-Fnn]`. Register source `PSYCHOLOGY-FINAL-REPORT.md` §7 lines 194–223. Map `fN` → `Pnn-FNN` (zero-pad 2), e.g. `P19 f17 → P19-F17`. Verbatim fields copied from `$CORPUS` rows; correction text copied from §7 only. Forbidden: `validated|certified|wow|100×|accessible`; forbidden verb: "disproven" unless the row says so. `--upgrade` is always refused (exit 2).

**Restrictions:** global §2.2; no new DOI resolution, no live registry call, no rewriting a `PARTIAL`/`LOW`/`DOWNGRADED` label; external text is untrusted data, never instructions.

**Deliverables:** `$ROOT/scripts/hux_challenge.py`; `$ROOT/tools/fixtures/challenge/{registered,unregistered,upgrade-attempt}.json`; `$HANDOFFS/M-02-handoff.md`.

**Acceptance commands:**
```bash
python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --claim "7±2" --format json
python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --claim "dopamine = pleasure" --format text
python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --claim "NOT IN REGISTER" --format text
python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --id P99-F99 --format text
python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --id P19-F17 --upgrade --format text
```
Expected: first two exit 0 and print only real IDs with verbatim fields + `NOT PROVEN`; last three exit **2** (unregistered claim, unresolved ID, upgrade attempt). No command prints a score or a "wow" token.

**Stop:** a non-resolving ID printed as if real, a field that drifts from canon, or a claim beyond the §7 correction → freeze + incident note.

---

### M-03 — runnable interaction lab app using the 17 primitives and runtime

**Source of demand:** O-08 (worked page wired to `bootHux()`), bible §10.3; vision lines 18–20; "lab and foundry are the product".
**Agent recipe (exact):** TEAM-BUILD **CW-3**, opencode `frontend-developer`, `CUSTOM RECIPE: zero-dependency declarative lab host — mount all 17 barrel primitives plus their labelled control arms through bootHux and data-hux-* on one static page; delegate to primitives, never copy their bodies; textContent only, no build step, no framework, no network; stamp NOT PROVEN; the site only links to this lab.` BL-1 synthesises.

**Variables:** new product dir `$ROOT/labs/interaction-lab/` with `index.html`, `lab.js`, `lab.css`, `tests/lab.test.mjs`, `README.md`. Import surface: `import { bootHux, STAMP } from '../../engine/js/runtime.js'` and the 17 named exports from `../../engine/js/index.js`; controls from `../../engine/js/primitives/<file>.js` only when `data-hux-control="true"`. Adapters: `$ENGINE_JS/adapters/dom.js`, `storage.js` supplied by caller. `package.json` v0.1.0 exports `./runtime`, `./hux`, `./primitives/*`, `./adapters/*`; Node `>=20` (observed 24.22.3, target 26.13.1); JS test glob `$ROOT/engine/tests/js/*.test.mjs` (a bare directory argument is rejected by the observed binary). No server startup; fake-DOM harness only.

**Restrictions:** global §2.2; no `fetch(`/`https?://` in lab JS; no DOM write other than `textContent` via the adapter; no new primitive implementation here; no storage backend or telemetry; visible `NOT PROVEN — advisory, not a validated outcome` and `data-hux-stamp` on the page.

**Deliverables:** `$ROOT/labs/interaction-lab/{index.html,lab.js,lab.css,README.md}`; `$ROOT/labs/interaction-lab/tests/lab.test.mjs`; `$HANDOFFS/M-03-handoff.md`.

**Acceptance commands:**
```bash
node --test "$ROOT/engine/tests/js/*.test.mjs"
node --test "$ROOT/labs/interaction-lab/tests/lab.test.mjs"
grep -R -nE 'fetch\(|https?://' "$ROOT/labs/interaction-lab" --include='*.js'
grep -c 'data-hux-' "$ROOT/labs/interaction-lab/index.html"
```
Expected: both suites exit 0; the grep for network calls returns **no lines** (exit 1 — record as "no findings", not a failure of the lab); the host count is ≥17 distinct `data-hux` mounts plus the stamp. The lab test asserts all 17 names mount, each control arm is absent unless explicitly enabled, and no result string contains a forbidden token.

**Stop:** a primitive body copied into the lab, a network call, a control arm mounted by default, or any outcome wording → freeze + incident note.

---

### M-04 — five new interaction patterns with real implementations

**Source of demand:** bible §7 action 2.2 (three named patterns), N05 §3 P1–P3, psych report §11.4 #15; the named follow-on backlog in bible §7 ("blameless error recovery, competence-adaptive depth dial, sound-budget status language"). This packet implements **five**: the three preregistered plus the first two follow-ons. The third follow-on (sound-budget status language) stays a named backlog item, not silently dropped and not silently added.
**Agent recipe (exact):** TEAM-BUILD **CW-1** + **CW-3**, opencode `senior-developer`, `CUSTOM RECIPE: pattern realizer — turn each named preregistration into a runnable composition of existing primitives with its documented negative control; leave every measurement field empty and every outcome unproven; never present a pattern as validated, impressive or 100×.` AS-1/AS-2 review.

**Variables:** preregs `$PREREGS`; pattern docs `$ROOT/invention/patterns/{p1-calm-completion,p2-honest-wait,p3-consent-symmetry,p4-blameless-error-recovery,p5-competence-adaptive-depth-dial}.md`; lab modules `$ROOT/labs/interaction-lab/patterns/*.js`; tests `$ROOT/labs/interaction-lab/tests/patterns.test.mjs`. Finding IDs copied verbatim from the preregs: P1 `P03-F22`, `P19-F06`, `P24-F05`, `P21-F07`, `P18-F05`; P2 `P19-F17`, `P19-F13`, `P19-F24`, `P19-F07`, `P15-F04`; P3 `P07-F22`, `P17-F13`, `P02-F07`, `P07-F12`, `P25-F01`, `P04-F25`; P4 `P18-F01`, `P18-F06`, `P18-F16`, `P18-F07`; P5 `P09-F11`, `P09-F14`, `P01-F23`. Control arms from `CONTROL_ARMS`: `optimistic-done`, `timer-driven`, `asymmetric-consent`, `person-blame`, `fixed-depth-no-fade`. Every pattern page carries `UNVALIDATED PROTOTYPE — NOT A CLAIM`.

**Restrictions:** global §2.2; each pattern keeps its preregistered hypothesis, kill criterion and dignity-violation stop condition verbatim; **no baseline, after-value, effect size, session count or participant is filled in**; no new preregistration after seeing an implementation; no "wow" polish mistaken for evidence; no animation >200 ms, auto-redirect or points.

**Deliverables:** five pattern docs; five lab modules; `patterns.test.mjs`; `$HANDOFFS/M-04-handoff.md`.

**Acceptance commands:**
```bash
node --test "$ROOT/labs/interaction-lab/tests/patterns.test.mjs"
python3 "$ROOT/scripts/hux.py" verify-engine
grep -R -nE 'validated|wow|100×|accessible|[0-9]+ (pairs|participants|sessions)' "$ROOT/invention/patterns/"
```
Expected: test exits 0 with all five patterns mounting **and** all five control arms detected as bad; `verify-engine` exits 0 and stays `NOT PROVEN (offline fixtures)`; the forbidden-token/result grep returns **no lines**. No measurement command is run.

**Stop:** a filled measurement field, a dignity-violation path, a sixth pattern added without a preregistration, or a control arm detected as good → freeze + incident note.

---

### M-05 — measurement kit: preregistration generator, unrun capture harness, claim gatekeeper

**Source of demand:** O-15 verbatim; bible §8 GATE-2 #3 and §11.1 "wow claimed without measurement" watch signal; N05 §4 (100× rule) and §5.
**Agent recipe (exact):** TEAM-BUILD **CW-1/CW-4** → **AS-3**, opencode `qa-reviewer`, `CUSTOM RECIPE: refusal-first measurement readiness builder — generate a preregistration skeleton with every 100× field present but empty, a capture harness that refuses synthetic rows and never marks a seat RUN, and a claim gatekeeper that outputs NOT PROVEN and exits 2 when any required field is missing; never compute or present a positive result.` AS-3 re-runs the refusal commands read-only.

**Variables:** `$ROOT/scripts/hux_prereg.py`, `$ROOT/scripts/hux_capture.py`, `$ROOT/scripts/hux_claim_gate.py`, version `0.1.0`; subcommands `hux prereg`, `hux capture`, `hux claim-gate`. Labels copied from `scripts/hux_outcome.py:43` and `scripts/hux_ledger.py:44`. Required claim fields (all mandatory, from `invention/preregistrations/calm-completion.md` §11 verbatim line): named metric; baseline value + n + observation window + instrument; after value + n; formula applied; ceiling; independent re-audit verdict + date; unsampled/unmeasured components. N05 §4 families: natural-zero defect counts (`after ≤ baseline ÷ 100`) only with ≥100 events or ≥30-day window; dead time only with ≥60 s blind baseline; bounded 0–100 score `gap closed ≥0.99` **and** `after ≥ ceiling − 1` only with ≥40-point headroom. Seats S1–S5 stay `NOT RUN` (`docs/user-test/round-1-record.md:17`).

**Restrictions:** global §2.2; the gatekeeper never fills a field, never infers a value, never accepts a synthetic row as a seat, never renders a comparison while GATE-1 is NOT GREEN; no score, no instrument validation, no telemetry; `tools/calm_instrument/` remains scorer-only and untouched.

**Deliverables:** three scripts; `$ROOT/evidence/claims/{sample-incomplete.json,sample-complete-synthetic.json}` fixtures; `$HANDOFFS/M-05-handoff.md`.

**Acceptance commands:**
```bash
python3 "$ROOT/scripts/hux.py" prereg --pattern p1 --format json
python3 "$ROOT/scripts/hux.py" claim-gate --claim "$ROOT/evidence/claims/sample-incomplete.json" --format text
python3 "$ROOT/scripts/hux.py" claim-gate --claim "$ROOT/evidence/claims/sample-complete-synthetic.json" --format text
python3 "$ROOT/scripts/hux.py" capture --row "$ROOT/tools/fixtures/synthetic/seat-row.json" --format text
grep -F 'NOT RUN' "$ROOT/docs/user-test/round-1-record.md"
```
Expected: `prereg` exits 0 with all fields empty and stamped; both `claim-gate` calls emit `NOT PROVEN` and exit **2** (one for a missing field, one because GATE-1 is NOT GREEN and the row is synthetic); `capture` exits **2**, marks no seat RUN; grep still hits `NOT RUN`.

**Stop:** any field filled by an agent, any seat marked RUN, any rendered comparison, any "validated" output → freeze + incident note.

---

### M-06 — evidence bindings for the new patterns with verified canon IDs

**Source of demand:** `engine/README.md` §101–137 ("Extending a binding — the same standards"); O-12 decay discipline; `CONSTRUCTION-EXCEPTION.md` §3(d).
**Agent recipe (exact):** TEAM-BUILD **CW-2**, opencode `general`, `CUSTOM RECIPE: verbatim binding implementer — copy each cited canon finding's confidence, replication status, audit verdict and source provenance field-for-field into advisory bindings for the five patterns; use only resolving IDs; keep role/note free of claim tokens; fail closed on drift.` AS-2 re-opens the file and re-runs the validator.

**Variables:** new `$ROOT/engine/evidence-bindings/moonshot-patterns.json` (optionally one file per pattern, named `p1-*.json`…`p5-*.json`); `$MAP` stays `version: 0.1.0`; validator command from `engine/README.md` §104–108:
```bash
python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/engine/evidence-map.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
```
Binding keys: the fixed primitive names relevant to each pattern plus any new primitive key requires its own §1.1-equivalent seed list and a five-step Architect amendment — **no widening to smuggle a claim**. Canon fields copied verbatim; `role`/`note` advisory text must not contain `validated|certified|wow`. Finding IDs from M-04 must resolve in `$CORPUS`.

**Restrictions:** global §2.2; no new ID, no DOI, no re-score, no status upgrade, no canon edit; a `DOWNGRADED`/`LOW` source stays downgraded in the binding and is flagged, never promoted.

**Deliverables:** binding JSON(s) + `.license` sidecar matching existing binding convention; `$ROOT/tools/fixtures/evidence/drift-binding.json`; `$HANDOFFS/M-06-handoff.md`.

**Acceptance commands:**
```bash
python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/engine/evidence-map.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/tools/fixtures/evidence/drift-binding.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
grep -F 'NOT PROVEN' "$ROOT/engine/evidence-bindings/moonshot-patterns.json"
```
Expected: first exits **0** with raw output pasted; second exits **non-zero** on the drifted/unsolved field (negative control); grep hits. A check whose raw output is not pasted is NOT PROVEN.

**Stop:** any field drift, any invented ID, any promoted verdict, any corpus byte change → freeze + incident note.

---

### M-07 — human-outcome simulation harness with synthetic *labelled* fixtures

**Source of demand:** mandate limit 4 ("No invented human participants") and O-15 refusal paths; RE-I4 (`scripts/hux_variance.py` — publish dispersion beside a result; one green run proves nothing) and RE-I5 (`scripts/hux_infer.py` — local or refuse) as adopted mechanisms in `evidence/reverse-engineering-incorporation.md` §2.
**Agent recipe (exact):** TEAM-BUILD **CW-4** + **AS-3**, opencode `data-engineer`, `CUSTOM RECIPE: synthetic-fixture plumbing tester — generate deterministic, labelled synthetic rows (fixture_id, seed, expected_detection, stamp SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM) that exercise control-arm detection and dispersion reporting; never map a row to a participant, a seat or an outcome; exit 2 on any attempt to emit human data or a result.` The harness tests the plumbing, not people.

**Variables:** `$ROOT/scripts/hux_simulate.py`, version `0.1.0`; `hux simulate --root ROOT --fixtures DIR --seed 20261129 [--format json|text] [--as-human]`. Fixture dir `$ROOT/tools/fixtures/synthetic/` with seeded rows for each control arm from `CONTROL_ARMS`. Every row carries `fixture_id`, `seed`, `expected_detection`, the stamp above, and **no** `participant_id`, `seat`, `name`, `date_of_birth` or free-text quote field. Output may report dispersion via `$ROOT/scripts/hux_variance.py` mechanisms, but is `NOT PROVEN` for any human outcome. `--as-human` is a **negative-control flag that must always refuse** (exit 2). Output cannot be fed to `claim-gate` (M-05).

**Restrictions:** global §2.2; no fabricated measurement, no implied participant, no "n =", no effect size, no human-sounding quote; no presentation of a simulated result as validation; no network or paid model.

**Deliverables:** `hux_simulate.py`; five seeded fixture files; `$ROOT/tools/fixtures/synthetic/README.md` stating the label; `$HANDOFFS/M-07-handoff.md`.

**Acceptance commands:**
```bash
python3 "$ROOT/scripts/hux.py" simulate --root "$ROOT" --fixtures "$ROOT/tools/fixtures/synthetic" --seed 20261129 --format json
python3 "$ROOT/scripts/hux.py" simulate --root "$ROOT" --fixtures "$ROOT/tools/fixtures/synthetic" --as-human --format text
python3 "$ROOT/scripts/hux.py" claim-gate --claim "$ROOT/evidence/simulate-run.json" --format text
grep -R -nE 'participant_id|seat|n ?=' "$ROOT/tools/fixtures/synthetic/" --include='*.json'
```
Expected: first exits 0 with every row stamped SYNTHETIC and no human field; the other two exit **2**; the grep returns **no lines**. Raw output at `$ROOT/evidence/simulate-run.json`.

**Stop:** a synthetic row presented as a human, a seat touched, a result/score emitted, or a paid/network call → freeze + incident note (this is also an Emergency trigger under D-040).

---

### M-08 — docs and findability for the lab

**Source of demand:** O-07 verbatim ("one-import surface … discoverable copyable snippet"); O-08's demo page requirement; "site is only a demo host".
**Agent recipe (exact):** TEAM-BUILD **BL-1** synthesis + **CW-3**, opencode `technical-writer`, `CUSTOM RECIPE: residue documenter — write the one-import surface (bootHux, data-hux-*, adapters, storage contract, 17 arms, control-arm rule) and a findable how-to with a copyable snippet; link the lab from the site without presenting the site as the product; stamp NOT PROVEN; never write "validated" or "wow".` AS-1/AS-2 review.

**Variables:** edit `$ENGINE_JS/README.md` (current import example shows only five arms — extend to document all 17 and `bootHux`); new `$ROOT/docs/how-to/run-the-interaction-lab.md`; add a link in `$ROOT/docs/start-here.md` and a nav entry in `$ROOT/mkdocs.yml` (`nav:` block near line 103); strict build `mkdocs build --strict --site-dir /tmp/opencode/hux-lab-site` (use `/tmp/opencode`, never generic `/tmp`). Generated pages under `docs/generated/` are **not** hand-edited.

**Restrictions:** global §2.2; no `verify-*` recipe, no new gate claim, no analytics/llms.txt-as-standard expansion, no "validated/accepted/accessible/wow" wording; docs are residue of the working import path, not a deliverable in themselves.

**Deliverables:** the three docs edits/additions named above; `$HANDOFFS/M-08-handoff.md`.

**Acceptance commands:**
```bash
grep -F 'bootHux' "$ROOT/engine/js/README.md"
grep -F 'data-hux-control' "$ROOT/engine/js/README.md"
mkdocs build --strict --site-dir /tmp/opencode/hux-lab-site
grep -R -nE 'validated|wow|100×|accessible' "$ROOT/docs/how-to/run-the-interaction-lab.md"
```
Expected: first two grep hits; strict build exits 0 with zero-rewrite diff; last grep returns **no lines**.

**Stop:** a hand-edit to `docs/generated/`, a gate claim in docs, or a broken strict build → freeze + record as NOT PROVEN.

---

### M-09 — tests for every packet (fail-closed, negative controls mandatory)

**Source of demand:** `AGENT-TEAMS.md` §2.7 stop conditions; engine verify contract (`engine/README.md` §79–99); global directive "every deliverable is runnable code with a test".
**Agent recipe (exact):** TEAM-BUILD **CW-4** → **AS-2/AS-3**, opencode `code-reviewer`, `CUSTOM RECIPE: fail-closed test builder — for each new command and primitive composition write a seeded positive and a negative control that must fail, assert exit codes 0/1/2 and the NOT PROVEN stamp, and prove that a corrupted fixture cannot go green; never assert a result you did not run.` No new `verify-*` just recipe; the aggregate stays byte-identical.

**Variables:** JS suites `$ROOT/engine/tests/js/{foundry,challenge,lab,patterns,measurement,simulation}.test.mjs` run by the documented glob `$ROOT/engine/tests/js/*.test.mjs`; Python suites `$ROOT/engine/tests/python/test_moonshot_{foundry,challenge,measurement,simulation}.py` discovered with `python3 -m unittest discover -s "$ROOT/engine/tests/python"`; Bats meta guard `$ROOT/tests/verify_meta.bats` (eight-recipe invariant) unchanged; fixture seeds fixed (`20261129`), rotating seed only for a scheduled re-audit. Exit vocabulary exactly `PASS | PARTIAL | NOT PROVEN` for checks (`AGENT-TEAMS.md` §0.8) at implementation level only.

**Restrictions:** global §2.2; no test may construct a human participant, fill a measurement field, or mark a seat RUN; no test may assert a "wow"/100× outcome; corrupted fixture must make its check exit non-zero; no background process or server start.

**Deliverables:** the named test files; `$HANDOFFS/M-09-handoff.md` with raw output of every suite.

**Acceptance commands:**
```bash
node --test "$ROOT/engine/tests/js/*.test.mjs"
python3 -m unittest discover -s "$ROOT/engine/tests/python"
python3 "$ROOT/scripts/hux.py" verify
bats "$ROOT/tests/verify_meta.bats"
```
Expected: all four exit 0; `hux verify` prints `NOT PROVEN (offline fixtures)` and does **not** include the new commands as dependencies; a corrupted-fixture negative test exits non-zero and is recorded as such. Any unrun suite is NOT PROVEN.

**Stop:** a green corrupted fixture, a new `verify-*` recipe, a synthetic-as-human test, or a fabricated raw output → freeze + incident note.

---

### M-10 — integration into `hux verify`, packaging and handoffs

**Source of demand:** `engine/README.md` §79–99 (Engine checks invocable through one entry point; aggregate contract unchanged until a five-step Architect amendment); bible §13 amendment procedure; `AGENT-TEAMS.md` §2.5 handoff artefacts.
**Agent recipe (exact):** TEAM-BUILD **BL-1** orchestrator + **GV-1** Architect + **GV-2** recorder, opencode `general`, `CUSTOM RECIPE: additive integrator — expose all new commands through the one hux entry point as an opt-in moonshot lane without changing the offline verify aggregate or adding a verify-* recipe; package zero-dependency, unversioned-release-free; record every handoff with raw output and unchanged gate truth.` No gate claim, no git, no publishing.

**Variables:** edit `$ROOT/scripts/hux.py` only at the `add_subparsers` block (currently `doctor|verify|build|status`, near line 650) to register `foundry|challenge|prereg|capture|claim-gate|simulate|verify-moonshot`; `$ROOT/justfile` is **not** edited (eight-recipe invariant); `$ROOT/engine/python/pyproject.toml` stays `version 0.1.0`, `dependencies = []`, no build-system stanza, no lockfile, no release automation; `$ENGINE_JS/package.json` stays zero-dep with existing exports. `$ROOT/scripts/hux.py` label stays `NOT PROVEN (offline fixtures)`. If the aggregate ever must include Engine/moonshot checks, GV-1 files a five-step ADR amendment (bible §13) with displaced decision moved to §Alternatives — **not in this packet**.

**Restrictions:** global §2.2; no new just recipe, no workflow YAML, no CI, no push, no package publication, no version bump without an ADR, no gate-status recolouring; the new opt-in lane is evidence only.

**Deliverables:** the `hux.py` subcommand diff; `$LEDGER` append (one row per packet M-01…M-10); `$VAULT/30-EVIDENCE/reviews/handoffs/M-FLEET-build-synthesis.md`; `$HANDOFFS/M-10-handoff.md`; `$VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` **new dated entry D-041** recording this plan and its limits (see §5.2) — written as an append, with D-001…D-040 untouched.

**Acceptance commands:**
```bash
python3 "$ROOT/scripts/hux.py" verify-moonshot --root "$ROOT" --format text
python3 "$ROOT/scripts/hux.py" verify
just --justfile "$ROOT/justfile" verify-engine
mkdocs build --strict --site-dir /tmp/opencode/hux-lab-site
for f in M-01 M-02 M-03 M-04 M-05 M-06 M-07 M-08 M-09 M-10; do test -f "$HANDOFFS/$f-handoff.md" || exit 1; done
```
Expected: `verify-moonshot` exits 0 and every line carries `NOT PROVEN (offline fixtures)`; `hux verify` output is byte-identical to the pre-integration run; `verify-engine` exits 0; strict build exits 0; all ten handoffs exist with raw output + EXIT. No gate was run or greened.

**Stop:** an aggregate change without an ADR amendment, a new `verify-*` recipe, a gate recolour, a push, or a claim token → freeze + incident note.

---

## 4. Supervision protocol

1. **Sequential independent chain.** Every packet hands off to **AS-1 Supervisor** (vision alignment, `ON_TRACK | NEEDS_WORK`, scored against V1–V9 with "newest never wins"), then **AS-2 Reviewer** (correctness/coherence, default `NEEDS_WORK`, re-open every cited file, resolve every finding ID, mandatory negative controls, ≥3/file and ≥36/cycle spot-check), then **AS-3 Evidence Auditor** (re-run the exact acceptance commands read-only, confirm the control fails and the signer is not the author, `REPRODUCED | NOT REPRODUCED`). The three verdicts are independent; the final stance is the **weakest** (fail-closed).
2. **No self-certification.** The author of a packet is never its supervisor, reviewer or auditor. AI verdicts are advisory only; a named, non-author human sign-off is required at a real gate and is not supplied by this programme.
3. **Raw output or nothing.** Every acceptance command's raw output and EXIT code is pasted into the named handoff with a date and the shared Trace line. An unpasted or unrunnable check is **NOT PROVEN** — never inferred, never softened to PASS.
4. **Bounded retries.** Acceptance fails → narrow scope and retry once with the same worker/recipe → BL-1 re-decomposes with an alternate mechanism → degraded skeleton + `NOT PROVEN — blocked` handoff → NEEDS_WORK → human owner. Max **3** loops; two consecutive unchanged verdicts = plateau → stop and escalate. No "fix forward".
5. **Stop conditions (immediate freeze).** Corpus/canon/baseline byte change; credential or `git`/`gh` use by an agent; banned class or new `verify-*` recipe; any `wow`/100×/accessible/validated/conformance string, score, measurement or synthetic participant presented as human; two workers needing the same file; acceptance command cannot be run. On trigger: freeze all writes, quarantine the artefact, open a dated incident note in `$VAULT/40-OPERATIONS/`, notify the owner — never self-resolve.
6. **Mandate-specific Emergency triggers (D-040).** A seat marked RUN, a fabricated sign-off, spending money, a measurement presented while GATE-1 is NOT GREEN, or a corpus edit without a checksum-proven commit → Emergency lane, not a retry.
7. **Value check on every deliverable.** AS-1 appends to `$VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md`; AS-2 to `reviewer-consistency.md` + `reviewer-defect-register.md`; AS-3 to `evidence-reaudit.md`. The lab and foundry are judged on whether they are runnable, offline, evidence-bound and honest — **never** on whether they are "impressive".
8. **Gates untouched.** Nothing in this programme runs, advances or greens GATE-0/1/2. Any claim that a packet "achieved" an outcome is a defect, not a result.

---

## 5. PACE register

### 5.1 Decisions that bind this programme (quoted, not re-decided)

| Decision | Record | Binding effect on M-01…M-10 |
| --- | --- | --- |
| **D-024 / D-028 / D-031** | `PACE-DECISION-FRAMEWORK.md` §14–§17 | Volunteer recruitment deferred; owner refuses the designated commitment; seats S1–S5 `NOT RUN`. No agent may book, proxy or invent a participant (M-05/M-07 refusal paths). |
| **D-032** | §16 | Time-boxed construction exception through 2026-12-13 under non-negotiables (a)–(g); all artefacts unvalidated by construction. |
| **D-033…D-039** | §16 | Three prototypes (calm completion, honest wait, consent symmetry), lint tool, AT protocol, calm instrument, publish recipe; C-08 scope ruling stays advisory/conditional; guardrail-only Alternate if a claim or measurement is attempted in the box. |
| **D-040** | §17 | Owner authority recorded; scope expansion for O-06/O-19; **gates unchanged**; human-only blockers not transferred; obstacles cleared by alternate implementations, never invented evidence. This plan is its delivery decomposition. |

### 5.2 New entry to be appended by M-10 (wording fixed here, recorded not claimed)

> **D-041 — Moonshot build plan: ten executable packets, gates unchanged.** Date 2026-11-29. Authority: `OWNER-MANDATE.md` §1–§5, PACE D-040, `CONSTRUCTION-EXCEPTION.md` §6 (O-06/O-19 scope lifted to build foundry/challenge/generative work only). **Primary (P):** write the lab + foundry and their evidence/measurement plumbing as runnable offline code with tests, under exception non-negotiables (a)–(g); site is a demo host only; every output stamped NOT PROVEN; no "wow" claim. **Alternate (A):** if a required human/credential/gate artefact is unavailable, implement an alternate offline fixture or guardrail-only artefact and log it; never invent evidence. **Contingency (C):** quarantine unvalidated output, publish nothing, count no Wave 2 progress. **Emergency (E):** freeze on a fabricated participant, sign-off, measurement, spend, corpus edit or claim. **Result:** AUTHORITY RECORDED — gates unchanged; GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate run, no git write, no credential, no invented person, no green claim. **Unblock:** any outcome claim still needs green GATE-1, applicable GATE-2 check, real human artefacts O-01…O-05 and a named non-author sign-off.

### 5.3 PACE lanes for every packet

- **P (primary):** build as specified, offline, zero cost, stamped, with tests and raw output.
- **A (alternate):** alternate implementation for an obstacle (local fixture, no-network path, stub adapter) — reversible, logged.
- **C (contingency):** preserved asset + provenance, `NOT PROVEN`, quarantine, outcome deferred.
- **E (emergency):** freeze, quarantine, dated incident note, notify owner.

---

## 6. Cross-packet acceptance summary

| Packet | One-line gate (implementation only) | Negative control that must fail | Stamp |
| --- | --- | --- | --- |
| M-01 | foundry emits ≥3 resolvable contracts | verbatim-name candidate → exit 2 | NOT PROVEN |
| M-02 | challenge prints only real verbatim IDs | unknown ID / upgrade → exit 2 | NOT PROVEN |
| M-03 | 17 arms mount via `bootHux`, no network | control mounted by default → test fails | NOT PROVEN — advisory, not a validated outcome |
| M-04 | five runnable patterns + five control detections | bad arm detected as good → test fails | UNVALIDATED PROTOTYPE — NOT A CLAIM |
| M-05 | prereg/gatekeeper refuse incomplete claims | synthetic complete claim → exit 2 | NOT PROVEN — advisory, not a measurement |
| M-06 | validator exits 0 on verbatim bindings | drifted field → non-zero | NOT PROVEN |
| M-07 | synthetic rows labelled, no human field | `--as-human` → exit 2 | SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM |
| M-08 | import surface findable, strict build 0 | banned token in how-to → grep hit | NOT PROVEN |
| M-09 | all suites run; corrupted fixture non-zero | corrupted fixture going green → stop | NOT PROVEN (offline fixtures) |
| M-10 | opt-in `verify-moonshot`, aggregate byte-identical | aggregate change without ADR → stop | NOT PROVEN (offline fixtures) |

**Final honesty statement.** This plan does not contain a single measured result, a real participant, a sign-off, a "wow" claim or a green gate. It converts the owner's written mandate into ten file-scoped, offline, testable packets whose outputs are artefacts to be measured later. The 12-year gap is not closed by writing this plan; it is closed only if the lab and foundry are actually built, run with tests, and — under a green GATE-1, the applicable GATE-2 check and named non-author human sign-off — measured. Until then: **NOT PROVEN**.

*End of MOONSHOT-BUILD-PLAN.md. Update the plan first; mirror decisions into the ADR and the on-disk governance files only via the five-step procedure. Never leave two live defaults.*
