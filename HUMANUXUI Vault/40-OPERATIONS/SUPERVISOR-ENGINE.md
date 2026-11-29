<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Supervisor-Engine — HUMANUXUI Engine v0.1 value / vision check

**Role:** Custom-Recipe Supervisor (bible §3.2) · **Recipe:** product-over-catalogue value monitor.
**Date:** 2026-11-29 · **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
**Sources read in full:** `ENGINE-BUILD-PLAN.md` (E-01…E-08), `HUMANUXUI Vision.md` (V1–V9),
bible §3.2 / §3.4 / §10 / §11.1, handoffs E-03, E-07, E-08.
**Status:** file-backed supervisor artefact. **Report label: NOT PROVEN — advisory evidence, not a gate.**
No gate advanced. No "wow" / validated / certified / accessible claim is made here.

---

## 0. Independence statement (no self-reports accepted)

Every acceptance claim below was **re-derived by this supervisor by re-running the command in
the repo root**, not copied from an author handoff. Observed runtime is Node **v24.22.3** and
Python **3.12.15** (both reported, not asserted against the pinned 26.13.1 / 3.15.2 targets).
`reuse` 6.3.0. The concurrent reviewer artefact `REVIEWER-ENGINE.md` was read for context only;
no verdict here rests on it. Agents' handoff text was treated as a claim to test, not evidence.

## 1. Executive verdict

> **Product value: ON_TRACK. Build completion: NEEDS_WORK (bounded, metadata/decision-level).**
> No OFF-VISION element was found: the eight packets produce importable, usable code, not pages;
> no proprietary dependency, CDN, analytics, telemetry, surveillance, network call, credential
> read, or recycled demo logic; no "wow"/validated claim. The functional core passes every
> re-run check. The build is **not done** under plan §8 because (a) only 3 of 8 packet handoffs
> exist and the E-08 supervisor/reviewer/architect fields remain PENDING, (b) `reuse lint` is
> worsened by Engine-introduced metadata defects, and (c) two E-07 defects and the two E-08
> integration decisions have no Architect-recorded single live default.

## 2. Re-run evidence (raw result + exit code)

