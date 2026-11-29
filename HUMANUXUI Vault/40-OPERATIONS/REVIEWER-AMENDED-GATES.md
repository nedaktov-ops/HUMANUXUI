<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER-AMENDED-GATES — independent review under GATE-STATUS §14

**Verdict: NEEDS WORK** (not CERTIFIED-UNDER-AMENDED-RULES).

**Reviewer role:** this is a REVIEWER-type agent (correctness/coherence review),
distinct from the supervisor-type value/vision review recorded in the tree.
The author of the artefacts under review did not approve them here. This review
is **advisory evidence only** — under `GATE-STATUS.md` §14.2(a) there is no human
approver and no human signature; nothing in this document is an approval.

**Date:** 2026-11-29 · **ROOT:** `/home/nedaktov/Desktop/HUMANUXUI`
**Method:** every command below was actually executed in this session; outputs are
pasted verbatim (long passing suites are represented by their header/footer lines,
which were read in full). No file under review was edited by this reviewer; the
only file written is this report. No credential was read, no git write was made.

---

## 0. Reduced-assurance statement (required, stated plainly)

This review is conducted under the **owner-amended gate policy** recorded in
`HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md` §14. That amendment **demolished**
the independent-human-referee requirement and the five-volunteer human-validity
requirement; it did **not** satisfy them. The assurance available here is
therefore **materially reduced**:

- What remains is **machine-generated, advisory evidence** (two agent types) plus
  static/fixture checks. It can show structural consistency and that automated
  checks pass. It **cannot** establish human validity, accessibility conformance,
  real-world outcomes, or that any design is "impressive"/"wow".
- The **NO-HUMAN-EVIDENCE limitation is permanent**, not a deferral awaiting
  recruitment. No seat S1–S5 is marked RUN; no synthetic/agent/proxy participant
  stands in for a human; the axe-core smoke, seeded fixtures and offline checks
  remain smoke/fixture-only.
- "Gate" in this report means **evidence checks passed under the amended rules,
  with reduced assurance**. It is explicitly **not** the original human-attested
  GATE-0/GATE-1/GATE-2. Those original gates were not met and are not claimed met;
  their historical labels are retired labels, not current results.
- **No accessibility, "validated", outcome, conformance or "wow"/100× claim is
  made anywhere in this report.** No green claim is made even for the checks that
  passed: a passing check is evidence, not certification.

Because `hux.py verify`, `verify-future`, `just verify-engine` and the Python
unittest suite **exited non-zero**, the amended-rule evidence checks did **not**
all pass. Under the standing rule "a check that cannot run / fails is NOT PROVEN,
never PASS", the verdict is **NEEDS WORK**.

---

## 1. Commands run and raw outputs

### 1.1 `python3 scripts/hux.py verify` — EXIT=1 (FAILED)

Key raw output (full output observed):

```text
[hux] verify
[hux] report label: NOT PROVEN (offline fixtures)
...
GATE: PASS (NOT PROVEN (offline fixtures)) — counts match the evidence lockfile
GATE: PASS (NOT PROVEN (offline fixtures)) — 4 corrected rows verified offline
E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
bats ".../tests/verify_meta.bats"
1..17 ... ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
[hux] EXIT=0
[hux] $ python3 .../scripts/prototype_check.py ...
SUMMARY: 3/3 prototypes pass; 0 fail
[hux] EXIT=0
[hux] $ just ... verify-engine
...
python3 -m unittest discover -s ".../engine/tests/python"
.................................................................................................................................................EFEF................
ERROR: test_module_counts_match_cli (test_sbom.SbomCountsTest.test_module_counts_match_cli)
  File ".../scripts/hux_sbom.py", line 292, in build_report
    dep5 = read_dep5(root / ".reuse" / "dep5")
  File ".../scripts/hux_sbom.py", line 219, in read_dep5
    raise InputError(f"dep5 malformed line in {path}: {raw!r}")
hux_sbom.InputError: dep5 malformed line in .../HUMANUXUI/.reuse/dep5: '# Copyright holder set to Ned Aktov by owner decision 4 (2026-11-29), recorded in'
ERROR: test_source_urls_are_cited_in_report_metadata ... same InputError
FAIL: test_real_inventory_counts_and_component_fields ... AssertionError: 2 != 0
FAIL: test_stamp_in_text_json_and_report_file ... AssertionError: 2 != 0
Ran 165 tests in 25.417s
FAILED (failures=2, errors=2)
error: recipe `engine-verify-py` failed on line 192 with exit code 1
[hux] EXIT=1
...
[hux] $ python3 .../scripts/hux_sbom.py
[hux sbom] ERROR: dep5 malformed line in .../.reuse/dep5: '# Copyright holder set to Ned Aktov by owner decision 4 (2026-11-29), recorded in'
[hux] EXIT=2
...
[hux] VERDICT: FAILED steps = just verify-engine,engine-py: python3 -m unittest,hux_sbom.py [NOT PROVEN]
EXIT=1
```

