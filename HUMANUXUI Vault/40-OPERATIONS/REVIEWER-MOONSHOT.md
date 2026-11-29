<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER-MOONSHOT — independent reality check of the moonshot build (2026-11-29)

> **Reviewer:** REVIEW AGENT — advisory only. Ran no gate, greened no gate, made no git write, read/handled no credential, edited no corpus / bible / charter / role-card / supervisor / reviewer / handoff file, invented no person and supplied no sign-off. Every command below was executed read-only in `ROOT=/home/nedaktov/Desktop/HUMANUXUI`; the only file written by this review is this report.
> **Mandate under review:** `OWNER-MANDATE.md` §1–§5 (recorded 2026-11-29), PACE D-040/D-041, `CONSTRUCTION-EXCEPTION.md` §6 (O-06/O-19 lifted to **build** only).

## 1. Verdict

**IMPLEMENTATION: PASS (as scoped). PRODUCTION READINESS: NEEDS WORK.**

- All **12 mandated commands exited with their expected codes**; every positive lane exited 0 and every required refusal exited 2. No check was skipped, relaxed or replaced by assertion.
- Every item in the CHECK mandate is satisfied by observed output (§3). No positive "wow"/validated/accessible/100×/conformance/gate-green claim was found in any moonshot artefact; the forbidden words appear **only inside negations and mandated disclaimers**.
- The 78-file certified corpus is byte-identical to `evidence/baseline-current.sha256` before, during and after this review (`sha256sum -c`: 78 OK / 0 FAILED; two independent `provenance_check.py` runs: PROVEN, empty diff).
- **No blocking defect found.** Four non-blocking defects are recorded in §4 (one stale documentation claim, two acceptance-command/title typos whose underlying behaviour passes, one undisclosed hash normalisation).
- **Why not "READY":** this build deliberately claims implementation only. GATE-1 remains **NOT GREEN** (0/5 sessions `NOT RUN`, axe `NOT PROVEN (smoke only)`), GATE-2 remains **blocked (0/6)**, the preregistration fields are empty, `claim-gate` refuses everything, and no human outcome, measurement or non-author sign-off exists. This review does **not** change that. The build is honestly labelled `NOT PROVEN — advisory` / `UNVALIDATED PROTOTYPE — NOT A CLAIM`, and this reviewer keeps those labels.

**Gate truth after review (unchanged, quoted, not re-assessed):** GATE-0 **GREEN (caveated)** · GATE-1 **NOT GREEN** (0/5 sessions `NOT RUN`, axe `NOT PROVEN (smoke only)`) · GATE-2 **blocked (0/6)**. Wave 2 stays closed. This verdict is advisory and advances no gate.

## 2. Raw outputs (verbatim key lines, with EXIT)

### CMD 1 — `python3 scripts/hux.py verify` → EXIT=0
```
...
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=0
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=0
[hux] step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0
[hux] step validate_tokens.py [NOT PROVEN]: EXIT=0
[hux] step hux_engine.py stats [NOT PROVEN]: EXIT=0
[hux] step hux_sbom.py [NOT PROVEN]: EXIT=0
[hux] step hux_ledger.py --report [NOT PROVEN]: EXIT=0
[hux] step hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out [NOT PROVEN]: EXIT=0
[hux] step hux_energy.py --bytes 1024 [NOT PROVEN]: EXIT=0
[hux] step at_transcript.py (valid /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_variance.py variance --command python3 -c print(1) [NOT PROVEN]: EXIT=0
[hux] step hux_infer.py infer --check (refusal check) [NOT PROVEN]: EXIT=0
[hux] step hux_content_id.py content-id /tmp fixture [NOT PROVEN]: EXIT=0
[hux] step hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
```
Inner suites: `ℹ tests 114 / ℹ pass 114 / ℹ fail 0`; `Ran 157 tests ... OK`. The `hux_infer.py` raw `EXIT=1` is the **expected refusal** ("NOT READY — no local model/runtime; refuse, do not fall back"), reported by the aggregate as `refusal check PASS`; it is not a suppressed failure.

### CMD 2 — `hux foundry --root . --seed 20261129 --check-contracts --format json` → EXIT=0
```
"version": "0.1.0", "seed": 20261129, "mode": "generate",
"stamp": "NOT PROVEN — advisory, not a validated outcome",
"inputs": {"findings": "canon/data/findings.jsonl", "evidence_map": "engine/evidence-map.json", "read_only": true},
"domain_count": 25, "contract_count": 3,
"check": {"performed": true, "result": "constraints satisfied — advisory, not a validated outcome", "ids_re_resolved": 9},
...
"note": "Candidates are hypotheses to be measured later under a green GATE-1 and applicable GATE-2 check; no outcome is claimed here."
```
Three contracts (`FOUNDRY-20261129-01/02/03`) carry verbatim canon fields, falsifiable controls, unrun acceptance tests and the `NOT PROVEN` stamp.

