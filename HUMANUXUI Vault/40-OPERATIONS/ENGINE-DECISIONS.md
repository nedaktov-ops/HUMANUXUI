<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# ENGINE-DECISIONS.md — Architect single-live-default record (Engine v0.1)

> **Recorder:** FIX AGENT E-F2 (Architect). **Date:** 2026-11-29. **Cost: 0.**
> **Authority:** `40-OPERATIONS/ENGINE-BUILD-PLAN.md` §6 (five-step amendment), §7 (PACE register),
> §3 (pinned versions); `40-OPERATIONS/SUPERVISOR-ENGINE.md` §4/§6; `40-OPERATIONS/REVIEWER-ENGINE.md`
> §3/§4/§5. This is **not** an edit to `RECONCILIATION-ADR.md` — that file is untouched by this record.
> **Single-live-default rule:** each decision below has exactly **one** live default. Every displaced
> option is preserved in that decision's §Alternatives and is **not** live. A `PENDING` verdict is a
> debt, not a pass, so none is carried forward here.
> **Report label:** NOT PROVEN — advisory evidence, not a gate; **GATE-1 NOT GREEN / GATE-2 blocked**.
> No git write, no credential, no corpus edit, no gate advance, no "wow"/validated/certified claim.

## Live-default index

| ID | Decision | One live default | Status |
| --- | --- | --- | --- |
| ED-01 | JS suite acceptance command | shell-quoted `*.test.mjs` glob | Accepted 2026-11-29 |
| ED-02 | Corrupted-fixture proof | isolated `negative/` → DP-NAG-001 flip | Accepted 2026-11-29 |
| ED-03 | Engine checks in `just` | invocable aliases, not `verify` aggregate deps | Accepted 2026-11-29 |
| ED-04 | Node version declaration | `engines.node: ">=20"` floor; pinned target 26.13.1 | Accepted 2026-11-29 (record-only) |

Observed runtime re-reported by this recorder on 2026-11-29: `node --version` → `v24.22.3`;
`python3 --version` → `Python 3.12.15`. Neither is asserted as the pinned target.

---

## ED-01 — JS suite acceptance command: `*.test.mjs` glob

### Status
**Accepted — single live default, dated 2026-11-29.** Supersedes the literal text of
`ENGINE-BUILD-PLAN.md` §E-07 acceptance command 1 (`node --test "$TESTS/js"`) **at the record level**.
The displaced text is preserved in §Alternatives; it is not deleted and not waived.

