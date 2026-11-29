<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Reviewer-Engine — HUMANUXUI Engine v0.1 correctness/coherence review

**Role:** Reviewer (correctness + coherence), per `ENGINE-BUILD-PLAN.md` §6. AI review is advisory only; it is not a human sign-off and advances no gate.
**Date:** 2026-11-29 · **Root:** `/home/nedaktov/Desktop/HUMANUXUI` · **Default verdict:** NEEDS WORK.
**Gate truth (unchanged):** GATE-0 / GATE-1 / GATE-2 NOT GREEN; Wave 2 closed. This build does not advance a gate.
**Report label on all Engine output:** `NOT PROVEN — advisory evidence, not a gate`.

## VERDICT: NEEDS WORK

Functional core is sound: 12/12 JS tests, 13/13 Python tests, CLI exit codes 0/1/2 exact, zero false positives on negatives, 66/66 evidence-map bindings resolve verbatim, deterministic primitives, no network/CDN/analytics, corpus byte-identical, gates unchanged, failing Engine step propagates through `hux verify`. **It is not CERTIFIED** because `reuse lint` still exits 1 with a defect *newly introduced by this build*, nine new files lack REUSE-recognisable metadata, two E-07 defects remain unamended by an Architect decision, and the per-packet review/handoff protocol is incomplete (only E-03/E-07/E-08 handoffs exist; Reviewer/Architect verdicts are PENDING). These are metadata/decision debts, not functional failures — one bounded revision cycle should clear them.

---

## 1. Commands executed — raw outputs and exit codes

### 1.1 `node --test engine/tests/js/*.test.mjs` — EXIT 0
```
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (4.84365ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.643979ms)
✔ barrel exports exactly the five primitives (4.483726ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.917246ms)
✔ blamelessError default: condition blamed, input preserved, one next action (6.434106ms)
✔ blamelessError negative arm blames the person; default arm never does (3.895944ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (4.459299ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (1.721537ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (8.428557ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.775651ms)
✔ verifiedCompletion default: done only after exact write + read-back (4.539316ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.693114ms)
ℹ tests 12 / ℹ pass 12 / ℹ fail 0 / ℹ skipped 0
EXIT=0
```

### 1.2 `PYTHONPATH=engine/python python3 -m unittest discover -s engine/tests/python -v` — EXIT 0
```
test_deterministic_id_order_and_fresh_copies ... ok
test_frozen_counts_and_not_proven_label ... ok
test_sandbox_count_drift_fails_closed ... ok
test_unknown_id_is_omitted_never_invented ... ok
test_missing_path_exit_2 ... ok
test_negative_fixture_exit_0_with_zero_findings ... ok
test_positive_fixture_exit_1_with_cited_dp_rules_and_stamp ... ok
test_unresolved_advisory_token_is_a_hard_error_exit_2 ... ok
test_corrupted_negative_fixture_is_rejected ... ok
test_forbidden_claim_token_in_a_binding_is_rejected ... ok
test_real_map_passes_with_enforced_rules_crosscheck ... ok
test_unknown_rule_binding_rejected_against_rules_json ... ok
test_unresolved_finding_id_is_rejected ... ok
Ran 13 tests ... OK
EXIT=0
```

### 1.3 CLI exit-code contract — all three exact
```
audit positive --format json → "finding_count": 18, 18 DP-* findings, "status": "findings present", EXIT=1
audit negative --format json → "finding_count": 0, "findings": [], "status": "no findings", EXIT=0
audit /nonexistent --format json → ERROR: audit path does not exist: /nonexistent, EXIT=2
```
Positive report carries `label: NOT PROVEN — advisory evidence, not a gate`, `version: 0.1.0`, `advisory_resolution` with six PARTIAL/HIGH citations, and a `vocabulary_source` explicitly crediting `tools/dark_pattern_lint.py` (no relabelling).