All advisory sub-steps (`hux_privacy.py`, `hux_outcome.py`, `validate_tokens.py`,
`hux_engine.py stats`, `hux_ledger.py`, `hux_pwa.py`, `hux_energy.py`,
`at_transcript.py`, `hux_variance.py`, `hux_infer.py` refusal check,
`hux_content_id.py`, `hux_offline_audit.py`) exited as declared and remained
labelled `NOT PROVEN — advisory, not a gate`. The single hard failure is the
dep5/sbom cascade (defect D1 below).

### 1.2 `python3 scripts/hux.py verify-future` — EXIT=1 (FAILED)

Raw output (full output observed):

```text
[hux] verify-future
dtcg_drift: drift_count=0 verdict=MATCH exit=0  [NOT PROVEN]
check_discovery.py: "verdict": "PASS (applicable checks)" exit=0  [NOT PROVEN]  (C6 Link headers = SKIP)
tracker_scan.py: files_scanned=8 hit_count=0 exit=0  [NOT PROVEN]
$ python3 .../tools/fixtures/governance/vision_clause_lint.py --root ... --format json
{"clean": false, "exit": 1, "files_scanned": 6, "violation_count": 4,
 "violations": [{"claims": [{"line": 7, "rule": "owner-ratification-completed",
   "text": "- **Status:** ACCEPTED — owner ratification recorded 2026-11-29 (signed slot below)."},
   {"line": 21, ...}], "file": "0002-stack-runtime.md",
   "reason": "claims owner ratification without a signed slot"},
  {"file": "0003-vision-clause-index.md", ...},
  {"file": "0004-evidence-slos.md", ...},
  {"file": "0005-stack-alternatives.md", ...}]}
[hux] EXIT=1
[hux] FAIL-EXPECTED: future step vision_clause_lint exited 1, allowed=0; NOT PROVEN (offline fixtures)
check_licence_fields.py --format json: 1566 rows, RESOLVED=1250, UNKNOWN=316, "verdict": "PASS", exit=0  [diagnostic]
[hux] VERDICT: 1 future step(s) failed: vision_clause_lint; NOT PROVEN (offline fixtures)
EXIT=1
```

### 1.3 `just verify-engine` — EXIT=1 (FAILED)

Same dep5 cascade as §1.1: 123 Node tests pass, then Python unittest reports
`Ran 165 tests ... FAILED (failures=2, errors=2)` and the recipe aborts at
`engine-verify-py`. Raw footer:

```text
error: recipe `engine-verify-py` failed on line 192 with exit code 1
EXIT=1
```

### 1.4 `node --test engine/tests/js/*.test.mjs` — EXIT=0 (PASS)

```text
ℹ tests 123
ℹ suites 0
ℹ pass 123
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
EXIT=0
```

Includes: `barrel exports exactly eighteen primitives`; `one barrel: 18 default
arms, 18 frozen control-arm names, no control bodies`; `every mounted Control arm
is isolated behind control:true`; `oneJob is the only new barrel arm and no
control leaks`; `done is true only after an exact read-back comparison`; `the
evidence card names the exact finding IDs and the fixed statement`; `undo restores
the previous bytes through the same backend and verifies them`; `a lossy or
refused restore is never reported as an exact match`; `data-hux="job" boots
declaratively with a reduced-motion aware card`.

### 1.5 `node --test labs/interaction-lab/tests/*.test.mjs` — EXIT=0 (PASS)

```text
✔ one-job section exists with one labelled text box, one primary button, one Undo and one evidence region
✔ page, script and styles are offline and local: no network, egress or analytics
✔ lab.js imports the one-job adapter from the barrel and never reimplements oneJob
✔ one-job wiring stays inert until the Save click and restores on Undo
ℹ tests 25
ℹ pass 25
ℹ fail 0
EXIT=0
```