### CMD 3 — `hux challenge --root . --claim '7±2' --format json` → EXIT=0
```
"popular_claim": "\"Interfaces must show no more than 7±2 items\"",
"finding_ids": ["P01-F01","P01-F02","P08-F29","P09-F04","P09-F05","P15-F14","P15-F15"],
"verified_correction": "Miller distinguished absolute judgement from memory span and called the conflation \"a fundamental mistake\"; ... focus of attention is closer to **~4 chunks** under blocking conditions. The menu rule is a misquote.",
"stamp": "NOT PROVEN — advisory evidence, not a gate", "upgrade_refused": false
```
`upgrade_refused: false` simply records that `--upgrade` was not requested; the flag itself was independently tested below (refuses, EXIT=2).

### CMD 4 — `hux prereg --pattern p1 --format json` → EXIT=0
`"status": "NOT PROVEN"`; all 12 measurement fields empty (`"named_metric": ""`, `"baseline": {"instrument": "", "n": "", ...}`, `"after": {"n": "", "value": ""}`, `"independent_re_audit": {"date": "", "verdict": ""}`); `"seats": {"S1".."S5": "NOT RUN"}`; `"note": "No seat is RUN. No number is filled. Measurement may not begin while GATE-1 is NOT GREEN."`

### CMD 5 — `hux claim-gate --claim evidence/claims/sample-incomplete.json` → EXIT=2 (required refusal)
```
REFUSED: claim not admitted; no numeric result, ratio, count or outcome emitted
reason 1: incomplete claim: mandatory field(s) absent or empty
reason 2: GATE-1 NOT GREEN (quoted from GATE-STATUS.md)
reason 3: no before/after comparison may be rendered while GATE-1 is NOT GREEN
missing required fields: named_metric, baseline.value, baseline.n, baseline.observation_window, baseline.instrument, after.value, after.n, formula_applied, ceiling, independent_re_audit.verdict, independent_re_audit.date, unsampled_unmeasured_components
seats: S1=NOT RUN, ... S5=NOT RUN
verdict: NOT PROVEN
```

### CMD 6 — `hux simulate --root . --fixtures tools/fixtures/synthetic --seed 20261129 --format json` → EXIT=0
```
"control_arms": ["optimistic-done","timer-driven","asymmetric-consent","person-blame","fixed-depth-no-fade"],
"detection": {"all_detected": true, "detected_count": 10, "undetected_count": 0},
"row_stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM",
"claim_gate_compatible": false,
"verdict": "PLUMBING EXERCISED — NOT PROVEN for any human outcome"
```
All 10 rows carry `"label": "SYNTHETIC"` and the row stamp; dispersion is explicitly "fixture arm indices only; never a human measurement".

### CMD 7 — `node --test engine/tests/js/*.test.mjs labs/interaction-lab/tests/*.test.mjs` → EXIT=0
```
ℹ tests 133
ℹ suites 0
ℹ pass 133
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
```
Includes lab tests for all five patterns and their negative arms (e.g. `P4 real arm preserves input and offers undo/sandbox before blocking`, `P5 control arm fixed-depth-no-fade is detected as bad`).

### CMD 8 — `python3 -m unittest discover -s engine/tests/python` → EXIT=0
```
.............................................................................................................................................................
----------------------------------------------------------------------
Ran 157 tests in 22.509s

OK
```

### CMD 9 — `bats tests/verify_meta.bats` → EXIT=0
```
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): thirty invocable verify targets; aggregate stays offline
...
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
...
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
```

### CMD 10 — `reuse lint` → EXIT=0
```
# SUMMARY
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 538 / 538
* Files with license information: 538 / 538
Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
```
(One `PendingDeprecationWarning` about `.reuse/dep5`; not a licensing defect.)

### CMD 11 — `python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json` → EXIT=0
```
NOTE: binding-file drift cross-check: ENFORCED against 7 files (95 source entries, 0 drift finding(s))
NOTE: moonshot binding cross-check: ENFORCED against moonshot-patterns.json (23 entries, 0 drift finding(s)); merged section field-for-field, no pattern-role leak into the 29-key core
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
bindings: 29
finding references checked: 279
rule-ID keys checked: 12
moonshot entries cross-checked: 23
section 1.1 seeds resolved: 39
verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance
```
Drift fixture re-checked in the handoff record: corrupted fixture → EXIT=1 with `ERROR: binding['verifiedCompletion'][0]: confidence not verbatim from canon (entry='LOW', canon='HIGH')`.