### Context
Plan §E-07 line 299 prescribes `node --test "$TESTS/js"`. On the observed Node **v24.22.3** a bare
directory argument to `--test` is treated as a module/glob entry and fails (`nodejs/node` #64555);
the plan's pinned target is Node **26.13.1 LTS**. Read-only re-run by this recorder on 2026-11-29:

```
$ cd /home/nedaktov/Desktop/HUMANUXUI && node --test engine/tests/js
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
✖ engine/tests/js (35.153283ms)
ℹ tests 1
ℹ suites 0
ℹ pass 0
ℹ fail 1
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 43.895553
NODE_DIR_EXIT=1
```

The glob form runs all 12 tests. Supervisor §6(a) rules this an acceptable deviation that **must be
fixed at the record level, not waived**; reviewer §3 "Defect A" names the exact fix.

### Decision
The one live acceptance command for the JS suite is the **shell-quoted glob**
`node --test "$TESTS/js"/*.test.mjs` — the same path (`ROOT/engine/tests/js`) expressed as its
documented `*.test.mjs` glob. This is the form executed by `verify-engine` and `hux verify` and
recorded in `E-07-handoff.md` / `E-08-handoff.md`. The bare-directory form is **not** a live
acceptance command on the observed runtime.

### Consequences
- Easier: the documented command now matches the shipped path (12/12 pass); no false green hides in
  `hux verify`; the deviation is dated and explicit rather than a silent implementer change.
- Harder: the literal plan text differs from the observed runtime, so any reader comparing plan §E-07
  to the handoff must read this amendment; a future run on the unobserved 26.13.1 binary is still
  `NOT PROVEN` until re-run.
- Unchanged: five primitives, per-primitive default-vs-control assertions, zero dependencies, no gate.

### Alternatives (displaced — preserved, not live)
1. **Displaced:** `node --test "$TESTS/js"` (directory argument). Raw output `MODULE_NOT_FOUND`,
   `NODE_DIR_EXIT=1` above; `NOT PROVEN` on observed runtime. Kept for traceability; not live.
2. **Rejected:** reduce the suite to one test per primitive to dodge the path issue — weakens the
   negative-control coverage that closes the gap (plan §7 D-E07 Alternate), not chosen.
3. **Rejected:** add a third-party test runner to reinterpret the directory argument — violates the
   zero-dependency / stdlib-only restriction (plan §3 restriction 1, §E-07 restrictions).

### Five-step amendment note (plan §6.5)
1. **Proposal (2026-11-29):** amend E-07 acceptance command 1 from the directory form to the
   `*.test.mjs` glob; no signature, path, version or aggregate behaviour change.
2. **Evidence (2026-11-29, read-only re-run by this recorder):** `NODE_DIR_EXIT=1` block above;
   glob form 12/12 pass in `E-07-handoff.md`, `E-08-handoff.md`, `REVIEWER-ENGINE.md` §1.1; observed
   `node --version = v24.22.3`.
3. **Supervisor:** `SUPERVISOR-ENGINE.md` §6(a) — acceptable deviation, MUST be fixed at record level;
   §3 E-07 verdict NEEDS_WORK (decision debt).
4. **Reviewer:** `REVIEWER-ENGINE.md` §3 Defect A — exact fix is the shell-quoted glob plus an
   Architect decision with date; advisory NEEDS WORK, not CERTIFIED.
5. **Record / version:** recorded here as **ED-01 v1.0** with displaced text in §Alternatives;
   dated verdicts filed in `E-07-handoff.md` and `E-08-handoff.md`. No gate advanced.

---

## ED-02 — Corrupted-fixture proof: isolated `negative/` → DP-NAG-001 flip

### Status
**Accepted — single live default, dated 2026-11-29.** Supersedes the literal text of
`ENGINE-BUILD-PLAN.md` §E-07 acceptance command 3 (audit of the whole copied tree). Displaced text is
preserved in §Alternatives.

### Context
Plan §E-07 lines 302–303 copy the **whole** seeded tree to `/tmp/hux-bad-fixture` (which already
contains `positive/`) and audit it with `EXPECT: DP-NAG-001` written to a file. The E-07 handoff's
uncorrupted-copy probe and supervisor §2 / reviewer §3 record that an uncorrupted whole-tree copy
also exits 1 with `finding_count 18`; the `EXPECT:` comment is a label, not a scanner pattern. So that
non-zero does not demonstrate corruption detection. The underlying property is nevertheless real:
the in-suite `test_corrupted_fixture.py` copies **only** `negative/`, asserts baseline exit 0 / zero
findings, appends a real nagging copy to the `EXPECT: NONE` file, then asserts exit ≠ 0,
`finding_count > 0`, `DP-NAG-001` present and the `NOT PROVEN` label. Read-only re-run by this
recorder on 2026-11-29:

```
$ PYTHONPATH=engine/python python3 engine/tests/python/test_corrupted_fixture.py -v
test_corrupted_negative_fixture_is_rejected (__main__.CorruptedFixtureMetaTest.test_corrupted_negative_fixture_is_rejected) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.565s

OK
CORRUPT_TEST_EXIT=0
```

### Decision
The authoritative corrupted-fixture proof is the **isolated negative→positive `DP-NAG-001` flip in
the suite** (`test_corrupted_fixture.py`), not the whole-tree command. The live acceptance command 3
audits `/tmp/hux-bad-fixture/negative` (the isolated negative-only copy) so the 0 → 1 flip is
observable from the command line; the suite test is cited as the authoritative flip proof.

### Consequences
- Easier: the documented command and the real property now agree; the 0 → 1 transition is attributable
  to the injected `DP-NAG-001` copy rather than to the pre-existing `positive/` findings.
- Harder: the plan's whole-tree command text is displaced and must be read with this amendment; the
  proof is scoped to one seeded fixture family, not a claim about general detector completeness.
- Unchanged: the zero-false-positive property on the five negatives and the `NOT PROVEN` stamp stand.

### Alternatives (displaced — preserved, not live)
1. **Displaced:** whole-tree audit of `/tmp/hux-bad-fixture` with an `EXPECT:` comment — exit 1 also
   occurs on the uncorrupted copy (18 findings), so the non-zero is not proof; kept for traceability.
2. **Rejected:** treat any whole-tree non-zero as corruption detection — equivalent to accepting a
   false-positive-equivalent signal; violates the zero-false-positive requirement (plan §E-03).
3. **Rejected:** teach the scanner to match the `EXPECT:` marker — changes detector behaviour and is
   outside this packet's scope (plan §3 restriction 9); not chosen.

### Five-step amendment note (plan §6.5)
1. **Proposal (2026-11-29):** amend E-07 acceptance command 3 to audit the isolated `negative/` copy
   and cite `test_corrupted_fixture.py` as the authoritative flip proof.
2. **Evidence (2026-11-29, read-only re-run by this recorder):** `CORRUPT_TEST_EXIT=0` block above;
   uncorrupted whole-tree exit 1 / 18 findings in `E-07-handoff.md`, `SUPERVISOR-ENGINE.md` §2 and
   `REVIEWER-ENGINE.md` §3.
3. **Supervisor:** `SUPERVISOR-ENGINE.md` §6(b) — acceptable as written only if recorded; the property
   itself is genuinely proven; §3 E-07 NEEDS_WORK (decision debt).
4. **Reviewer:** `REVIEWER-ENGINE.md` §3 Defect B — exact fix is to audit `/tmp/hux-bad-fixture/negative`
   and cite `test_corrupted_fixture.py`; advisory NEEDS WORK.
5. **Record / version:** recorded here as **ED-02 v1.0**, displaced text in §Alternatives; dated
   verdict filed in `E-07-handoff.md`. No gate advanced.

---

## ED-03 — Engine checks: invocable `just` aliases, not `verify` aggregate dependencies

### Status
**Accepted — single live default, dated 2026-11-29.** Supersedes the option of adding `verify-engine*`
as new `verify*` recipe names or as dependencies of the existing `verify` aggregate. Displaced option
is preserved in §Alternatives.

### Context
Plan §E-08 line 314: add new **invocable** just targets, but **do not** add them as dependencies of the
existing `verify` aggregate; the Architect records the single live default. `tests/verify_meta.bats`
ZB-A02(i) asserts exactly **eight** `verify*` recipe names. Read-only observation of `justfile`:
line 64 `verify: verify-structure verify-compare verify-controls verify-meta` (byte-for-byte
unchanged); lines 179–181 `alias verify-engine := engine-verify`, `alias verify-engine-js :=
engine-verify-js`, `alias verify-engine-py := engine-verify-py`; lines 183/186/191 define recipes
`engine-verify`, `engine-verify-js`, `engine-verify-py` behind `_guard-engine`. Reviewer §1.10 measured
`grep -Ec '^verify(-[a-z]+)*:' justfile` → `8` and `tests/verify_meta.bats` 17/17 ok; supervisor §6(c)
rules the choice acceptable and correctly recorded but record-incomplete.

### Decision
The one live default is: Engine checks are exposed as **invocable `just` aliases** `verify-engine`,
`verify-engine-js`, `verify-engine-py` over the recipes `engine-verify`, `engine-verify-js`,
`engine-verify-py`. They are **not** dependencies of the existing `verify` aggregate, which stays
byte-for-byte unchanged; `hux.py verify` invokes them as steps (that is E-08 integration, not a
justfile aggregate dependency). The eight-`verify*` invariant stays true. Changing that invariant
requires a **new** §6 amendment — this one does not do it.

### Consequences
- Easier: `just verify` and `hux verify` keep working; the Engine checks are invocable on demand and
  are genuinely wired into the one aggregator command (`hux verify`) with a proven failing-step
  propagation path; no workflow YAML, no gate change.
- Harder: a bare `just verify` does **not** run the Engine checks; this must stay documented in the
  justfile header, `engine/README.md` and `E-08-handoff.md` so nobody infers otherwise.
- Unchanged: the aggregate line, its echo, `doctor`/`build`/`status`, and the four-subcommand contract.

### Alternatives (displaced — preserved, not live)
1. **Displaced:** add `verify-engine*` as three new `verify*` recipe names / aggregate dependencies —
   would break ZB-A02(i) (`exactly eight`) and therefore `just verify` / `hux verify`; not live.
2. **Rejected:** keep Engine checks as standalone documented commands with no aliases — loses
   invocability through one command; weaker than the chosen alias form, no integrity gain.
3. **Rejected:** a workflow YAML/CI job to run the Engine checks — forbidden by plan §E-08 restrictions
   (no workflow file, no CI badge); not chosen.

### Five-step amendment note (plan §6.5)
1. **Proposal (2026-11-29):** record the alias-not-recipe choice and the glob form (ED-01) as the
   single live default for E-08 integration; leave the `verify` aggregate untouched.
2. **Evidence (2026-11-29, read-only justfile read + reports):** the six justfile lines named in
   Context; `REVIEWER-ENGINE.md` §1.10 (`8`, 17/17 meta-bats) and §1.6 (failing-step propagation,
   `EXIT=1`); `SUPERVISOR-ENGINE.md` §2 integration rows.
3. **Supervisor:** `SUPERVISOR-ENGINE.md` §6(c) — acceptable, correctly recorded, record incomplete;
   §3 E-08 NEEDS_WORK.
4. **Reviewer:** `REVIEWER-ENGINE.md` §4 D4 — record the two integration decisions as an Architect
   decision; functional core sound, packaging/process C, advisory NEEDS WORK.
5. **Record / version:** recorded here as **ED-03 v1.0**, displaced option in §Alternatives; dated
   verdict filed in `E-08-handoff.md`. No gate advanced.

---

## ED-04 — Node version declaration: `>=20` floor, pinned target 26.13.1

### Status
**Accepted — single live default, dated 2026-11-29 (record-only reconciliation, supervisor concern
A4, low).** No `package.json` edit is made by this record.

### Context
`engine/js/package.json` lines 22–24 declare `"engines": { "node": ">=20" }`. Plan §3 pins Node
**26.13.1 LTS** with the instruction to "re-verify and pin at adoption" (bible §10.2 pin policy).
Observed binary is **v24.22.3** (`node --version`, re-reported by this recorder). Supervisor §4 lists
this as a "latest-vs-durable / currency concern (low)" and asks to "record or reconcile (A4)";
reviewer §5 research question 2 asks whether pinned 26.13.1 accepts the directory form (a bounded
external question, not required to close this record).

### Decision
The one live declaration is: keep `engines.node: ">=20"` as the **compatibility floor** in
`engine/js/package.json`, and record Node **26.13.1 LTS** (plan §3) as the **pinned/verified target**;
the observed **v24.22.3** is reported, **not** asserted as the target and **not** claimed to be
26.13.1. The live JS test invocation is the ED-01 glob form on both the floor and the target pending
re-verification on a 26.x binary. No package metadata is changed by this decision.

### Consequences
- Easier: the package remains installable on the observed 24.x and any Node ≥20; version claims are
  honest about what was and was not observed; no dependency or publication change.
- Harder: any claim of testing "on the pinned target" stays `NOT PROVEN` until a 26.13.1 binary is
  actually run; an external answer to reviewer §5 Q2 that flips the glob decision would need a
  further §6 amendment rather than a silent edit.
- Unchanged: zero dependencies, `"private": true`, `exports` map, and the ED-01/ED-03 defaults.

### Alternatives (displaced — preserved, not live)
1. **Displaced / rejected:** pin `engines.node` to exactly `"26.13.1"` — would exclude the observed
   24.22.3 and contradict the compatibility-floor intent; preserved, not live.
2. **Rejected:** remove the `engines` field — drops the compatibility floor and the pin signal;
   no integrity gain.
3. **Rejected:** assert the observed v24.22.3 as the pinned target — contradicts plan §3's 26.13.1
   LTS pin; the observed value is reported only.

### Five-step amendment note (plan §6.5)
1. **Proposal (2026-11-29):** record A4 as a version-declaration reconciliation, no file edit.
2. **Evidence (2026-11-29):** read-only read of `engine/js/package.json:22-24` (`"node": ">=20"`);
   `node --version` → `v24.22.3` re-reported by this recorder; plan §3 pin table (26.13.1 LTS).
3. **Supervisor:** `SUPERVISOR-ENGINE.md` §4 — low, record-only; "record or reconcile (A4)"; §3 E-01
   ON_TRACK.
4. **Reviewer:** `REVIEWER-ENGINE.md` §5 Q2 — bounded external question on 26.x directory-argument
   behaviour; no E-01-specific defect; advisory NEEDS WORK.
5. **Record / version:** recorded here as **ED-04 v1.0** (record-only), displaced options in
   §Alternatives; no package edit, no gate advanced.

---

**End of ENGINE-DECISIONS.md.** These four decisions are architecture/record evidence only; none
advances a gate, releases a packet or makes a validity claim. Gate truth is unchanged: **GATE-1 NOT
GREEN / GATE-2 blocked**. `RECONCILIATION-ADR.md` was not edited. Report label: NOT PROVEN — advisory
evidence, not a gate.

---

## Addendum — 2026-11-29 (I-3, entry-point integrator): verify* recipe count 8 → 12

**Recorded change.** `justfile` exposes four additional invocable advisory targets —
`verify-privacy`, `verify-outcome`, `verify-tokens`, `verify-canon` — each behind a fail-closed
guard (absent checker or input is a hard non-zero). `scripts/hux.py verify` adds matching child
steps: the no-egress checker is run against a deliberately clean synthetic source tree under
`/tmp` so exit 0 witnesses the checker itself (the real tree's findings are never relabelled a
pass), then `hux_outcome.py calm --limit 1`, `engine/tokens/validate_tokens.py` and
`python3 scripts/hux_engine.py stats`. The existing `node --test` step is not duplicated. Every
added step carries the `NOT PROVEN` label; `doctor`, `build`, `status` and the offline `verify`
aggregate are untouched.

**Honest count amendment.** `tests/verify_meta.bats` §ZB-A02 (i) previously asserted exactly
eight `verify*` recipes (seven offline + `verify-live`), an invariant introduced by ZB-A02 and
kept by E-08 through aliases. Adding four real recipes makes the count twelve (eleven offline +
`verify-live`). The Bats assertion and its comments were updated to twelve on this date and now
name the four new targets rather than relying on a bare number. No workflow file was authored,
and the aggregate's five-line dependency contract stays byte-for-byte unchanged; no advisory
checker can silently replace one of its four targets.

**Scope and truth.** This is integration evidence, not a gate decision. **Cost: 0.** No corpus or
canon edit, no credential, no git write, no dependency, no measurement or conformance claim.
Gates unchanged: **GATE-1 NOT GREEN / GATE-2 blocked (0/6)**. Report label: NOT PROVEN — advisory
evidence, not a gate.

*End of 2026-11-29 addendum.*

---

## Addendum — 2026-11-29 (X-7, single-surface integrator): verify* recipe count 12 → 17

**Recorded change.** `justfile` exposes five more invocable advisory targets —
`verify-components` (aggregate), `verify-sbom`, `verify-ledger`, `verify-pwa` and
`verify-energy` — each child behind a fail-closed guard (`_guard-sbom`,
`_guard-ledger`, `_guard-pwa`, `_guard-energy`). `scripts/hux.py verify` adds
matching child steps: `hux_sbom.py`, `hux_ledger.py ledger --report` (the
standalone module requires the `ledger` subcommand token before a bare
`--report`), `hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out
/tmp/opencode/hux-pwa-out` against a tiny local fixture created and removed by
the caller, and `hux_energy.py --bytes 1024`. The existing `node --test` step is
not duplicated. Every added step carries `NOT PROVEN`; `doctor`, `build`,
`status` and the offline `verify` aggregate are untouched. The same date saw the
two component primitives (`mergeableState`, `consentEffect`) integrated into
the public barrel and the declarative runtime (`data-hux="merge"` and
`data-hux="consent-effect"`), and their binding files merged into the
consolidated evidence map (23 → 25 binding keys, 78 source entries).

**Honest count amendment.** `tests/verify_meta.bats` §ZB-A02 (i) asserted exactly
twelve `verify*` recipes after the earlier I-3 addendum. Adding five real
recipes makes the count seventeen (sixteen offline + `verify-live`). The Bats
assertion and its comments were updated on this date and now name all five new
targets. No workflow file was authored, and the aggregate's five-line dependency
contract stays byte-for-byte unchanged; no component checker can silently
replace one of its four targets.

**Scope and truth.** This is integration evidence, not a gate decision. **Cost: 0.**
No corpus or canon edit, no credential, no git write, no dependency, no
measurement or conformance claim. Gates unchanged: **GATE-1 NOT GREEN / GATE-2
blocked (0/6)**. Report label: NOT PROVEN — advisory evidence, not a gate.

*End of 2026-11-29 X-7 addendum.*

---

## RE-I7 addendum (2026-11-29) — verified-target count 17 → 23

**Recorded change.** On 2026-11-29 CODE AGENT RE-I7 added six invocable
advisory targets: `verify-reverse` (aggregate) and one fail-closed child per
incorporated tool — `verify-reverse-at-transcript`, `verify-reverse-variance`,
`verify-reverse-infer`, `verify-reverse-content-id` and
`verify-reverse-offline-audit` — each behind `_guard-reverse`, each preparing
its own `/tmp/opencode` fixture and removing it on exit. `scripts/hux.py verify`
adds five matching child steps; `hux_infer.py infer --check` exit 1 is recorded
as a PASS of the refusal check only when the tool printed
`cloud_fallback=false` and `local_ready=false`; every other exit fails closed.
No `node --test` step is duplicated. `doctor`, `build`, `status` and the
offline `verify` aggregate are untouched; the aggregate's five-line dependency
contract stays byte-for-byte unchanged.

**Honest count amendment.** `tests/verify_meta.bats` §ZB-A02 (i) asserted
exactly seventeen `verify*` recipes after the X-7 addendum. Adding six real
recipes makes the count twenty-three (twenty-two offline + `verify-live`). The
Bats assertion, its recipe list and its comments were updated on this date.
No workflow file was authored and no live path entered the offline aggregate.

The same date integrated four incorporated reverse-engineering primitives into
the public barrel and the declarative runtime (17 default arms / 17 control-arm
names; `data-hux="consent-gate|dnt-signal|delta|pairing"`), and merged
`consent-gate-dnt.json` and `delta-pairing.json` into the consolidated evidence
map (25 → 29 keys, 144 → 161 entries, 78 → 95 source entries across seven
binding files). All four negative arms stay behind `data-hux-control`.

**Scope and truth.** This is integration evidence, not a gate decision.
**Cost: 0.** No corpus or canon edit, no credential, no git write, no
dependency, no measurement or conformance claim. Gates unchanged: **GATE-1 NOT
GREEN / GATE-2 blocked (0/6)**. Report label: NOT PROVEN — advisory evidence,
not a gate.

*End of 2026-11-29 RE-I7 addendum.*

---

## M-10 addendum (2026-11-29) — moonshot integration; verified-target count 23 → 30

**Recorded change.** On 2026-11-29 CODE AGENT M-10 exposed all six moonshot
tools through the one `scripts/hux.py` entry point (doctor/verify/build/status
unchanged; `foundry`, `challenge`, `prereg`, `capture`, `claim-gate`, `simulate`
already shimmed additively; two new opt-in lanes `verify-engine` and
`verify-moonshot` added, each ending with `NOT PROVEN (offline fixtures)`). No
step was added to the offline `verify` aggregate: its step-and-verdict trace is
byte-identical before and after (SHA-256
`3912018e80c41beb59b95bbf4ff95f750ba33186e10bcceffde6d0c9fc490f5b`).
`justfile` gained `verify-moonshot` plus one fail-closed target per tool; each
refusal lane requires exit 2 and treats any other exit as a hard failure.

**Honest count amendment.** `tests/verify_meta.bats` §ZB-A02 (i) asserted
exactly twenty-three `verify*` recipes after the RE-I7 addendum. Adding seven
real recipes makes the count **thirty** (twenty-nine offline + `verify-live`).
The Bats assertion, its recipe list and its comments were updated on this date.
No workflow file was authored, no live path entered the offline aggregate and
no core `verify` dependency was changed.

**Evidence-map merge.** `moonshot-patterns.json` (23 canon-verified pattern
entries) is merged into `engine/evidence-map.json` as a dedicated top-level
`moonshot` section carrying the source file's label/stamp/sources/advisory/
patterns/bindings verbatim. The core `bindings` object keeps its **29 keys /
161 entries**, `label` and the seven-file `sources` list; no primitive key was
widened to smuggle a claim. `engine/validate_evidence_map.py` now cross-checks
the merged section field-for-field against the source file, resolves every
entry verbatim against canon, rejects any pattern-role leak into the core
bindings, and reports the check explicitly. `tools/fixtures/evidence/
drift-binding.json` was regenerated from the merged map with exactly one canon
field drifted (`bindings.verifiedCompletion[0].confidence` HIGH → LOW); the
validator still accepts the real map (exit 0) and rejects the drift (exit 1).
Its new `.license` sidecar makes the regenerated fixture SPDX-clean under
`reuse lint-file`.

**Site packaging.** `mkdocs.yml` gained one nav entry linking
`docs/how-to/run-the-interaction-lab.md` as a demo host only, plus an explicit
`exclude_docs` line for `labs/interaction-lab/README.md` (it conflicts with the
lab `index.html` and had made `mkdocs build --strict` abort with one warning).
Strict build now exits 0. No corpus file, generated page, gate record or
credential was touched.

**Scope and truth.** This is integration evidence, not a gate decision.
**Cost: 0.** No canon/corpus/baseline/provenance edit, no credential, no git
write, no measurement, no validity claim. Gates unchanged: **GATE-0 GREEN
(caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6)**. Report label: NOT PROVEN
— advisory evidence, not a gate. No "wow"/validated/accessible claim is made.

*End of 2026-11-29 M-10 addendum.*

---

## FS-I8 addendum (2026-11-29) — future-stack visibility; verified-target count 30 → 31

**Recorded change.** On 2026-11-29 CODE AGENT FS-I8 added three additive opt-in
lanes to `scripts/hux.py`: `mcp` (one JSON-RPC line delegated to the read-only
stdio canon server at `tools/mcp/server.py`), `verify-future` (the five FS-I
checkers: `dtcg_drift.py`, `check_discovery.py`, `tracker_scan.py`,
`vision_clause_lint.py` and the licence-field checker in diagnostic mode) and
`coverage` (re-counts 26 files / 457 rows / 764 URLs / 6 link slices and
reconciles `67+95+85+90+78+42=457` from the six `ROW-COVERAGE-*.md` reports).
All three end with `NOT PROVEN (offline fixtures)`. The licence-field checker
is the one diagnostic lane: exit 1 is its honest finding report over the
1,566-row corpus (all rows classified `null`); exit 2 (input error) fails
closed. No step was added to the offline `verify` aggregate: its five-line
dependency contract and `doctor`/`build`/`status` are untouched.

**Honest count amendment.** `tests/verify_meta.bats` §ZB-A02 (i) asserted
exactly thirty `verify*` recipes after the M-10 addendum. Adding one real
recipe makes the count **thirty-one** (thirty offline + `verify-live`). The Bats
assertion, its recipe list and its comments were updated on this date. No
workflow file was authored, no live path entered the offline aggregate and no
core `verify` dependency was changed. `justfile` gained `verify-future` with a
fail-closed `_guard-future` checking every checker, input file and directory.

**Scope and truth.** This is integration evidence, not a gate decision.
**Cost: 0.** No canon/corpus/baseline/provenance edit, no credential, no git
write, no measurement, no validity claim. Gates unchanged: **GATE-0 GREEN
(caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6)**. Report label: NOT PROVEN
— advisory evidence, not a gate.

*End of 2026-11-29 FS-I8 addendum.*