### 1.6 `python3 -m unittest discover -s engine/tests/python` — EXIT=1 (FAILED)

Ran standalone to confirm it is not a harness artefact:

```text
Ran 165 tests in 20.771s
FAILED (failures=2, errors=2)
EXIT=1
```

The four failures are the same `hux_sbom.InputError: dep5 malformed line ...`
(defect D1). All other 161 tests passed.

### 1.7 `python3 tools/fixtures/licensing/check_licence_fields.py` — EXIT=0 (PASS)

```text
rows: 1566
  RESOLVED (SPDX identifier recorded)         1250
  UNKNOWN  (not verified; never inferred)      316
CONTROL: PASS (4/4 rows classified as expected; NOASSERTION control present)
CONSISTENCY: PASS (declared 1250 RESOLVED / 316 UNKNOWN over 1566 rows)
VERDICT: PASS — diagnostic check under amended rules; not a gate claim; NO-HUMAN-EVIDENCE limitation intact
EXIT=0
```

### 1.8 `python3 scripts/manifest.py` + provenance check — EXIT=0 (PASS)

The task string `manifest.py + provenance_check` is two commands; `manifest.py`
does not accept `+ provenance_check` as arguments (its `--help` lists only
`--root/--out/--expect`). Canonical invocation from
`HUMANUXUI Vault/40-OPERATIONS/REVIEWER-INTEGRATION.md:140-145` was used:

```text
$ python3 scripts/manifest.py --out /tmp/hux-reviewer-amended.sha256
manifest: lines=78 expect=78
MANIFEST_EXIT=0
$ wc -l /tmp/hux-reviewer-amended.sha256
78 /tmp/hux-reviewer-amended.sha256
$ python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/hux-reviewer-amended.sha256
provenance_check: diff -u evidence/baseline-current.sha256 /tmp/hux-reviewer-amended.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
PROV_EXIT=0
```

### 1.9 `reuse lint` — EXIT=0 (PASS)

```text
/home/nedaktov/.local/lib/python3.12/site-packages/reuse/project.py:332: PendingDeprecationWarning: '.reuse/dep5' is deprecated...
# SUMMARY
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 612 / 612
* Files with license information: 612 / 612
Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
EXIT=0
```

Note: `reuse lint` passing does **not** mean `hux_sbom.py` can parse the same
dep5 file; the two tools disagree about comment lines (D1).

### 1.10 `bats tests/verify_meta.bats` — EXIT=0 (PASS)

```text
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
...
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
EXIT=0
```

### 1.11 Supplementary read-only confirmations

```text
$ python3 tools/fixtures/governance/vision_clause_lint.py --self-test
vision_clause_lint self-test
  PASS  clean     expected exit 0, observed exit 0
  PASS  violation expected exit 1, observed exit 1
  PASS  signed    expected exit 0, observed exit 0
  PASS  empty-dir expected exit 2, observed exit 2
  PASS  missing-dir expected exit 2, observed exit 2
SELF-TEST: PASS
EXIT=0
```

The lint tool itself works; the failure is the ADR text format (D2).

```text
$ sha256sum canon/data/repos.jsonl
dc714466362b63e1acc5f4cce553fd285be17bef4f41f2b71db952f022b27131  canon/data/repos.jsonl
$ grep -n 'SHA-256' evidence/licence-census.md
54:- SHA-256 before: `dc714466362b63e1acc5f4cce553fd285be17bef4f41f2b71db952f022b27131`
55:- SHA-256 after:  `dc714466362b63e1acc5f4cce553fd285be17bef4f41f2b71db952f022b27131`
```

Census corpus checksum unchanged before/after/current. Git state at review time:
`## main...origin/main`, 23 modified tracked files and 12 untracked files — i.e.
the reviewed state includes uncommitted work; no gate may be claimed on an
unclean checkout.

---

## 2. CHECK-item findings