### 1.4 Evidence-map validator — EXIT 0
```
NOT PROVEN — advisory evidence, not a gate
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
version: 0.1.0
label: NOT PROVEN — advisory evidence, not a gate
bindings: 17
finding references checked: 66
rule-ID keys checked: 12
section 1.1 seeds resolved: 39
verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance
EXIT=0
```
**Independent cross-check** (reviewer-written read-only script, not the build's validator):
```
map version/label: 0.1.0 | NOT PROVEN — advisory evidence, not a gate
bindings: 17
binding entries checked: 66
problems: 0
```
All 66 entries: `finding_id` resolves in `canon/data/findings.jsonl`; all four fields byte-equal to canon; no `validated`/`certified`/`wow` in `role` or `note`.

### 1.5 `just --justfile justfile verify-engine` — EXIT 0
```
node --test ".../engine/tests/js/*.test.mjs" → 12 pass, 0 fail
python3 -m unittest discover -s ".../engine/tests/python" → Ran 13 tests ... OK
HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)
EXIT=0
```

### 1.6 `python3 scripts/hux.py verify` — EXIT 0
```
[hux] engine step just verify-engine: EXIT=0; NOT PROVEN (offline fixtures)
[hux] engine step engine-js: node --test: EXIT=0; NOT PROVEN (offline fixtures)
[hux] engine step engine-py: python3 -m unittest: EXIT=0; NOT PROVEN (offline fixtures)
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
EXIT=0
```
**Failing-step propagation, re-run independently** with `env NODE=/nonexistent/node python3 scripts/hux.py verify`:
```
[hux] engine step just verify-engine: EXIT=1; NOT PROVEN (offline fixtures)
[hux] VERDICT: FAILED steps = just verify-engine
[hux] step just verify-engine: EXIT=1
EXIT=1
```
No skip, no cached green. Engine steps are present in the one command and can fail it.

### 1.7 Token regeneration — EXIT 0 / cmp 0
```
python3 engine/tokens/render_tokens.py --tokens engine/tokens/tokens.json --out /tmp/hux-tokens-1.css → RENDER1_EXIT=0
python3 engine/tokens/render_tokens.py --tokens engine/tokens/tokens.json --out /tmp/hux-tokens-2.css → RENDER2_EXIT=0
cmp 1 2 → CMP_EXIT=0 ; cmp /tmp/hux-tokens-1.css engine/tokens/tokens.css → CMP_COMMITTED_EXIT=0
```
(First reviewer invocation used positional args and failed with `error: the following arguments are required: --tokens, --out`; re-run with the documented E-04 command form passed. Not a build defect.)

### 1.8 `node --check examples/tidy-note/app.js` — EXIT 0 (no output)

### 1.9 `reuse lint` — EXIT 1
```
# SUMMARY
* Bad licenses: 0
* Deprecated licenses: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 1
* Files with copyright information: 291 / 311
* Files with license information: 298 / 311
Unfortunately, your project is not compliant with version 3.3 of the REUSE Specification :-(
REUSE_EXIT=1
```
`reuse --version` = 6.3.0 (pinned). Whole-project exit 1 at Stage 0 is expected per AGENTS.md §8 — **but the invalid expression and several flagged files are new Engine files, so the Engine build worsened the baseline; see D1–D3.**

### 1.10 Corpus / manifest / provenance — EXIT 0
```
manifest: lines=78 expect=78
MANIFEST_EXIT=0
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
PROVENANCE_EXIT=0
```
`git diff justfile` and `git diff scripts/hux.py` show **only additive** Engine wiring; `verify:` recipe line 64 and its echo are byte-for-byte unchanged. `grep -Ec '^verify(-[a-z]+)*:' justfile` → `8` (ZB-A02 invariant intact). `tests/verify_meta.bats` 17/17 ok.

---

## 2. Deep checks (as requested)

| Check | Result | Evidence |
| --- | --- | --- |
| Zero false positives on negative fixtures | **PASS** | `finding_count: 0`, `findings: []`, exit 0; isolated corrupted-copy meta-test proves the 0→1 flip (§3) |
| Every evidence-map ID resolves, verbatim fields | **PASS** | 66/66 entries, 0 problems; 39 §1.1 seeds resolved; 12 rule IDs enforced |
| No `validated`/`certified`/`wow` *claim* | **PASS** | All occurrences are negations (`not a validated outcome`, `No "validated"... claim`, validator deny-list, test injection). No positive claim in any Engine deliverable or handoff. |
| Primitives deterministic; control arms out of default barrel | **PASS** | Runtime probe: all five return byte-identical JSON on repeated identical input (EXIT 0). No `Date`/`Math.random`/`fetch`/DOM in primitives. Barrel exports five functions + frozen `CONTROL_ARMS` **name strings only**; `*Control` implementations are named exports from primitive files, not re-exported by `index.js`. |
| No network / CDN / analytics | **PASS** | Scan of `engine/` + `examples/` finds only prose negations ("no CDN", "no analytics") and a test assertion forbidding `fetch/XMLHttpRequest/http`. `cli.py:76 "analytics"` is a dark-pattern detector word, not analytics code. |
| Corpus untouched; gates unchanged | **PASS** | 78/78 manifest, empty provenance diff, additive-only gate diffs, 8 verify recipes, 17/17 meta-bats |
| No fabricated PASS | **PASS** with note | Handoffs state NOT PROVEN / PENDING; `GATE: PASS` lines are pre-existing offline-fixture outputs explicitly labelled `NOT PROVEN (offline fixtures)`, not new gate claims. |

### Runtime determinism raw output (reviewer probe)
```
verifiedCompletion DETERMINISTIC {"state":"pending","done":false,"written":true,"verified":false,"stamp":"NOT PROVEN — advisory, not a validated outcome"}
honestProgress DETERMINISTIC {"value":0.4,"max":10,"label":"4 of 10 real work units — NOT PROVEN — advisory, not a validated outcome",...}
symmetricConsent DETERMINISTIC {"granted":["a"],"effects":{...},"stamp":"NOT PROVEN — advisory, not a validated outcome"}
blamelessError DETERMINISTIC {"attribution":"condition","condition":"queue full","message":"This did not complete because queue full.",...}
adaptiveDepth DETERMINISTIC {"depth":0,"fade":1,"workedExampleFirst":false,"userControlledDial":true,...}
DETERMINISM_EXIT=0
```

---

## 3. E-07's two open defects — honest assessment

**Defect A (acceptance command, still open as decision debt).** E-07 handoff §"Acceptance command 1" records `node --test "$TESTS/js"` → EXIT 1 (`MODULE_NOT_FOUND`) on observed Node v24.22.3. Re-run confirmed verbatim:
```
Error: Cannot find module '/home/nedaktov/Desktop/HUMANUXUI/engine/tests/js'
NODE_DIR_EXIT=1
```
The equivalent documented glob form passes 12/12. Cause is documented (nodejs/node #64555: since Node 21 a directory argument is a module/glob entry, not a recursive test dir); the pinned target is Node 26.13.1 LTS, observed 24.22.3. **Assessment:** not a code defect — all 12 tests genuinely run via `hux verify` and `verify-engine`, and E-08 handoff §2 records the glob form as an integration decision. But the *literal* E-07 acceptance command remains unproven on the observed runtime, and E-08's "Reviewer / Architect" verdicts are PENDING (lines 277–278). Per plan §6 this needs an Architect-recorded amendment of the acceptance command, not a silent waiver. Exact fix: amend E-07 acceptance command 1 to `node --test "$TESTS/js"/*.test.mjs` (shell-quoted glob) and record the change with an Architect decision + date in `E-07-handoff.md` and `E-08-handoff.md`.

**Defect B (meta-proof strength, open at command level, closed inside the suite).** Plan §E-07 line 303 audits the *whole* copied tree `/tmp/hux-bad-fixture`, which already contains `positive/`; E-07 handoff §"Acceptance commands 3 and 4" proves an uncorrupted whole-tree copy also exits 1 with `finding_count 18`, so that non-zero does **not** prove corruption detection. **Assessment:** the underlying property *is* genuinely proven — reviewer re-ran `PYTHONPATH=engine/python python3 engine/tests/python/test_corrupted_fixture.py -v`:
```
test_corrupted_negative_fixture_is_rejected ... ok
Ran 1 test ... OK
EXIT=0
```
That test copies **only `negative/`**, asserts baseline exit 0 / zero findings, appends real nagging copy to the `EXPECT: NONE` file, then asserts exit ≠ 0, `finding_count > 0`, `DP-NAG-001` present, and `NOT PROVEN` label. The `EXPECT:` marker is not used as a scanner pattern. Exact fix: change acceptance command 3 to audit `/tmp/hux-bad-fixture/negative` (so the 0→1 flip is observable from the command line), and cite `test_corrupted_fixture.py` as the authoritative flip proof in `E-07-handoff.md`. Requires the same §6 Architect amendment.

**Assessment summary:** both defects are real and unamended, but neither hides a false green in the shipped Engine path — `hux verify` already executes the working glob form and the suite-level flip test. They block CERTIFICATION on documentation/decision grounds, not on behaviour.

---

## 4. Defects found by this reviewer (with exact fix)

**D1 — Medium — `engine/tokens/render_tokens.py:22-23`: new invalid SPDX License Expression.**
```
reuse lint-file engine/tokens/render_tokens.py
engine/tokens/render_tokens.py: invalid SPDX License Expression 'Apache-2.0 OR MIT */",'
```
<!-- REUSE-IgnoreStart: the quoted defect text below intentionally contains literal SPDX tag text -->
The generated-CSS header is embedded as Python string literals containing a literal CSS licence comment. REUSE 6.3.0 parses the second occurrence as an SPDX tag whose expression runs to end-of-line, producing the single invalid-expression count. `tokens.css` itself is clean. **Fix:** wrap the two generator lines with REUSE-Ignore markers (the same technique used in `evidence/reuse-lint.md`), or assemble the tag from concatenated fragments in code. Acceptance: `reuse lint-file engine/tokens/render_tokens.py` EXIT 0 **and** two renders + `cmp` against committed `tokens.css` still EXIT 0.
<!-- REUSE-IgnoreEnd -->

**D2 — Low/Medium — seven new files carry a license ID but no `SPDX-FileCopyrightText`.**
```
reuse lint: "The following files have no copyright information:"
* engine/js/README.md
* engine/js/index.js
* engine/js/primitives/{adaptive-depth,blameless-error,honest-progress,symmetric-consent,verified-completion}.js
```
All have `SPDX-License-Identifier: Apache-2.0 OR MIT` on line 1 but no copyright line, against plan §3.1 ("All new files carry SPDX headers") and §8.7 ("SPDX headers"). **Fix:** add as line 2 in each JS file `// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors`, and in `engine/js/README.md` `<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->`. Acceptance: `reuse lint-file` EXIT 0 for all seven; JS syntax and the 12 tests unchanged.

**D3 — Low — two new JSON deliverables have no REUSE-recognisable metadata.**
```
reuse lint-file engine/evidence-map.json → no license identifier / no copyright notice
reuse lint-file engine/js/package.json  → no license identifier / no copyright notice
```
Both embed SPDX as JSON keys (`evidence-map.json:2-3` uses `"SPDX-FileCopyrightText": "2026 Ned Aktov"`), which REUSE cannot read as a header, and neither has a sidecar. House pattern already exists (`engine/tokens/tokens.json.license`). **Fix:** add `engine/evidence-map.json.license` and `engine/js/package.json.license` containing:
```
SPDX-License-Identifier: Apache-2.0 OR MIT
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
```
(align the JSON key holder to the same string; do not edit canon). Acceptance: both `reuse lint-file` EXIT 0 and version/zero-dep assertions unchanged.

**D4 — Low — review/handoff protocol incomplete.**
`HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/` contains only `E-03-handoff.md`, `E-07-handoff.md`, `E-08-handoff.md` — no E-01, E-02, E-04, E-05, E-06 handoffs — and `E-08-handoff.md:276-278` marks Supervisor, Reviewer and Architect verdicts PENDING. Plan §4/§6 require author→Supervisor→Reviewer→Architect per packet with raw output pasted. **Fix:** file the five missing handoffs with raw acceptance outputs and dated role verdicts; record the two E-08 integration decisions (aliases-not-recipes; glob form) as an Architect decision. AI review remains advisory; human sign-off is not invented.

**Non-defect noise:** `reuse lint` also lists ten `__pycache__/*.pyc` files; these are generated and covered by `.gitignore` (`__pycache__/`, `*.py[cod]`), so they will not be committed. No fix required beyond not staging them.

---

## 5. Bounded research questions (external answers needed before fixing)

1. **REUSE sidecar validity for dual-licensed code JSON.** Does REUSE 6.3.0 accept `.license` sidecars carrying `Apache-2.0 OR MIT` (vs `CC0-1.0` used for data sidecars here) for `evidence-map.json` and `package.json`? Bound: scratch-copy test only — add candidate sidecars in `/tmp`, run `reuse lint-file` on both, require EXIT 0; no repo edit.
2. **Node acceptance-command target.** Does the pinned Node 26.13.1 LTS accept `node --test <directory>` (i.e. is E-07 defect A environment-only), or must the acceptance text be permanently amended to the glob? Bound: check nodejs/node #64555 and run the directory form on 26.x if available; decision recorded by Architect via §6 five-step, not guessed.
3. **Ignore-region vs fragment assembly for generated headers.** Does `# REUSE-IgnoreStart/End` around the two generated-header string literals clear `reuse lint-file` while preserving byte-identical CSS? Bound: scratch copy of `render_tokens.py`, two renders, `cmp` against committed `tokens.css`, `reuse lint-file` EXIT 0 — all three required.

---

## 6. Realistic certification

- **Functional correctness:** B+ — every behavioural and exit-code contract holds under re-run.
- **Evidence/citation integrity:** B+ — 66/66 verbatim bindings; no relabelling; no floating citations.
- **Packaging/REUSE coherence:** C — exit 1 with one build-introduced invalid expression and nine flagged new files.
- **Process coherence:** C — three of eight handoffs; no filed Reviewer/Architect verdicts; two E-07 defects unamended.
- **Overall:** **NEEDS WORK** (not FAILED; the defects are bounded and metadata/decision-level).
- **Production readiness:** NOT READY. GATE-0/1/2 remain NOT GREEN; this build is advisory residue, not a shipped product.
- **Re-assessment required after:** D1–D4 fixed with raw outputs pasted; both E-07 defects recorded via Architect amendment; `reuse lint-file` clean for every new Engine file; whole-project `reuse lint` back to its documented Stage-0 baseline (exit 1 only for the pre-existing corpus/vault gaps, not for any Engine file).

**Reviewer:** TestingRealityChecker (advisory AI review, not a human sign-off)
**Assessment date:** 2026-11-29
**Evidence location:** this file; raw command outputs in §1–§3; handoffs at `HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/`

---

# FINAL CERTIFICATION — 2026-11-29 (final gate, after fix verification)

**Verdict: CERTIFIED — implementation certified, not user validation; GATE-1/GATE-2 unchanged.**

Scope is deliberately narrow: this certifies the HUMANUXUI Engine v0.1 **implementation and its
offline evidence discipline only**. It is not a user test, not a usability/accessibility conformance
result, not a "wow"/validated/certified claim about any design, and not a gate advance. Human
sign-off stays with the authorised roles; AI review is advisory. GATE-1 remains **NOT GREEN** and
GATE-2 remains **blocked (0/6)**, verbatim from `40-OPERATIONS/GATE-STATUS.md` (unmodified by this
build).

## D1–D4 closure — verified by opening files and running commands, not by trusting claims

| Defect | Closure evidence actually inspected | Status |
| --- | --- | --- |
| D1 (invalid SPDX in `render_tokens.py`) | `engine/tokens/render_tokens.py:20-24` now wraps the generated-header string literals in `# REUSE-IgnoreStart` / `# REUSE-IgnoreEnd`; `reuse lint-file engine/tokens/render_tokens.py` → EXIT 0; two renders + `cmp` to committed `tokens.css` → both EXIT 0. **CLOSED** | CLOSED |
| D2 (7 files missing copyright) | Opened all seven: `engine/js/README.md:2` (`<!-- SPDX-FileCopyrightText ... -->`), `engine/js/index.js:2` and all five `engine/js/primitives/*.js:2` (`// SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors`). Whole-project `reuse lint`: copyright 309/309, license 309/309. **CLOSED** | CLOSED |
| D3 (JSON sidecars) | `engine/evidence-map.json.license` (CC0-1.0 data sidecar) and `engine/js/package.json.license` (Apache-2.0 OR MIT) both exist and `reuse lint-file` on both → EXIT 0. `.reuse/dep5` contains only a `*.pyc` annotation for generated bytecode — it does not mask any Engine source file. **CLOSED** | CLOSED |
| D4 (handoffs / decisions / two E-07 defects) | All eight `E-01…E-08-handoff.md` exist; `grep -RniE '\bPENDING\b'` over them → **no matches**; each has a dated, file-backed Supervisor / Reviewer / Architect verdict block. `ENGINE-DECISIONS.md` records **ED-01** (shell-quoted `*.test.mjs` glob), **ED-02** (isolated `negative/` → DP-NAG-001 flip), **ED-03** (invocable aliases, not aggregate deps) and **ED-04** (`engines.node: >=20` floor, 26.13.1 pinned target), all "Accepted 2026-11-29", with displaced options in §Alternatives. **CLOSED** | CLOSED |

## Final gate counts — all re-run this session

- `reuse lint` → **EXIT 0**; Invalid SPDX expressions **0**; copyright **309/309**; license **309/309**; compliant with REUSE 3.3. (REUSE 6.3.0 emits only a deprecation notice for `.reuse/dep5`; not a failure.)
- E-handoffs present: **8/8** (E-01…E-08); `PENDING` verdict tokens: **0**.
- Architect decisions: **ED-01…ED-04 = 4/4** accepted, single live default each.
- Evidence-map validator: **EXIT 0**; `rules.json` present; **66/66** finding references; **17** bindings; **12** rule-ID keys cross-checked; **39** §1.1 seeds; verbatim fields confidence/replication_status/audit_verdict/source_provenance.
- JS `node --test engine/tests/js/*.test.mjs`: **12/12 pass**, EXIT 0. Python `unittest discover`: **13/13 pass**, EXIT 0.
- `python3 scripts/hux.py verify`: **EXIT 0**; engine steps `just verify-engine`, `engine-js`, `engine-py` each `EXIT=0; NOT PROVEN (offline fixtures)`; failing-step negative control re-run earlier (`NODE=/nonexistent/node` → `FAILED steps = just verify-engine`, EXIT 1).
- Corpus manifest: **78/78** lines; provenance before/after 78/78, empty diff (`PROVEN`; zero corpus bytes rewritten).
- Token regeneration post-D1: two renders byte-identical and equal to committed `tokens.css` (both `cmp` EXIT 0).
- Claims scan: no positive `wow` / `validated` / `certified` / `accessible` / 100× claim in Engine code, docs, example or decisions; all occurrences are negations, deny-lists or test injections.
- Gates unchanged: `git diff` on `justfile` / `scripts/hux.py` is additive only; `verify:` aggregate at line 64 byte-for-byte unchanged; `verify*` recipe count **8/8**; `tests/verify_meta.bats` **17/17** ok; `GATE-STATUS.md` has no diff.

## Honest residual notes (non-blocking, superseded by this certification)

- `E-07-handoff.md` lines 148–168 and `E-08-handoff.md` lines 276–290 preserve **historical** verdict text written before the fixes ("NEEDS WORK — not CERTIFIED", "defects remain open"). Per build-plan §6, displaced text is retained as history, not as a live default; the live defaults are ED-01…ED-04 in `ENGINE-DECISIONS.md` and this final certification.
- `E-08-handoff.md:10` is a stale author status header ("NOT PROVEN until verdicts are file-backed here") although its own §Verdicts block at lines 273+ is file-backed and dated. Record hygiene only; no check depends on it.
- `evidence-map.json` keeps JSON-key SPDX text with holder `2026 Ned Aktov` while its REUSE sidecar uses `2026 HUMANUXUI Project Contributors`. REUSE resolves it via the sidecar (EXIT 0); no citation or licence claim is upgraded by this.
- Node **v24.22.3** is the observed binary; **26.13.1 LTS** remains the pinned target (ED-04). The glob test form is proven on the observed binary; a 26.x re-run is a bounded future verification, not a current defect.

**Certified by:** TestingRealityChecker (advisory AI reviewer; not a human sign-off, not a gate decision)
**Certification date:** 2026-11-29
**Explicit scope:** **implementation certified, not user validation; GATE-1/GATE-2 unchanged.**
