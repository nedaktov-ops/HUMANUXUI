<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-07 handoff — Tests (node:test + unittest)

**Author:** CODE AGENT E-07 (test-first gate keeper). **Timestamp:** 2026-11-29T05:13:22Z.
**Status:** NOT PROVEN — advisory evidence, not a gate. Implementing agent wrote files only;
no gate run, no git, no corpus/canon edit, no credential.

GATE: GATE-0 **NOT GREEN**; GATE-1 **NOT GREEN**; GATE-2 **NOT GREEN — 0/6** (verbatim truth from
`40-OPERATIONS/GATE-STATUS.md`). This corrective build does not advance any gate.

## Files written

- `engine/tests/js/`: `verified-completion.test.mjs`, `honest-progress.test.mjs`,
  `symmetric-consent.test.mjs`, `blameless-error.test.mjs`, `adaptive-depth.test.mjs`,
  `barrel.test.mjs` — 12 `node:test` tests; each primitive has a default-arm gate and a
  negative-arm gate asserting the anti-pattern is present in the control and absent from
  the default arm.
- `engine/tests/python/`: `test_canon_api.py` (E-02), `test_cli_audit.py` (E-03),
  `test_evidence_map.py` (E-06, rules.json cross-check ENFORCED),
  `test_corrupted_fixture.py` (corrupted-fixture meta-test) — 13 stdlib `unittest` tests.
- `engine/tests/README.md` — residue: exact commands, coverage map, sandbox-override rule,
  and the two open defects below.

No pytest, no network, no snapshot reused as a pass, no skipped/disabled test, no
"validated outcome" assertion. Data-root overrides occur only in isolated temp sandboxes
that test fail-closed behaviour; no check is relaxed.

## Acceptance command 1 — `node --test "$TESTS/js"` — EXIT 1 (OPEN DEFECT)

Raw output (verbatim):

```text
node:internal/modules/cjs/loader:1568
  throw err;
  ^

Error: Cannot find module '/home/nedaktov/Desktop/HUMANUXUI/engine/tests/js'
    at Module._resolveFilename (node:internal/modules/cjs/loader:1564:15)
    at wrapResolveFilename (node:internal/modules/cjs/loader:1118:27)
    at defaultResolveImplForCJSLoading (node:internal/modules/cjs/loader:1142:10)
    at resolveForCJSWithHooks (node:internal/modules/cjs/loader:1169:12)
    at Module._load (node:internal/modules/cjs/loader:1341:5)
    at wrapModuleLoad (node:internal/modules/cjs/loader:261:19)
    at Module.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:154:5)
    at node:internal/main/run_main_module:33:47 {
  code: 'MODULE_NOT_FOUND',
  requireStack: []
}

Node.js v24.22.3
✖ /home/nedaktov/Desktop/HUMANUXUI/engine/tests/js (35.841343ms)
ℹ tests 1
ℹ suites 0
ℹ pass 0
ℹ fail 1
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 45.145537
CMD1_EXIT=1
```