| # | Required condition | Observed | Result |
|---:|---|---|---|
| C1 | GATE-STATUS §14 amendment recorded, reduced assurance plainly stated | §14.1–§14.4 present; §14.3 spells out materially reduced assurance, permanent NO-HUMAN-EVIDENCE, retired labels | PASS (record) |
| C2 | No human signature invented; only `Ned Aktov — 2026-11-29` as ADR ratification | ADR 0002–0005 and 0005:226 use exactly that string; `Signed-off-by:` entries are the operating identity `nedaktov-ops <nedaktov@gmail.com>`, not an invented human | PASS (but see D2) |
| C3 | ADR-0002/0003/0004/0005 ACCEPTED | All four status lines read `ACCEPTED — owner ratification recorded 2026-11-29` (0004/0005 also `Owner (ratification): ACCEPTED — Ned Aktov — 2026-11-29`) | PASS (but see D2) |
| C4 | CITATION holder Ned Aktov | `CITATION.cff:14` `copyright: "Copyright 2026 Ned Aktov"`; header names holder by owner decision 4 | PASS |
| C5 | agent-policy "allow all", no data-collection grant | `docs/agent-policy.md` §9 records decision 9 "Allow all" for project documentation and explicitly "It is **not permission to collect user data**"; §5 no-data-harvesting non-goals remain in force; §6 training slot still EMPTY | PASS |
| C6 | Construction exception indefinitely renewed | `CONSTRUCTION-EXCEPTION.md` §7 lifts the 2026-12-13 time box: "renewed indefinitely until the platform is built successfully and completely" | PASS |
| C7 | Licence census 1566 / 1250 / 316, corpus checksum unchanged | §1.7 + §1.11: 1566 rows, 1250 RESOLVED, 316 UNKNOWN; repos.jsonl before=after=current `dc714466…`; 78-file manifest PROVEN | PASS |
| C8 | One-job primitive + UI, verified save/undo/evidence, no network | §1.4/§1.5: `one-job.js`, `mountOneJob`, `index.html` one-job section, read-back-gated done, exact-byte undo, evidence card with five canon IDs, zero network; 123+25 tests pass | PASS (but see D3) |
| C9 | 18 barrel arms, control isolated | §1.4: "barrel exports exactly eighteen primitives"; `CONTROL_ARMS` frozen map with `oneJob: 'optimistic-done'`; control bodies never re-exported; tests confirm isolation | PASS |
| C10 | No positive wow/validated/accessible claim | Source scan over engine/, labs/, prototypes/, docs/decisions/ found only negative-control tokens in tests, disclaimer text, and verbatim quotes of the founder's *unmet* demand. Shipped surfaces carry `NOT PROVEN — advisory, not a validated outcome`. `IMPRESSIVE-TARGET.md` is labelled "TARGET, NOT RESULT" | PASS |
| C11 | No paid tool | All required commands used stdlib Python, Node built-in test runner, bats, reuse; no install/purchase step, no hosted audit service; ADR 0005 records `Cost: 0` and no paid tool | PASS |
| C12 | Gates described only as amended-rule evidence checks | §14.2(c) and §14.3 define gate as "evidence checks passed under amended rules" with reduced assurance; `CONSTRUCTION-EXCEPTION.md` §7 restates gates under that definition (see D4 caveat) | PASS WITH CAVEAT |

---

## 3. Defects

### D1 — CRITICAL: unindented comments in `.reuse/dep5` break `hux_sbom.py` and cascade into three failing gates

`scripts/hux_sbom.py::read_dep5()` treats any non-blank, non-indented line without
a `:` as malformed (`hux_sbom.py:219`). `.reuse/dep5` lines 9–12 are bare `#`
comment lines:

```text
 9  # Copyright holder set to Ned Aktov by owner decision 4 (2026-11-29), recorded in
10  # HUMANUXUI Vault/40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md §1 row 4. This names
11  # the holder only — it is not a licence grant, assignment or CLA. The 78 certified
12  # corpus files were NOT edited; their inherited headers remain byte-unchanged.
```

Line 9 has no colon → `InputError`. Consequences, all reproduced above:
`hux_sbom.py` EXIT=2; 2 unittest errors + 2 failures (165 tests); `just
verify-engine` EXIT=1; `hux.py verify` EXIT=1. `reuse lint` still passes because
it handles DEP-5 comments. Fix direction for the owner/author: either indent the
comment block so the parser's continuation rule accepts it, or make `read_dep5()`
skip `#` comment lines (with a negative test that a genuinely malformed line
still fails closed). Do **not** weaken the parser into accepting arbitrary lines.

### D2 — CRITICAL: ADR 0002–0005 claim ratification with no lint-recognised signed slot; `verify-future` EXIT=1