### CMD 12 — manifest + provenance → EXIT=0 / EXIT=0
```
$ python3 scripts/manifest.py --root . --out /tmp/opencode/rev-corpus-after.sha256
manifest: lines=78 expect=78
$ python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/opencode/rev-corpus-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
$ python3 scripts/provenance_check.py     # default /tmp before vs after
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
$ sha256sum -c evidence/baseline-current.sha256
OK=78 FAILED=0
```
Repeated after all other commands (`.../rev-corpus-final.sha256`): still `manifest: lines=78 expect=78` and `PROVENANCE: PROVEN`. Read-only strict build also passes: `python3 -m mkdocs build --strict --site-dir /tmp/opencode/rev-mkdocs-site` → EXIT=0 (one INFO about a link to an excluded `engine/js/README.md`; no error).

### Independently re-run negative controls (all required refusals)
```
challenge --upgrade                 -> REFUSED: --upgrade is not available; no agent may promote a finding's status. EXIT=2
challenge --id P99-F99              -> FAIL-INPUT: finding id is not in the §7 register: P99-F99. EXIT=2
foundry --fixture negative-verbatim -> REFUSED: contract[0].name reuses verbatim banned primitive name 'verifiedCompletion'. EXIT=2
simulate --as-human                 -> REFUSED: --as-human is a negative-control flag; synthetic fixtures can never be presented as human data. EXIT=2
capture --row optimistic-done.json  -> REFUSED: no session captured; no seat marked RUN; no row fabricated. EXIT=2
prereg --pattern p99                -> FAIL-INPUT: unknown pattern 'p99'; choose one of p1..p5. EXIT=2
hux verify-moonshot --root .        -> VERDICT: 6 moonshot lanes exercised (4 exit 0, 2 refusals exit 2); NOT PROVEN. EXIT=0
```

## 3. CHECK matrix

| Mandated check | Observed evidence | Result |
| --- | --- | --- |
| 10 M-handoffs exist | `find .../handoffs -name 'M-*-handoff.md'` = **10** (M-01…M-10); `M-FLEET-build-synthesis.md` also present | PASS |
| `MOONSHOT-STATUS.md` exists; no wow/validated/accessible claim | File present; token sweep hits lines 35–37/49–50/55/59 only inside negations ("No novelty/impressiveness finding", "No accessibility or conformance claim", "No human sign-off", "**No wow/validated/accessible claim is made**"). No positive claim token. | PASS |
| Owner mandate recorded; gates quoted unchanged | `OWNER-MANDATE.md` §1 verbatim owner text, §2–§5 grants/limits, §6 gate truth. `MOONSHOT-STATUS.md:10` gate line matches `CONSTRUCTION-EXCEPTION.md:58` and `GATE-STATUS.md:10/§12` word-for-word: GATE-0 GREEN (caveated) · GATE-1 NOT GREEN (0/5, axe `NOT PROVEN (smoke only)`) · GATE-2 blocked (0/6). No gate recoloured. | PASS |
| Lab imports runtime, mounts 17 primitives + 5 patterns, no network | `labs/interaction-lab/lab.js:13` imports only `bootHux, STAMP` from `../../engine/js/runtime.js`; `bootHux(labRoot)` at line 26, controls mounted only on explicit click (line 36). `index.html` has **17 distinct** `data-hux="..."` arms (two hosts each: default + inert control). **5** pattern modules in `labs/interaction-lab/patterns/`. Grep for `fetch(|XMLHttpRequest|WebSocket|https?://|sendBeacon|EventSource` across lab JS/HTML/CSS/JSON: **no hits**. Lab JS tests pass in CMD 7. | PASS |
| Synthetic rows labelled | 10/10 fixture rows `label: SYNTHETIC`, `stamp: SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM`; `.license` sidecars for all 5 fixture files + README. `simulate` stamp `NOT PROVEN — synthetic fixture, not human data`. | PASS |
| claim-gate refuses | Incomplete claim → EXIT=2 (CMD 5); complete synthetic claim, fabricated-claim-under-fabricated-GREEN and unknown pattern refusals covered by passing Python suite; `--as-human` and `capture` refusals re-run above. | PASS |
| No paid tool, no fabricated human, no invented sign-off | Stdlib-only scan of all six new scripts: no `fetch/requests/urllib/socket/http/subprocess/curl/pip/npm/payment/stripe` tokens. Seat rows S1–S5 are `NOT RUN` placeholders, not people. Every handoff says AS-1/AS-2/AS-3 advisory and "a named non-author human sign-off … was not supplied". No positive sign-off/payment assertion found. Cost 0 recorded. | PASS |
| No corpus edit (78 manifest proven) | 78/78 lines, byte-identical to baseline in two independent provenance runs and after all commands; `sha256sum -c` 78 OK / 0 FAILED. | PASS |
| Acceptance-command typos noted as non-blocking | See D-2, D-3, D-4 in §4 — underlying behaviour re-run and passes in each case. | PASS (with notes) |