Environment is `node v24.22.3`, not the planned `v26.13.1 LTS`. Since Node 21 a
directory argument to `--test` is treated as a glob/entry module and fails
(`nodejs/node` issue #64555). The exact command is NOT PROVEN on this runtime and is
**not waived**. Equivalent glob form, raw output:

```text
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (1.132182ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.355504ms)
✔ barrel exports exactly the five primitives (2.384114ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.38606ms)
✔ blamelessError default: condition blamed, input preserved, one next action (1.46429ms)
✔ blamelessError negative arm blames the person; default arm never does (0.492114ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (1.7242ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.378606ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (2.592989ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.411081ms)
✔ verifiedCompletion default: done only after exact read-back (1.957924ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.402895ms)
ℹ tests 12
ℹ suites 0
ℹ pass 12
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 115.013631
GLOB_EXIT=0
```

## Acceptance command 2 — unittest discover — EXIT 0

Raw output (verbatim):

```text
test_deterministic_id_order_and_fresh_copies (test_canon_api.CanonApiTest.test_deterministic_id_order_and_fresh_copies) ... ok
test_frozen_counts_and_not_proven_label (test_canon_api.CanonApiTest.test_frozen_counts_and_not_proven_label) ... ok
test_sandbox_count_drift_fails_closed (test_canon_api.CanonApiTest.test_sandbox_count_drift_fails_closed) ... ok
test_unknown_id_is_omitted_never_invented (test_canon_api.CanonApiTest.test_unknown_id_is_omitted_never_invented) ... ok
test_missing_path_exit_2 (test_cli_audit.CliAuditTest.test_missing_path_exit_2) ... ok
test_negative_fixture_exit_0_with_zero_findings (test_cli_audit.CliAuditTest.test_negative_fixture_exit_0_with_zero_findings) ... ok
test_positive_fixture_exit_1_with_cited_dp_rules_and_stamp (test_cli_audit.CliAuditTest.test_positive_fixture_exit_1_with_cited_dp_rules_and_stamp) ... ok
test_unresolved_advisory_token_is_a_hard_error_exit_2 (test_cli_audit.CliAuditTest.test_unresolved_advisory_token_is_a_hard_error_exit_2) ... ok
test_corrupted_negative_fixture_is_rejected (test_corrupted_fixture.CorruptedFixtureMetaTest.test_corrupted_negative_fixture_is_rejected) ... ok
test_forbidden_claim_token_in_a_binding_is_rejected (test_evidence_map.EvidenceMapTest.test_forbidden_claim_token_in_a_binding_is_rejected) ... ok
test_real_map_passes_with_enforced_rules_crosscheck (test_evidence_map.EvidenceMapTest.test_real_map_passes_with_enforced_rules_crosscheck) ... ok
test_unknown_rule_binding_rejected_against_rules_json (test_evidence_map.EvidenceMapTest.test_unknown_rule_binding_rejected_against_rules_json) ... ok
test_unresolved_finding_id_is_rejected (test_evidence_map.EvidenceMapTest.test_unresolved_finding_id_is_rejected) ... ok

----------------------------------------------------------------------
Ran 13 tests in 2.334s

OK
PIPE_STATUS=0
```

## Acceptance commands 3 and 4 — corrupted-fixture meta-proof — EXIT 1 (required non-zero)

Raw output (verbatim; commands 3/4 redirect report output to `/dev/null`, so the
observable evidence is the exit code):

```text
--- CMD 3 ---
CMD3_EXIT=0
--- CMD 4 ---
CMD4_EXIT=1
TEST_NONZERO_EXIT=0
```

The required non-zero is present. **Open defect (not waived):** this command audits the
whole copied tree, which already contains `positive/` fixtures. Probe on an uncorrupted
copy:

```text
UNCORRUPTED_WHOLE_TREE_EXIT=1
finding_count 18
```

So the whole-tree non-zero does not by itself prove corruption is detected; the `EXPECT:`
comment is a label, not a scanner pattern. The genuine flip is proven inside the suite by
`test_corrupted_fixture.py`: isolated `negative/` copy → exit 0 / zero findings; inject
real DP-NAG-001 copy into the `EXPECT: NONE` file → exit 1 / DP-NAG-001 hit. That test is
green (see command 2).

## Supervisor / reviewer / architect verdicts — file-backed, dated 2026-11-29

Both defects above remain **open and unwaived**; they are reported for the coordinator, not fixed by
this author. Verdicts below are transcribed from the 40-OPERATIONS reports, not self-reports.

- **Supervisor (value / V1–V9), 2026-11-29: NEEDS_WORK (decision debt); value score HIGH (suite) /
  MEDIUM (record).** Transcribed from `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Genuine negative
  controls: default-vs-control asserted per primitive; in-suite corrupted-fixture test is a real flip
  (0 → 1, DP-NAG-001). Two open defects at the *command/text* level (§6), unamended." §7 records the
  two E-07 defects as an open Architect-decision gap.
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK — not CERTIFIED.** Transcribed from
  `40-OPERATIONS/REVIEWER-ENGINE.md` §3 and §1.1/§1.2: 12/12 JS and 13/13 Python tests pass under
  re-run; both defects are real and unamended, but neither hides a false green in the shipped path.
  **Defect A:** `node --test engine/tests/js` → `MODULE_NOT_FOUND` on observed Node v24.22.3 (exit 1);
  the exact fix is to amend acceptance command 1 to the shell-quoted glob
  `node --test "$TESTS/js"/*.test.mjs` with an Architect decision + date in this handoff and E-08.
  **Defect B:** the plan's whole-tree command exits 1 even on an uncorrupted copy (18 findings), so it
  does not prove corruption detection; the authoritative flip is `test_corrupted_fixture.py` (isolated
  `negative/` copy → 0; real DP-NAG-001 injection → 1), re-run by the reviewer as
  `test_corrupted_negative_fixture_is_rejected ... ok / Ran 1 test ... OK / EXIT=0`; the exact fix is
  to audit `/tmp/hux-bad-fixture/negative` in acceptance command 3. Both block CERTIFICATION on
  documentation/decision grounds, not behaviour.
- **Architect (single live default), 2026-11-29: recorded — NEEDS_WORK on metadata debt only.**
  The two §6 amendments are now filed as the single live default in
  `40-OPERATIONS/ENGINE-DECISIONS.md` (ED-01 glob acceptance command; ED-02 isolated negative→positive
  `DP-NAG-001` flip). Displaced command text is preserved there in §Alternatives; no gate advanced.
  D1–D3 REUSE metadata remains an open debt and is not waived.
  **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**