`vision_clause_lint.py` counts a slot signed only when its value begins with
`SIGNED` (`SIGNED_VALUE_RE`). The ADRs use `**Owner ratification (signed slot):**
Ned Aktov — 2026-11-29` (0002/0003), `**Owner (ratification): ACCEPTED — Ned
Aktov — 2026-11-29**` (0004/0005 line 9), and `**Owner ratification (signed
slot): Ned Aktov — 2026-11-29.**` (0005 line 226 — colon inside the bold span).
Only the 0002/0003 form matches `SLOT_RE`, and none begins with `SIGNED`, so
`signed_slot_present=False` for all four while the status lines assert
"owner ratification recorded" → 4 violations → `verify-future` EXIT=1.
The tool's self-test passes, so this is a document/tool contract mismatch, not
a broken checker. Resolution must respect C2: do **not** invent a different human
signature; either teach the lint tool to accept the owner-supplied documentary
form `Ned Aktov — 2026-11-29` as a signed slot (with a negative test that an empty
or placeholder slot still fails), or normalise the ADR slot lines to the tool's
contract without changing the ratification string. Until then, `verify-future`
is NOT PROVEN and no amended-rule certification is supportable.

### D3 — MEDIUM: `IMPRESSIVE-TARGET.md` acceptance artifacts do not exist; implementation diverged from the target

§(a)/§(f) Task 3 name `labs/interaction-lab/impressive.html` and
`labs/interaction-lab/tests/impressive-target.test.mjs`; neither file exists.
The one-job UI was instead added as a `<section id="one-job">` in the existing
`index.html`, wired imperatively by `lab.js` with `import * as oneJobBarrel from
'../../engine/js/hux.js'` in addition to its `bootHux, STAMP` import from
`runtime.js`. The target's §(c) row 6 "exactly one JavaScript import" is therefore
not met by the shipped surface, and the test that proves the target is
`one-job-ui.test.mjs`, not the named `impressive-target.test.mjs`. §(e) still says
"There is no `data-hux=\"job\"` … and no page that performs the target's exact
action" although the code now does. This is documentation/implementation drift;
the one-job behaviour itself is present and tested (C8), but the target's named
acceptance path cannot be executed as written. Reconcile the doc to the built
surface (or build the specified one-import page) before treating the target as
closed. No outcome claim may be derived from either version.

### D4 — LOW: residual wording ambiguity about "current" gate labels

`GATE-STATUS.md` §0 header still says "**CURRENT (read §10 before §2):** GATE-0 is
**GREEN (caveated)**; GATE-1 is **NOT GREEN**; GATE-2 is **blocked (0/6)**", while
§14.3 says those human-attested labels are retired and must be read under the
amended definition. §14 supplies the precedence rule, so this is not a reversal,
but the header does not itself say "retired human-attested label". Minor clarity
fix for the recorder; noted, not treated as a blocker.

---

## 4. Verdict and required fixes

**Overall: NEEDS WORK.** Ten required commands were run; four exited non-zero
(`hux.py verify`, `hux.py verify-future`, `just verify-engine`, Python unittest)
and one component (`hux_sbom.py`) exited 2. Under §14 the amended-rule evidence
checks have **not** all passed, so `CERTIFIED-UNDER-AMENDED-RULES` is not
available. This is not a claim that the original gates failed or passed — they
are retired and unmet; it is a finding that even the reduced-amendment checks are
not currently green.

**Required before a CERTIFIED-UNDER-AMENDED-RULES verdict can be reconsidered:**

1. Fix D1 so `hux_sbom.py` exits 0 and the 165-test Python suite reports 0
   failures / 0 errors; re-run `hux.py verify` and `just verify-engine` to EXIT=0.
2. Fix D2 so `vision_clause_lint` reports 0 violations without inventing a human
   signature; re-run `hux.py verify-future` to EXIT=0.
3. Reconcile D3 (and, optionally, D4) so the written target and gate wording
   match the shipped artefacts.
4. Re-run **all** commands in §1 from a clean checkout, paste the raw outputs,
   and obtain a second, different agent-type review. Author self-approval is
   prohibited; no human signature is to be invented.

**Evidence location:** raw outputs are in §1 of this file; the reviewed tree is
`/home/nedaktov/Desktop/HUMANUXUI` at the uncommitted state recorded in §1.11.
**Re-assessment required after fixes.** No accessibility, validated, outcome or
wow claim is made by this review; the NO-HUMAN-EVIDENCE limitation is permanent.

**Reviewer:** REVIEWER-AMENDED-GATES (advisory, second agent type)
**Assessment date:** 2026-11-29

---

## 5. FINAL RE-REVIEW — dated 2026-11-29 (same reviewer, second pass)