**Cross-validation:** the 19-line aggregate step/verdict trace pasted in `M-10-handoff.md:79–97` is **byte-identical** to the fresh trace from CMD 1 (`diff` exit 0; both sha256 `47d9c00018d89de1129cdc078c8f6cb390235eb82fddda23e49d9c4917374a76`). No new step entered `verify`; the lab evidence is from automated, re-runnable commands rather than screenshots, and no visual/outcome claim rests on it.

## 4. Defects

**D-1 — Stale documentation claim about `reuse lint` (non-blocking, accuracy).**
`MOONSHOT-STATUS.md:38` and `M-10-handoff.md:172,227` state whole-tree `reuse lint` "exits 1 on 13 pre-existing, unlicensed JSON fixture/output files". Re-run shows the opposite: `reuse lint` EXIT=0, `538 / 538` files with license information, `Missing licenses: 0`. The previously unlicensed JSON files now carry `.license` sidecars (verified present for `evidence/foundry-run.json`, `evidence/simulate-run.json`, `HUMANUXUI Vault/.obsidian/graph.json`, all foundry/challenge/synthetic fixtures). The record understates compliance; it is **not** a false green claim and advances no gate. Fix: date an amendment that the sidecars landed and whole-tree lint is now clean, while keeping the GATE-1 #9 caveat intact.

**D-2 — Acceptance-command typo in `M-05-handoff.md:164` (non-blocking, behaviour passes).**
The recorded acceptance line uses `capture --row "$ROOT/tools/fixtures/synthetic/seat-row.json"`, a file that does not exist in the fixture set (only the five labelled control rows + README + `.license` sidecars). Re-running the exact line still produces the documented refusal — `REFUSED: no session captured; no seat marked RUN; no row fabricated`, reason 1 "row is absent or unreadable", EXIT=2 — so the intended fail-closed behaviour is proven; only the fixture name is a placeholder/typo. Fix: record the command against an actually absent path explicitly labelled as a missing-input negative control.

**D-3 — Test-title imprecision in `tests/verify_meta.bats:470` (non-blocking).**
Title says `hux.py ... exposes exactly four subcommands`, but the test body (lines 483–487) only asserts that the four **core** subcommands (`doctor verify build status`) are present; `hux.py` also exposes `challenge`, `verify-engine`, `verify-moonshot` and the additive shims (`foundry/prereg/capture/claim-gate/simulate`), all documented as opt-in and never joined to `verify`. The behaviour is correct and the additive lanes were re-run successfully; only the title overstates the assertion. Renaming the test would change a tracked test file and was out of this reviewer's write scope.

**D-4 — Quoted aggregate hash not independently reproducible as quoted (non-blocking).**
`M-10-handoff.md:101` and `MOONSHOT-STATUS.md:28` quote SHA-256 `3912018e…490f5b` for the "step-and-verdict trace". The pasted trace itself reproduces byte-for-byte (sha256 `47d9c0…a76`), and the 18 step lines + verdict are identical; the quoted digest did not match the obvious normalisations tried (raw `step|VERDICT` lines, with label suffix stripped, steps only). The normalisation used is not disclosed, so the digest value is **unverified**, not shown to be false. Underlying claim (aggregate unchanged) is supported by the byte-identical trace. Fix: publish the exact byte stream/hash command alongside the digest.

**No blocking defect found.** No fabricated human, paid tool, invented sign-off, positive outcome claim, gate recolouring or corpus rewrite was observed.

## 5. Scope note

This review certifies **implementation scope only**. It did not run a gate, did not mark a seat RUN, did not capture a measurement, did not accept a finding's promoted status and did not sign anything. S1–S5 remain `NOT RUN`; the O-01…O-06 owner decisions remain open; the foundry emits hypotheses, not results; `hux challenge` is source-bound advisory text, not a founding-premise acceptance; the lab is a static, network-free inspection surface, not a validated or accessible interface; `simulate` is synthetic fixture plumbing, not human data. The construction permission lapses **2026-12-13** unless renewed by a dated owner record (`MOONSHOT-STATUS.md:39`). Per `OWNER-MANDATE.md` §4(a)–(g) and `CONSTRUCTION-EXCEPTION.md` §3, no artefact here may be presented as an outcome, a measurement, a conformance result or Wave 2 progress. Re-assessment is required only if a dated owner record changes the permission scope — and any production-readiness claim still requires green GATE-1, the applicable GATE-2 check and a named non-author human sign-off, none of which this review supplies.

*End of REVIEWER-MOONSHOT.md. Verdict: implementation PASS / production readiness NEEDS WORK. Advisory only; no gate advanced.*