| Check | Command (root-relative) | Observed result | Exit |
| --- | --- | --- | ---: |
| JS barrel import | `node --input-type=module -e '…import(file://…/engine/js/index.js)'` | 5 primitives + `CONTROL_ARMS` present | 0 |
| Import-time purity | grep primitives for window/document/fetch/XHR/localStorage | no match | 1 (good) |
| Canon query | `PYTHONPATH=engine/python python3 -c 'import hux_engine as h; print(h.stats())'` | 627 findings / 1,566 repos; `NOT PROVEN` label | 0 |
| CLI positive | `… hux_engine.py audit tools/fixtures/…/positive --format json` | 18 findings, DP-* tokens, stamp present | 1 |
| CLI negative | `… audit tools/fixtures/…/negative --format text` | 0 findings (zero false positives) | 0 |
| CLI input errors | missing path; empty directory | fail-closed messages | 2 / 2 |
| JS suite (plan's literal command) | `node --test engine/tests/js` | MODULE_NOT_FOUND — **E-07 defect A reproduced** | 1 |
| JS suite (glob form) | `node --test engine/tests/js/*.test.mjs` | 12/12 pass | 0 |
| Python suite | `PYTHONPATH=… python3 -m unittest discover -s engine/tests/python -v` | 13/13 pass | 0 |
| Corrupted fixture (plan's literal command) | whole copied tree + `EXPECT:` comment | exit 1 **also on uncorrupted copy** (18 findings) — **E-07 defect B reproduced** | 1 (not proof) |
| Corrupted fixture (isolated) | negative-only copy; clean vs real DP-NAG-001 injection | 0 → 1, `DP-NAG-001` present | 0 → 1 |
| Evidence map | `python3 engine/validate_evidence_map.py …` | 17 bindings, 66 refs, 12 rule IDs, 39 seed IDs resolved; verbatim fields | 0 |
| Map claim gate | grep forbidden tokens in `engine/evidence-map.json` | no match | 1 (good) |
| Token determinism | two `render_tokens.py` renders + `cmp` (both + committed CSS) | byte-identical | 0 |
| Token hygiene | grep CSS for URL/@import/gtag/analytics; reduced-motion | no hits; reduced-motion present | 1 / 0 |
| Example imports | grep app.js for barrel path, network calls; index.html for tokens.css; `node --test example.test.mjs` | import present, no network, tokens linked, 12/12 | 0 / 1 / 0 / 0 |
| Engine target | `just --justfile justfile verify-engine` | JS + Python suites pass, stamp present | 0 |
| Integration | `python3 scripts/hux.py verify` | all three Engine steps listed with stamp | 0 |
| Integration negative control | `env NODE=/nonexistent/node python3 scripts/hux.py verify` | failed step propagates to aggregate | 1 (required) |
| Licensing | `python3 -m reuse lint` | **EXIT 1** — 2 invalid expressions + missing metadata (see §5/D1–D3) | 1 |
| Corpus integrity | SHA-256 of all manifest entries | 78/78 match | 0 |
| Provenance | `git status` / `git diff` on research, psychology-research, future-stack, canon, evidence, both vision files; gate files | clean; justfile diff additive only | — |

## 3. Per-packet verdicts (value score ON_TRACK / NEEDS_WORK)

| Packet | Value score | Verdict | Supervisor finding |
| --- | --- | --- | --- |
| **E-01 JS core** | HIGH | **ON_TRACK** | Five real pure ESM primitives, no DOM/clock/network/global mutable state at import; control arms exported only from primitive files, barrel exposes frozen *names* only. Actual code, not a page. No E-01 handoff file exists (see A1). |
| **E-02 Python canon** | HIGH | **ON_TRACK** | Stdlib-only read-only JSONL query API; 627/1,566; unknown IDs omitted not invented; no "validated" accessor; drift fails closed. No E-02 handoff file. |
| **E-03 CLI audit** | HIGH | **ON_TRACK** | Real offline scanner, exit 0/1/2 exact, zero false positives on five negatives, advisory IDs carry original PARTIAL/HIGH labels, explicitly not a gate/score/badge. Handoff present. Cited restatement, not relabelled third-party output. |
| **E-04 tokens + CSS** | HIGH value / MEDIUM completion | **NEEDS_WORK (metadata only)** | Deterministic byte-identical projection, system stack only, reduced-motion rest state, no CDN/@import/analytics. But generator carries an invalid licence-tag expression (D1). No E-04 handoff file. |
| **E-05 example consumer** | HIGH | **ON_TRACK** | Real ESM import of the barrel; negative controls imported directly and gated behind `?arm=control`, labelled on screen; no reimplemented primitive body; HTML is harness only, not centrepiece. Handoff missing. |
| **E-06 evidence map** | HIGH | **ON_TRACK** | 66 references resolve verbatim against canon; confidence/replication/verdict/provenance copied unchanged; advisory label; forbidden claim tokens rejected; rule cross-check enforced. No E-06 handoff file. |
| **E-07 tests** | HIGH (suite) / MEDIUM (record) | **NEEDS_WORK (decision debt)** | Genuine negative controls: default-vs-control asserted per primitive; in-suite corrupted-fixture test is a real flip (0 → 1, DP-NAG-001). Two open defects at the *command/text* level (§6), unamended. |
| **E-08 integration** | MEDIUM | **NEEDS_WORK** | Engine steps genuinely in `hux verify`; aggregate byte-for-byte unchanged; 8-recipe invariant preserved; failing step propagates. Packaging metadata incomplete (D1–D3); two decisions recorded but Architect verdict PENDING. |

## 4. Product-over-catalogue check and OFF-VISION list

The recipe asks whether each packet yields **importable, usable code** rather than documentation
or a demo page. Answer: yes for E-01/02/03/05/06; tokens (E-04) are generated CSS plus a
deterministic generator, not a page; tests (E-07) and integration (E-08) are executable
artefacts. No standalone HTML marketing/demo page is the primary deliverable of any packet.

**OFF-VISION list: empty of substantive violations.** Specifically checked and cleared:
proprietary/paid SDK or dependency (`package.json` and `pyproject.toml` both zero deps);
CDN or remote font/CSS; analytics, telemetry, tracking pixel, cookie or beacon; network call or
credential read in any Engine path; surveillance element; recycled prototype HTML as product;
"wow", 100×, "validated", "certified", "accessible" as an affirmative claim. Apparent string hits
for these terms are all negations ("no analytics hook", "not a validated outcome"), detection
vocabulary in the CLI rule table, or the validator's forbidden-token list — not claims.
The Vision's "impressive"/100× demand is correctly treated as an **open demand**, not a claim.

**Latest-vs-durable / currency concerns (low):** `engine/js/package.json` declares
`engines.node: ">=20"`, looser than the plan's pinned 26.13.1 LTS target; the plan's §10.2 pin
policy wants re-verified pins, so record or reconcile (A4). `package.json` has `"private": true`
— acceptable: no publication attempted. No framework, docs site, backend, AI feature, workflow
YAML, lockfile of paid deps, or new stack layer was introduced.

## 5. Licensing defect detail (reuse lint EXIT 1)

Literal second licence tag inside the generator string makes REUSE 6.3.0 parse a malformed
expression in `engine/tokens/render_tokens.py`; the generated CSS header itself is clean.
Seven new JS files carry a licence ID but no copyright notice; two JSON files carry SPDX as
JSON keys (unreadable to REUSE) with no sidecar. Whole-project failure is therefore partly
pre-existing baseline, but **Engine files worsen it** — fix required (A2). Ignored
`__pycache__/*.pyc` entries are not deliverables (covered by `.gitignore`).

## 6. Deviation ruling

**(a) E-07 defect A — Node directory argument. Ruling: acceptable deviation, but MUST be
fixed at the record level (not waived).** Re-run confirms `node --test engine/tests/js` exits 1
(MODULE_NOT_FOUND) on observed Node v24.22.3; the glob form runs all 12 tests and is already what
`verify-engine` and `hux verify` execute. No false green hides in the shipped path, so this is
not a code defect. But the literal plan acceptance command remains NOT PROVEN on the observed
runtime; per plan §6 the text must be amended through an Architect decision with date and
evidence, not silently changed by an implementer.

**(b) E-07 defect B — trivial command-level meta-test. Ruling: acceptable as written only if
recorded; the property itself is genuinely proven.** The plan's whole-tree command exits 1 even
on an uncorrupted copy (18 findings from `positive/`), so that exit does not demonstrate
corruption detection. The in-suite `test_corrupted_fixture.py` is a real negative control
(isolated `negative/` copy → 0; real DP-NAG-001 injection → 1), which this supervisor re-ran
independently. Accept the suite proof; amend the acceptance command to audit the isolated
`negative/` copy so the documented command matches the real flip.

**(c) E-08 glob form and alias choice. Ruling: acceptable, correctly recorded, record
incomplete.** Using `engine-verify*` recipes behind `verify-engine*` aliases preserves the
existing eight-`verify*` recipe invariant measured by `tests/verify_meta.bats`, and the glob form
works on both observed and pinned Node. Both are honest, in-handoff decisions — not hidden
changes, not gate changes. They still need the Architect's single-live-default record and the
E-08 PENDING verdict fields filled (A3).

## 7. Gap-closure map / missing coverage

| Known gap | Status this cycle |
| --- | --- |
| Dark-pattern detection | Closed by E-03 + E-06 (cited rule IDs, zero FP negatives) |
| Canon read-only / count drift | Closed by E-02 (627/1,566, fail-closed sandbox test) |
| Negative controls | Closed per primitive and in the CLI meta-test |
| Importable product, not page | Closed by E-01/E-05 (import grep + tests) |
| Deterministic generation | Closed by E-04 (two renders + cmp) |
| Gate integration without silent change | Closed by E-08 (aggregate untouched, propagation proven) |
| Provenance (78-file corpus) | Closed: 78/78 hash-match, no protected-dir diff |
| **Per-packet handoff evidence** | **Open:** only E-03/E-07/E-08 exist; five packets lack file-backed raw output and supervisor/reviewer verdicts |
| **REUSE metadata** | **Open:** D1–D3; `reuse lint` exit 1 with Engine files implicated |
| **Architect decisions for E-07/E-08 deviations** | **Open:** E-08 handoff lines 276–278 still PENDING |
| Human validation / "wow" / accessibility conformance | **Not in scope; still open** — no measurement, no claim |

## 8. Overall verdict and required actions

**Verdict: NEEDS_WORK** (product value ON_TRACK; defects are bounded metadata/decision debts,
not functional failures). Required before this corrective build can be called done under §8:

- **A1 — Evidence discipline (plan §6.4).** File handoffs for E-01, E-02, E-04, E-05, E-06 with
  raw acceptance output, timestamp and exit code; fill the PENDING Supervisor / Reviewer /
  Architect fields in `E-08-handoff.md` (lines 276–278). Arrival order: Supervisor → Reviewer →
  Architect; no author approves their own packet.
- **A2 — REUSE metadata.** Clear D1–D3 so no Engine file is flagged: neutralise the duplicated
  tag text in the generator without changing emitted CSS; add copyright notices to the seven JS
  files and JS README; add `.license` sidecars for `engine/evidence-map.json` and
  `engine/js/package.json`. Acceptance: `reuse lint-file` clean for each new Engine file; whole
  project `reuse lint` back to its documented baseline; two renders still byte-identical to the
  committed CSS.
- **A3 — Architect five-step amendment (plan §6).** Record one live default for: E-07 acceptance
  command → shell-quoted `*.test.mjs` glob; E-07 meta-proof → isolated `negative/` copy only;
  E-08 alias + glob decisions. Move displaced text to §Alternatives; date and version the record.
- **A4 — Low / record-only.** Reconcile or explicitly record `engines.node: ">=20"` against the
  pinned Node 26.13.1 LTS target.
- **A5 — Maintain.** Keep GATE-0/1/2 NOT GREEN as in `GATE-STATUS.md`; keep corpus and canon
  byte-identical; keep the `verify` aggregate unchanged; publish no "wow"/validated/accessible/
  certified claim and do not promote the E-05 harness to the primary deliverable.

**Supervisor re-assessment trigger:** A1–A3 complete with raw output pasted and the three
verdicts file-backed; then this artefact may move to ON_TRACK for completion. Nothing here
advances a gate or converts advisory evidence into a product claim.

*End of SUPERVISOR-ENGINE.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