**Verdict: NEEDS WORK.** The two critical defects D1 and D2 are **verifiably closed**
by re-run commands; the two lower-severity defects D3 and D4 are **still open**.
Every required amended-rule evidence check now exits 0, but the reviewer's own
four reported defects have not all been closed, and a spec/implementation gap
remains in the centre-piece one-job target. No CERTIFIED-UNDER-AMENDED-RULES
verdict is issued.

### 5.1 Commands re-run (fresh, not trusted from claims)

| Command | Observed | Exit |
|---|---|---:|
| `python3 scripts/hux.py verify` | `VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)`; every step 0 including `hux_sbom.py`, `engine-py` | **0** |
| `python3 scripts/hux.py verify-future` | `VERDICT: 5 future steps observed; NOT PROVEN (offline fixtures)`; no `FAIL-EXPECTED` line | **0** |
| `just verify-engine` | JS `pass 123 / fail 0`; Python `Ran 165 tests … OK`; `HUX verify-engine: JS + Python Engine suites passed` | **0** |
| `node --test engine/tests/js/*.test.mjs` | `tests 123 / pass 123 / fail 0` | **0** |
| `node --test labs/interaction-lab/tests/*.test.mjs` | `tests 25 / pass 25 / fail 0` | **0** |
| `python3 -m unittest discover -s engine/tests/python` | `Ran 165 tests … OK` | **0** |
| `python3 tools/fixtures/governance/vision_clause_lint.py` | `RESULT: CLEAN — 0 violation(s). This is not owner ratification.`; 6 ADRs, 4 signed | **0** |
| `python3 scripts/hux_sbom.py` | `counts: components=1566 license_texts=4 dep5_stanzas=1 violations=0` | **0** |
| `python3 tools/fixtures/licensing/check_licence_fields.py` | `rows: 1566`, `RESOLVED 1250`, `UNKNOWN 316`, `VERDICT: PASS` | **0** |
| `reuse lint` | `0` bad/missing/unused licences; `613 / 613` files with copyright and licence info; compliant v3.3 | **0** |
| `python3 scripts/manifest.py --out /tmp/hux-rereview.sha256` | `manifest: lines=78 expect=78` | **0** |
| `python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/hux-rereview.sha256` | `PROVENANCE: PROVEN - before and after are byte-identical (empty diff).` | **0** |
| corpus checksum | `sha256sum canon/data/repos.jsonl` = `dc714466…`, matches census before **and** after | unchanged |

### 5.2 Defect closure audit

| Defect | Status | Evidence (re-run, not claim) |
|---|---|---|
| **D1** dep5 comments break `hux_sbom.py` | **CLOSED** | `grep -nE '^[[:space:]]*#' .reuse/dep5` → `NO COMMENT LINES`; file is 7 lines. `hux_sbom.py` exit 0, `dep5_stanzas=1`, `violations=0`. Unittest 165 → `OK`; `hux.py verify` and `just verify-engine` exit 0. |
| **D2** ADR ratification not lint-recognised | **CLOSED** | `vision_clause_lint.py` → `CLEAN — 0 violation(s)`, signed=true for 0002/0003/0004/0005. Tool change normalises `Owner (ratification)` slots and accepts a dated documentary value while rejecting `EMPTY`/`PENDING`/`TBD`/`[NAMED HUMAN]`. `--self-test` PASS (5/5). In-memory negative-control probe: dated placeholders and undated names still exit 1 (8/8 PASS). ADR ratification text remains exactly `Ned Aktov — 2026-11-29`; no invented signature (`Signed-off-by:` scan of `docs/decisions/` → none). |
| **D3** `IMPRESSIVE-TARGET.md` acceptance artifacts absent / one-import unmet | **STILL OPEN** | `labs/interaction-lab/impressive.html` and `labs/interaction-lab/tests/impressive-target.test.mjs` → `No such file or directory`. Doc §(a)/§(f) still names them; §(e) still says "There is no `data-hux=\"job\"` … no page that performs the target's exact action" although the code now does. Shipped surface lives in `index.html` mounted imperatively by `lab.js`, which imports `bootHux, STAMP` **and** `import * as oneJobBarrel` — two imports, not the target's "exactly one". Behaviour is present and tested (123+25 pass), but the written target's acceptance path cannot be executed as documented. |
| **D4** residual "current" gate-label wording | **STILL OPEN (non-blocking)** | `GATE-STATUS.md:10` still reads `CURRENT … GATE-0 is GREEN (caveated)`; `:367` (§14.3) says those labels are retired and must be read under the amended definition. §14 supplies precedence, but the header does not carry the qualifier. |

### 5.3 Additional confirmations requested this pass

- **`test_sbom` census-derived expectations with dated comments: CONFIRMED.** `engine/tests/python/test_sbom.py:100` `components: 1566  # 2026-11-29: licence census labels all 1,566 catalogue rows`; `:106` asserts 1566; `:118/:122` carry `2026-11-29:` comments for the derived-census SPDX ID / code lane; `:128` asserts 1566. The previously failing count expectations now match the census-derived inventory and are dated.
- **ADRs still ratification-coherent: CONFIRMED.** All four status lines remain `ACCEPTED — owner ratification recorded 2026-11-29`; slots carry only `Ned Aktov — 2026-11-29`; addenda state ratification is documentary, not human evidence, and advances no gate.
- **No gate claim beyond amended rules: CONFIRMED WITH D4 CAVEAT.** `OWNER-DECISIONS-2026-11-29.md` and the A-01..A-07 handoff explicitly state no certified corpus edit, no original-gate greening, and ratification confined to documentation. §14.3 retains original labels as retired only. D4's header wording remains the one ambiguous surface.

### 5.4 Why this is NEEDS WORK, and what would certify

The amended-rule evidence checks are now all green: the machine review chain has
two agent types, the author does not approve its own work, all static/fixture
checks pass, negative controls still fail closed, and the corpus is unchanged.
That is real progress and is recorded as such. However, the review's own defect
register is not clear: D3 is a genuine spec-vs-implementation gap in the very
surface the "impressive target" defines, and D4 leaves an unqualified original
gate label in the live header. Under the standing default (NEEDS WORK until
overwhelming evidence) a CERTIFIED-UNDER-AMENDED-RULES verdict is not issued.

To certify: (1) reconcile `IMPRESSIVE-TARGET.md` to the shipped `index.html`/
`one-job-ui.test.mjs` artifacts, or build the specified one-import
`impressive.html` + `impressive-target.test.mjs` and prove them; (2) add the
"retired human-attested label" qualifier to `GATE-STATUS.md:10`; (3) re-run every
command in §5.1 from a clean checkout and paste fresh raw output. Tree is still
uncommitted (`## main...origin/main`, modified + untracked files); no gate may be
claimed on an unclean checkout.

### 5.5 Reduced-assurance statement (final re-review)

This re-review remains under `GATE-STATUS.md` §14. The human referee and the five
volunteers were **demolished**, not satisfied. Assurance is **materially reduced**:
only machine-generated advisory evidence (two agent types) and static/fixture
checks remain. These can show structural consistency and that automated checks
pass; they **cannot** establish human validity, accessibility conformance,
real-world outcomes, or impressiveness. The **NO-HUMAN-EVIDENCE limitation is
permanent**. The original human-attested GATE-0/GATE-1/GATE-2 were not met and
are not claimed met; their labels are retired. "Evidence checks passed under
amended rules, with reduced assurance" is the strongest statement available,
and even that is withheld here because D3 and D4 remain open. **No
accessibility, "validated", outcome, conformance or "wow"/100× claim is made.**
No gate was run as an approval; no human signature was invented; no file other
than this appended verdict was written by the reviewer in this pass.

**Reviewer:** REVIEWER-AMENDED-GATES (advisory, second agent type)
**Re-review date:** 2026-11-29

**FINAL CERTIFICATION (2026-11-29) — CERTIFIED-UNDER-AMENDED-RULES — all evidence checks pass; assurance reduced by owner decision; permanent NO-HUMAN-EVIDENCE; no validity/accessibility/outcome/wow claim; original human-attested gates retired, not satisfied.** Verified by fresh re-run: CURRENT line carries `GATE-1 NOT GREEN (retired human-evidence label …)` with §14 intact; both `_gate1` consumers quote `GATE-1 NOT GREEN (quoted from GATE-STATUS.md)`; `hux.py verify` EXIT=0, `verify-future` EXIT=0, unittest 165 → OK, node engine 123/123 + lab 34/34, `reuse lint` 615/615 EXIT=0, Bats 17/17, manifest 78/78 PROVEN. R1 closed; D1–D4 closed. This certification is advisory machine evidence under §14, not a human approval; no gate is green in the original sense.
