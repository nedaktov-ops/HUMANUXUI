<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-09-20261129 -->

# M-09 handoff — fail-closed test keeper for the moonshot lanes

**Date:** 2026-11-29 · **Author:** code agent M-09 (CW-4 test builder / AS-2 / AS-3).
**Report label:** NOT PROVEN — advisory evidence, not a gate.
**Trace line:** HUX-BUILD-M-09-20261129 (shared with ASSURE and GOVERN).
**Raw-output provenance:** every block below was written mechanically from a
foreground capture in `/tmp/opencode/m09-accept/` at the moment of execution;
nothing was retyped, inferred or reconstructed. No suite was skipped.

## Deliverables

| File | Status |
| --- | --- |
| `engine/tests/python/test_moonshot_foundry.py` | written, 4 tests |
| `engine/tests/python/test_moonshot_challenge.py` | written, 6 tests |
| `engine/tests/python/test_moonshot_claim.py` | written, 7 tests |
| `engine/tests/python/test_moonshot_simulate.py` | written, 5 tests |
| `engine/tests/js/moonshot-lab.test.mjs` | **not written** — duplicate coverage; see duplication check below |
| this handoff with raw output | written |

All four Python files are `unittest` + stdlib only: no pytest, no network, no
clock-based id, no corpus/canon/baseline edit, no background process, no human
participant and no `skip` decorator. Every negative control copies the shipped
fixture into a private `tempfile` sandbox and asserts a non-zero exit, so a
check that returned 0 for everything would fail these tests.

## Duplication check (JS file deliberately not created)

The packet's conditional deliverable was checked before writing anything.
The M-03/M-04 suites already cover all three named surfaces:

* `labs/interaction-lab/tests/lab.test.mjs:261` — imports `bootHux` and `STAMP`
  from `engine/js/runtime.js` and asserts no primitive is reimplemented.
* `labs/interaction-lab/tests/patterns.test.mjs:138-172` — imports all five
  pattern modules (`p1`..`p5`) and asserts each mounts with its `CONTROL_ARM`.
* `labs/interaction-lab/tests/patterns.test.mjs:174-186` — no control arm is
  mounted by default; `:213-348` — each named control arm is detected as bad.
* `labs/interaction-lab/tests/lab.test.mjs:344-407` — control region is hidden
  until an explicit click; all 17 negative arms mount only after that action.

Writing a second `engine/tests/js/moonshot-lab.test.mjs` would duplicate that
coverage, so none was added. Both M-03/M-04 suites were run directly as
supporting evidence (their directory is outside the `engine/tests/js/*.test.mjs`
glob).

## Exact acceptance commands — raw output and EXIT

### 1. JS engine suites
```bash
node --test "$ROOT/engine/tests/js/*.test.mjs"
```

EXIT: `0`

```text
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (4.206661ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.740002ms)
✔ barrel exports exactly the seventeen primitives (3.423722ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.524531ms)
✔ the incorporated controls keep their isolated negative-arm names (0.243308ms)
✔ blamelessError default: condition blamed, input preserved, one next action (2.796768ms)
✔ blamelessError negative arm blames the person; default arm never does (0.754208ms)
✔ one barrel: 17 primitives, 17 frozen control-arm names, no control bodies (8.044506ms)
✔ the one-import surface carries both new primitives, mounts and runtime (0.525403ms)
✔ no primitive was copied: barrel and adapters import, delegation is by identity (11.526252ms)
✔ data-hux="merge" boots declaratively: deterministic state, stamp, reduced motion (11.129003ms)
✔ data-hux="consent-effect" boots: withdrawal invokes real effects, grant does not (6.587873ms)
✔ both new control arms stay behind data-hux-control and never leak (2.530781ms)
✔ consentEffect default: granting does not delete state or stop behaviours (10.066561ms)
✔ consentEffect withdrawal deletes namespace keys and stops behaviours (1.256758ms)
✔ consentEffect export is deterministic across input order and repeated calls (1.10103ms)
✔ consentEffectControl only hides the UI: no deletion, no behaviour stop (3.050008ms)
✔ consentEffect keeps symmetric defaults; control is asymmetric and pre-checked (0.916761ms)
✔ realist gate: acceptance without a working withdrawal is not claimed effective (0.85063ms)
✔ consentEffect and control are safe on malformed input (1.187208ms)
✔ consentGate default: every behaviour is blocked before a grant (4.516189ms)
✔ consentGate grants only the explicitly granted category (4.201993ms)
✔ consentGate withdrawal re-blocks; calls are pure and independent (0.977767ms)
✔ consentGateControl allows everything and is isolated from the default (0.75956ms)
✔ consentGate fails closed on unknown, missing and ambiguous categories (0.488217ms)
✔ consentGate is deterministic across input order and safe on malformed input (1.349095ms)
✔ encodeDelta: one canonical string with version tag, sorted keys and stable separators (7.706542ms)
✔ encodeDelta: arrival order and retries cannot change the wire bytes (2.250774ms)
✔ decodeDelta: round trip preserves every update and yields canonical order (1.574756ms)
✔ deltaEncodingControl: isolated order-dependent arm differs from the default (0.970567ms)
✔ decodeDelta: malformed input is rejected, never silently accepted (5.312456ms)
✔ encodeDelta: unencodable or untagged updates are rejected, not coerced (1.623335ms)
✔ dntSignal default: GPC is honoured and named as a data source (8.685269ms)
✔ dntSignal default: DNT wire form and combined signals are deterministic (0.49467ms)
✔ dntSignal default: local opt-out rules are honoured as data (5.284715ms)
✔ dntSignalControl ignores every signal and is isolated from the default (0.604845ms)
✔ dntSignal is safe on malformed input and freezes its result (0.760139ms)
✔ import is DOM-free and every adapter mounts into the supplied root (14.002581ms)
✔ mountVerifiedCompletion: done waits for verified read-back (default), optimistic only under control (1.524466ms)
✔ mountHonestProgress: strings derive from report, never from time (default only) (5.466281ms)
✔ mountSymmetricConsent: value-first, unchecked, equal weight, reversible (default only) (4.218784ms)
✔ mountBlamelessError: condition blamed, input preserved (default only) (6.046247ms)
✔ mountAdaptiveDepth: annotations fade on demonstrated skill; reduced motion honoured (1.077113ms)
✔ default path NEVER reaches a control arm; control:true is the only gate (5.277493ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (3.281588ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.743894ms)
✔ informationScent default: concrete labels with previews and one salient element pass (12.891798ms)
✔ informationScent default flags vague labels, missing previews and multiple salient elements (0.908697ms)
✔ informationScent negative control accepts every problem the default rejects (3.86269ms)
✔ informationScent is input-safe: no labels or empty input is deterministic (0.615676ms)
✔ barrel exports exactly all seventeen primitives and a frozen CONTROL_ARMS map (5.122558ms)
✔ original five barrel exports remain byte-identical references (0.538635ms)
✔ hux.js one-import surface carries primitives, mounts, runtime and stamp (0.574373ms)
✔ all seventeen declarative boots mount, stamp, are idempotent and destroy cleanly (35.992699ms)
✔ six new behaviours parse data-hux-* options into their primitives (13.824845ms)
✔ every Control arm is isolated behind control:true (all seventeen) (21.889513ms)
✔ six new mounts are keyboard-operable, reduced-motion aware and stamped (7.908725ms)
✔ new mounts delegate to the primitives instead of reimplementing them (3.402424ms)
✔ original five behaviours are unchanged (4.603952ms)
✔ localeReadiness default: logical CSS, dir, no flag branching, redundant colour, locale calendar, notes pass (9.585017ms)
✔ localeReadiness default flags every hard-coded locale assumption (5.049372ms)
✔ localeReadiness negative control accepts the assumptions the default rejects (1.31613ms)
✔ localeReadiness is input-safe and never accepts country-flag stereotyping (0.894602ms)
✔ mergeableState: replay of the same updates is identical (19.324204ms)
✔ mergeableState: updates commute — arrival order does not change the result (0.693009ms)
✔ mergeableState: equal-counter concurrent writes are reported, not hidden (1.534172ms)
✔ mergeableStateControl: isolated order-dependent arm differs from the default (1.727111ms)
✔ mergeableState: malformed input is safe — no throw, empty result (1.94289ms)
✔ mergeableState: caller-supplied clock is lazy and never implicit (0.914319ms)
✔ protectedAttention default: defers at protected boundaries, delivers cheaply, batches to next safe boundary (5.983903ms)
✔ protectedAttention default: urgent breaks through, is announced explicitly and never silent (5.051881ms)
✔ protectedAttention default: per-boundary cap silences-and-records the excess (no silent nudges) (0.913014ms)
✔ protectedAttention default: unknown boundary protects attention; silenceExcess=false defers instead (0.900955ms)
✔ protectedAttention negative arm is covert/manipulative; default arm never is (0.990361ms)
✔ protectedAttention negative cases: empty input and determinism (0.859103ms)
✔ recoveryGuarantee default: condition blamed, input kept, one or more working actions (4.749225ms)
✔ recoveryGuarantee default: sandbox and undo run before blocking and restore input (1.780513ms)
✔ recoveryGuarantee default: recurrence escalates without blame or data loss (4.430276ms)
✔ recoveryGuarantee default: empty or malformed actions still yield a working action (1.801609ms)
✔ recoveryGuarantee negative arm blames and loses input; default never does (1.058028ms)
✔ one barrel: 17 default arms, 17 frozen control-arm names, no control bodies (4.587533ms)
✔ all four declarative mounts boot with stamps, keyboard controls and reduced motion (14.391454ms)
✔ reduced-motion preference is recorded and no transition style is set (2.867084ms)
✔ each negative arm is isolated behind data-hux-control and user actions stay default (5.399133ms)
✔ no primitive was copied: barrel, adapters and controls delegate by identity (2.488061ms)
✔ importing runtime.js and hux.js never touches the DOM (45.024622ms)
✔ declarative boot mounts all five behaviours, is idempotent, and destroys cleanly (17.615116ms)
✔ bootHux() resolves the global document at call time, not at import (1.048785ms)
✔ soundBudget default: silent visual-only channel, flat/falling tone, rising only if urgent (4.198679ms)
✔ soundBudget default: max-concurrent=1 — second simultaneous sound is silenced and recorded (4.930854ms)
✔ soundBudget default: at most 3 routine sounds per window; urgent not capped (0.903442ms)
✔ soundBudget default: one quiet-everything control silences every channel (0.855172ms)
✔ soundBudget negative cases: future deferred, stale suppressed, deterministic (5.03537ms)
✔ soundBudget negative arm is maximal/manipulative; default arm never is (1.069662ms)
✔ write -> readBack round trip prefers IndexedDB and returns exact bytes (11.250572ms)
✔ namespaces isolate bytes across instances sharing one driver (2.000471ms)
✔ fallback order is IndexedDB, then localStorage, then memory (1.332002ms)
✔ prefer reorders backends; an unknown preference is ignored (0.903703ms)
✔ async-only drivers are not treated as available by the sync contract (0.602913ms)
✔ failure path: both durable backends unavailable still round-trips in memory, isolated (0.99677ms)
✔ pair satisfies the synchronous verifiedCompletion contract without a false done (1.485211ms)
✔ invalid inputs and corrupt payloads fail loudly instead of silently passing (1.767187ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (4.674293ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.827828ms)
✔ trustedPairing: explicit matching confirmation is required and reported (5.282035ms)
✔ trustedPairingControl: isolated auto-trust arm differs from the default (0.910093ms)
✔ trustedPairing: missing, mismatched or unapproved confirmation denies trust (3.347882ms)
✔ trustedPairing: invalid identities and malformed input fail closed (1.07633ms)
✔ verifiedCompletion default: done only after exact write + read-back (2.74276ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.559424ms)
✔ waitQuality default: objective latency and retrospective rating are separate records (2.501327ms)
✔ waitQuality default: rating is asked only after completion (0.609085ms)
✔ waitQuality is deterministic and rejects malformed inputs safely (4.770605ms)
✔ waitQuality negative arm fakes progress and asks early; default does neither (0.82013ms)
ℹ tests 114
ℹ suites 0
ℹ pass 114
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 890.648818
```

### 2. Full Python discovery
```bash
python3 -m unittest discover -s "$ROOT/engine/tests/python"
```

EXIT: `1`

```text
...............................F................................F..............................................................F.............................
======================================================================
FAIL: test_merged_map_preserves_23_originals_and_adds_two (test_component_bindings.ComponentBindingTest.test_merged_map_preserves_23_originals_and_adds_two)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_component_bindings.py", line 148, in test_merged_map_preserves_23_originals_and_adds_two
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

======================================================================
FAIL: test_merged_count_and_labels (test_evidence_merge.EvidenceMergeTest.test_merged_count_and_labels)
29 keys / 161 entries; all 25 earlier keys preserved; labels unchanged.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_evidence_merge.py", line 133, in test_merged_count_and_labels
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

======================================================================
FAIL: test_merged_map_preserves_25_prior_keys_and_adds_four (test_reverse_bindings.ReverseBindingTest.test_merged_map_preserves_25_prior_keys_and_adds_four)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_reverse_bindings.py", line 166, in test_merged_map_preserves_25_prior_keys_and_adds_four
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

----------------------------------------------------------------------
Ran 157 tests in 27.800s

FAILED (failures=3)
```

### 3. One entry point
```bash
python3 "$ROOT/scripts/hux.py" verify
```

EXIT: `1`

```text
[hux] verify
[hux] report label: NOT PROVEN (offline fixtures)
[hux] $ just --justfile /home/nedaktov/Desktop/HUMANUXUI/justfile verify
python3 "/home/nedaktov/Desktop/HUMANUXUI/scripts/verify_structure.py"
REPORT: NOT PROVEN (offline fixtures)
source=corpus tables (read-only) network=none verification_bypass=none
paths=50 (research/paths-*.md unique headings: 1..50)
domains=25 (P01, P02, P03, P04, P05, P06, P07, P08, P09, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25)
tools=332 (across 25 findings files)
50/25/332
expected=50/25/332
GATE: PASS (NOT PROVEN (offline fixtures)) — counts match the evidence lockfile
python3 "/home/nedaktov/Desktop/HUMANUXUI/scripts/compare_metadata.py"
REPORT: NOT PROVEN (offline fixtures)
resolver=OfflineFixtureResolver network=none verification_bypass=none snapshots-dir=/home/nedaktov/Desktop/HUMANUXUI/fixtures/registry-snapshots
snapshots=crossref.json,openalex.json records=4
P03-f09 MATCH [PASS] title/author/year all agree
P18-f04 MATCH [PASS] title/author/year all agree
P19-f10 MATCH [PASS] title/author/year all agree
P19-f11 MATCH [PASS] title/author/year all agree
claims=4 MATCH=4 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0
MISMATCH => FAIL; NOT_FOUND and NO_MACHINE_ID also fail closed (no skip flag)
GATE: PASS (NOT PROVEN (offline fixtures)) — 4 corrected rows verified offline
python3 "/home/nedaktov/Desktop/HUMANUXUI/scripts/controls.py"
REPORT: NOT PROVEN (offline fixtures)
resolver=OfflineFixtureResolver network=none verification_bypass=none
snapshots=crossref.json,openalex.json records=4
E1=NOT_FOUND finding=P03-f09 verdict=NOT_FOUND gate=FAIL :: DOI absent from offline-fixture snapshot — not resolvable offline
E2=MISMATCH finding=P18-f04 verdict=MISMATCH gate=FAIL :: title Jaccard 0.071 < 0.80; author surnames ['danielmeier', 'jocham', 'ullsperger'] != ['iskander']
E3=CAUGHT finding=P19-f10/f11 verdict=MISMATCH gate=FAIL :: author surnames ['chen', 'fan'] != ['fan', 'guthrie', 'levinson']
E4=NO_MACHINE_ID finding=P99-no-id verdict=NO_MACHINE_ID gate=FAIL :: no DOI on the claim: cannot be machine-verified (fail-closed)
E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
CORRECTED P03-f09 MATCH :: title/author/year all agree
CORRECTED P18-f04 MATCH :: title/author/year all agree
CORRECTED P19-f10 MATCH :: title/author/year all agree
CORRECTED P19-f11 MATCH :: title/author/year all agree
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
bats "/home/nedaktov/Desktop/HUMANUXUI/tests/verify_meta.bats"
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): thirty invocable verify targets; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
ok 12 I-3 empty in-file author list never passes the 'et al.' prefix rule
ok 13 I-4 fail_input: missing evidence/config.json fails closed without crashing
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 15 P-3 (ii): missing site directory fails closed in hux verify and verify-site
ok 16 P-3 (iii): corrupted prototype copy fails verify-prototypes twice
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/prototype_check.py --root /home/nedaktov/Desktop/HUMANUXUI
PROTOTYPE CHECK — unvalidated-artefact guardian (labels + safety only)
root: /home/nedaktov/Desktop/HUMANUXUI
node: /home/nedaktov/.local/share/mise/installs/node/24/bin/node v24.22.3
[PASS] calm-completion: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
[PASS] honest-wait: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
[PASS] consent-symmetry: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
SUMMARY: 3/3 prototypes pass; 0 fail
[hux] EXIT=0
[hux] $ just --justfile /home/nedaktov/Desktop/HUMANUXUI/justfile verify-engine
# Node accepts the documented *.test.mjs glob on every pinned version;
# a bare directory argument is not accepted on the observed 24.x build.
node --test "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/js/*.test.mjs"
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (2.698755ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.753653ms)
✔ barrel exports exactly the seventeen primitives (4.329779ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.729249ms)
✔ the incorporated controls keep their isolated negative-arm names (0.99145ms)
✔ blamelessError default: condition blamed, input preserved, one next action (2.499795ms)
✔ blamelessError negative arm blames the person; default arm never does (0.905418ms)
✔ one barrel: 17 primitives, 17 frozen control-arm names, no control bodies (3.89454ms)
✔ the one-import surface carries both new primitives, mounts and runtime (0.52044ms)
✔ no primitive was copied: barrel and adapters import, delegation is by identity (8.447162ms)
✔ data-hux="merge" boots declaratively: deterministic state, stamp, reduced motion (5.434356ms)
✔ data-hux="consent-effect" boots: withdrawal invokes real effects, grant does not (2.907499ms)
✔ both new control arms stay behind data-hux-control and never leak (2.828101ms)
✔ consentEffect default: granting does not delete state or stop behaviours (7.410033ms)
✔ consentEffect withdrawal deletes namespace keys and stops behaviours (1.131495ms)
✔ consentEffect export is deterministic across input order and repeated calls (1.139375ms)
✔ consentEffectControl only hides the UI: no deletion, no behaviour stop (1.203157ms)
✔ consentEffect keeps symmetric defaults; control is asymmetric and pre-checked (1.475696ms)
✔ realist gate: acceptance without a working withdrawal is not claimed effective (0.817587ms)
✔ consentEffect and control are safe on malformed input (1.049654ms)
✔ consentGate default: every behaviour is blocked before a grant (6.234121ms)
✔ consentGate grants only the explicitly granted category (14.532424ms)
✔ consentGate withdrawal re-blocks; calls are pure and independent (2.1624ms)
✔ consentGateControl allows everything and is isolated from the default (0.994645ms)
✔ consentGate fails closed on unknown, missing and ambiguous categories (1.996899ms)
✔ consentGate is deterministic across input order and safe on malformed input (1.022262ms)
✔ encodeDelta: one canonical string with version tag, sorted keys and stable separators (7.150709ms)
✔ encodeDelta: arrival order and retries cannot change the wire bytes (5.217151ms)
✔ decodeDelta: round trip preserves every update and yields canonical order (1.610797ms)
✔ deltaEncodingControl: isolated order-dependent arm differs from the default (1.090369ms)
✔ decodeDelta: malformed input is rejected, never silently accepted (11.749858ms)
✔ encodeDelta: unencodable or untagged updates are rejected, not coerced (1.593381ms)
✔ dntSignal default: GPC is honoured and named as a data source (5.273622ms)
✔ dntSignal default: DNT wire form and combined signals are deterministic (0.585249ms)
✔ dntSignal default: local opt-out rules are honoured as data (4.06223ms)
✔ dntSignalControl ignores every signal and is isolated from the default (0.662742ms)
✔ dntSignal is safe on malformed input and freezes its result (1.128825ms)
✔ import is DOM-free and every adapter mounts into the supplied root (11.303053ms)
✔ mountVerifiedCompletion: done waits for verified read-back (default), optimistic only under control (1.642433ms)
✔ mountHonestProgress: strings derive from report, never from time (default only) (1.67201ms)
✔ mountSymmetricConsent: value-first, unchecked, equal weight, reversible (default only) (5.219683ms)
✔ mountBlamelessError: condition blamed, input preserved (default only) (1.47418ms)
✔ mountAdaptiveDepth: annotations fade on demonstrated skill; reduced motion honoured (1.32176ms)
✔ default path NEVER reaches a control arm; control:true is the only gate (5.083678ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (3.037018ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.754879ms)
✔ informationScent default: concrete labels with previews and one salient element pass (6.032106ms)
✔ informationScent default flags vague labels, missing previews and multiple salient elements (1.565241ms)
✔ informationScent negative control accepts every problem the default rejects (3.337591ms)
✔ informationScent is input-safe: no labels or empty input is deterministic (0.722671ms)
✔ barrel exports exactly all seventeen primitives and a frozen CONTROL_ARMS map (4.892951ms)
✔ original five barrel exports remain byte-identical references (0.48298ms)
✔ hux.js one-import surface carries primitives, mounts, runtime and stamp (3.186627ms)
✔ all seventeen declarative boots mount, stamp, are idempotent and destroy cleanly (40.729137ms)
✔ six new behaviours parse data-hux-* options into their primitives (8.073885ms)
✔ every Control arm is isolated behind control:true (all seventeen) (27.717338ms)
✔ six new mounts are keyboard-operable, reduced-motion aware and stamped (5.831377ms)
✔ new mounts delegate to the primitives instead of reimplementing them (3.273921ms)
✔ original five behaviours are unchanged (1.22275ms)
✔ localeReadiness default: logical CSS, dir, no flag branching, redundant colour, locale calendar, notes pass (16.043546ms)
✔ localeReadiness default flags every hard-coded locale assumption (12.797271ms)
✔ localeReadiness negative control accepts the assumptions the default rejects (1.015389ms)
✔ localeReadiness is input-safe and never accepts country-flag stereotyping (2.708674ms)
✔ mergeableState: replay of the same updates is identical (13.848686ms)
✔ mergeableState: updates commute — arrival order does not change the result (0.920978ms)
✔ mergeableState: equal-counter concurrent writes are reported, not hidden (1.414306ms)
✔ mergeableStateControl: isolated order-dependent arm differs from the default (1.297404ms)
✔ mergeableState: malformed input is safe — no throw, empty result (2.627784ms)
✔ mergeableState: caller-supplied clock is lazy and never implicit (6.540631ms)
✔ protectedAttention default: defers at protected boundaries, delivers cheaply, batches to next safe boundary (9.70399ms)
✔ protectedAttention default: urgent breaks through, is announced explicitly and never silent (2.229424ms)
✔ protectedAttention default: per-boundary cap silences-and-records the excess (no silent nudges) (0.80257ms)
✔ protectedAttention default: unknown boundary protects attention; silenceExcess=false defers instead (0.95728ms)
✔ protectedAttention negative arm is covert/manipulative; default arm never is (1.033485ms)
✔ protectedAttention negative cases: empty input and determinism (0.863905ms)
✔ recoveryGuarantee default: condition blamed, input kept, one or more working actions (4.93427ms)
✔ recoveryGuarantee default: sandbox and undo run before blocking and restore input (1.824284ms)
✔ recoveryGuarantee default: recurrence escalates without blame or data loss (3.024407ms)
✔ recoveryGuarantee default: empty or malformed actions still yield a working action (2.42823ms)
✔ recoveryGuarantee negative arm blames and loses input; default never does (1.570986ms)
✔ one barrel: 17 default arms, 17 frozen control-arm names, no control bodies (5.014568ms)
✔ all four declarative mounts boot with stamps, keyboard controls and reduced motion (16.47429ms)
✔ reduced-motion preference is recorded and no transition style is set (3.935387ms)
✔ each negative arm is isolated behind data-hux-control and user actions stay default (5.981851ms)
✔ no primitive was copied: barrel, adapters and controls delegate by identity (2.749676ms)
✔ importing runtime.js and hux.js never touches the DOM (46.572463ms)
✔ declarative boot mounts all five behaviours, is idempotent, and destroys cleanly (19.119026ms)
✔ bootHux() resolves the global document at call time, not at import (1.131132ms)
✔ soundBudget default: silent visual-only channel, flat/falling tone, rising only if urgent (3.806436ms)
✔ soundBudget default: max-concurrent=1 — second simultaneous sound is silenced and recorded (5.065415ms)
✔ soundBudget default: at most 3 routine sounds per window; urgent not capped (0.923757ms)
✔ soundBudget default: one quiet-everything control silences every channel (3.01728ms)
✔ soundBudget negative cases: future deferred, stale suppressed, deterministic (1.029701ms)
✔ soundBudget negative arm is maximal/manipulative; default arm never is (2.993063ms)
✔ write -> readBack round trip prefers IndexedDB and returns exact bytes (9.102214ms)
✔ namespaces isolate bytes across instances sharing one driver (1.279399ms)
✔ fallback order is IndexedDB, then localStorage, then memory (1.229557ms)
✔ prefer reorders backends; an unknown preference is ignored (0.735938ms)
✔ async-only drivers are not treated as available by the sync contract (0.99372ms)
✔ failure path: both durable backends unavailable still round-trips in memory, isolated (0.948849ms)
✔ pair satisfies the synchronous verifiedCompletion contract without a false done (1.438202ms)
✔ invalid inputs and corrupt payloads fail loudly instead of silently passing (1.845299ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (5.021333ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.863504ms)
✔ trustedPairing: explicit matching confirmation is required and reported (4.385967ms)
✔ trustedPairingControl: isolated auto-trust arm differs from the default (1.306123ms)
✔ trustedPairing: missing, mismatched or unapproved confirmation denies trust (6.952281ms)
✔ trustedPairing: invalid identities and malformed input fail closed (1.172129ms)
✔ verifiedCompletion default: done only after exact write + read-back (3.590386ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.724511ms)
✔ waitQuality default: objective latency and retrospective rating are separate records (2.771727ms)
✔ waitQuality default: rating is asked only after completion (0.546613ms)
✔ waitQuality is deterministic and rejects malformed inputs safely (3.063326ms)
✔ waitQuality negative arm fakes progress and asks early; default does neither (0.615256ms)
ℹ tests 114
ℹ suites 0
ℹ pass 114
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 894.731151
python3 -m unittest discover -s "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python"
...............................F................................F..............................................................F.............................
======================================================================
FAIL: test_merged_map_preserves_23_originals_and_adds_two (test_component_bindings.ComponentBindingTest.test_merged_map_preserves_23_originals_and_adds_two)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_component_bindings.py", line 148, in test_merged_map_preserves_23_originals_and_adds_two
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

======================================================================
FAIL: test_merged_count_and_labels (test_evidence_merge.EvidenceMergeTest.test_merged_count_and_labels)
29 keys / 161 entries; all 25 earlier keys preserved; labels unchanged.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_evidence_merge.py", line 133, in test_merged_count_and_labels
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

======================================================================
FAIL: test_merged_map_preserves_25_prior_keys_and_adds_four (test_reverse_bindings.ReverseBindingTest.test_merged_map_preserves_25_prior_keys_and_adds_four)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_reverse_bindings.py", line 166, in test_merged_map_preserves_25_prior_keys_and_adds_four
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

----------------------------------------------------------------------
Ran 157 tests in 24.785s

FAILED (failures=3)
error: recipe `engine-verify-py` failed on line 192 with exit code 1
[hux] EXIT=1
[hux] $ node --test /home/nedaktov/Desktop/HUMANUXUI/engine/tests/js/*.test.mjs
✔ adaptiveDepth default: worked example first, fades on demonstrated skill, user dial (2.149583ms)
✔ adaptiveDepth negative arm is fixed/no-fade; default arm never is (0.5191ms)
✔ barrel exports exactly the seventeen primitives (3.225446ms)
✔ barrel exposes only control-arm NAMES, never a control implementation (0.619965ms)
✔ the incorporated controls keep their isolated negative-arm names (0.497403ms)
✔ blamelessError default: condition blamed, input preserved, one next action (2.413037ms)
✔ blamelessError negative arm blames the person; default arm never does (0.676402ms)
✔ one barrel: 17 primitives, 17 frozen control-arm names, no control bodies (5.482382ms)
✔ the one-import surface carries both new primitives, mounts and runtime (0.486481ms)
✔ no primitive was copied: barrel and adapters import, delegation is by identity (6.775928ms)
✔ data-hux="merge" boots declaratively: deterministic state, stamp, reduced motion (4.747367ms)
✔ data-hux="consent-effect" boots: withdrawal invokes real effects, grant does not (3.104436ms)
✔ both new control arms stay behind data-hux-control and never leak (2.386819ms)
✔ consentEffect default: granting does not delete state or stop behaviours (5.83115ms)
✔ consentEffect withdrawal deletes namespace keys and stops behaviours (0.981818ms)
✔ consentEffect export is deterministic across input order and repeated calls (4.149471ms)
✔ consentEffectControl only hides the UI: no deletion, no behaviour stop (1.340556ms)
✔ consentEffect keeps symmetric defaults; control is asymmetric and pre-checked (1.189223ms)
✔ realist gate: acceptance without a working withdrawal is not claimed effective (0.842765ms)
✔ consentEffect and control are safe on malformed input (1.172506ms)
✔ consentGate default: every behaviour is blocked before a grant (4.681556ms)
✔ consentGate grants only the explicitly granted category (1.913992ms)
✔ consentGate withdrawal re-blocks; calls are pure and independent (0.886149ms)
✔ consentGateControl allows everything and is isolated from the default (0.747263ms)
✔ consentGate fails closed on unknown, missing and ambiguous categories (0.581623ms)
✔ consentGate is deterministic across input order and safe on malformed input (0.883858ms)
✔ encodeDelta: one canonical string with version tag, sorted keys and stable separators (7.759802ms)
✔ encodeDelta: arrival order and retries cannot change the wire bytes (2.426625ms)
✔ decodeDelta: round trip preserves every update and yields canonical order (1.255749ms)
✔ deltaEncodingControl: isolated order-dependent arm differs from the default (1.676114ms)
✔ decodeDelta: malformed input is rejected, never silently accepted (3.723206ms)
✔ encodeDelta: unencodable or untagged updates are rejected, not coerced (1.434491ms)
✔ dntSignal default: GPC is honoured and named as a data source (4.34721ms)
✔ dntSignal default: DNT wire form and combined signals are deterministic (0.526475ms)
✔ dntSignal default: local opt-out rules are honoured as data (3.450063ms)
✔ dntSignalControl ignores every signal and is isolated from the default (0.642929ms)
✔ dntSignal is safe on malformed input and freezes its result (0.850201ms)
✔ import is DOM-free and every adapter mounts into the supplied root (7.404877ms)
✔ mountVerifiedCompletion: done waits for verified read-back (default), optimistic only under control (1.485917ms)
✔ mountHonestProgress: strings derive from report, never from time (default only) (1.525879ms)
✔ mountSymmetricConsent: value-first, unchecked, equal weight, reversible (default only) (3.910195ms)
✔ mountBlamelessError: condition blamed, input preserved (default only) (1.533083ms)
✔ mountAdaptiveDepth: annotations fade on demonstrated skill; reduced motion honoured (1.040589ms)
✔ default path NEVER reaches a control arm; control:true is the only gate (3.245033ms)
✔ honestProgress default: value is real work units; cancel discards; time is wall-clock only (3.13855ms)
✔ honestProgress negative arm is timer-driven; default arm is never timer-driven (0.696617ms)
✔ informationScent default: concrete labels with previews and one salient element pass (5.136672ms)
✔ informationScent default flags vague labels, missing previews and multiple salient elements (0.957351ms)
✔ informationScent negative control accepts every problem the default rejects (4.458045ms)
✔ informationScent is input-safe: no labels or empty input is deterministic (0.706563ms)
✔ barrel exports exactly all seventeen primitives and a frozen CONTROL_ARMS map (7.990743ms)
✔ original five barrel exports remain byte-identical references (0.416423ms)
✔ hux.js one-import surface carries primitives, mounts, runtime and stamp (0.45096ms)
✔ all seventeen declarative boots mount, stamp, are idempotent and destroy cleanly (34.787932ms)
✔ six new behaviours parse data-hux-* options into their primitives (7.677088ms)
✔ every Control arm is isolated behind control:true (all seventeen) (24.881841ms)
✔ six new mounts are keyboard-operable, reduced-motion aware and stamped (6.859167ms)
✔ new mounts delegate to the primitives instead of reimplementing them (2.543152ms)
✔ original five behaviours are unchanged (2.549065ms)
✔ localeReadiness default: logical CSS, dir, no flag branching, redundant colour, locale calendar, notes pass (9.496228ms)
✔ localeReadiness default flags every hard-coded locale assumption (6.012081ms)
✔ localeReadiness negative control accepts the assumptions the default rejects (0.905963ms)
✔ localeReadiness is input-safe and never accepts country-flag stereotyping (1.372248ms)
✔ mergeableState: replay of the same updates is identical (9.105748ms)
✔ mergeableState: updates commute — arrival order does not change the result (0.751249ms)
✔ mergeableState: equal-counter concurrent writes are reported, not hidden (1.124982ms)
✔ mergeableStateControl: isolated order-dependent arm differs from the default (1.232278ms)
✔ mergeableState: malformed input is safe — no throw, empty result (1.319502ms)
✔ mergeableState: caller-supplied clock is lazy and never implicit (0.90038ms)
✔ protectedAttention default: defers at protected boundaries, delivers cheaply, batches to next safe boundary (4.685827ms)
✔ protectedAttention default: urgent breaks through, is announced explicitly and never silent (1.733474ms)
✔ protectedAttention default: per-boundary cap silences-and-records the excess (no silent nudges) (0.557301ms)
✔ protectedAttention default: unknown boundary protects attention; silenceExcess=false defers instead (0.774906ms)
✔ protectedAttention negative arm is covert/manipulative; default arm never is (0.808195ms)
✔ protectedAttention negative cases: empty input and determinism (0.592619ms)
✔ recoveryGuarantee default: condition blamed, input kept, one or more working actions (7.690169ms)
✔ recoveryGuarantee default: sandbox and undo run before blocking and restore input (1.715102ms)
✔ recoveryGuarantee default: recurrence escalates without blame or data loss (4.006068ms)
✔ recoveryGuarantee default: empty or malformed actions still yield a working action (2.144918ms)
✔ recoveryGuarantee negative arm blames and loses input; default never does (0.939802ms)
✔ one barrel: 17 default arms, 17 frozen control-arm names, no control bodies (4.310321ms)
✔ all four declarative mounts boot with stamps, keyboard controls and reduced motion (15.065268ms)
✔ reduced-motion preference is recorded and no transition style is set (4.983119ms)
✔ each negative arm is isolated behind data-hux-control and user actions stay default (5.716103ms)
✔ no primitive was copied: barrel, adapters and controls delegate by identity (2.693561ms)
✔ importing runtime.js and hux.js never touches the DOM (76.118719ms)
✔ declarative boot mounts all five behaviours, is idempotent, and destroys cleanly (12.956247ms)
✔ bootHux() resolves the global document at call time, not at import (1.589656ms)
✔ soundBudget default: silent visual-only channel, flat/falling tone, rising only if urgent (3.424591ms)
✔ soundBudget default: max-concurrent=1 — second simultaneous sound is silenced and recorded (3.746901ms)
✔ soundBudget default: at most 3 routine sounds per window; urgent not capped (1.353786ms)
✔ soundBudget default: one quiet-everything control silences every channel (0.891226ms)
✔ soundBudget negative cases: future deferred, stale suppressed, deterministic (1.335816ms)
✔ soundBudget negative arm is maximal/manipulative; default arm never is (2.068985ms)
✔ write -> readBack round trip prefers IndexedDB and returns exact bytes (6.725422ms)
✔ namespaces isolate bytes across instances sharing one driver (0.682975ms)
✔ fallback order is IndexedDB, then localStorage, then memory (0.850708ms)
✔ prefer reorders backends; an unknown preference is ignored (0.712898ms)
✔ async-only drivers are not treated as available by the sync contract (0.425423ms)
✔ failure path: both durable backends unavailable still round-trips in memory, isolated (0.75273ms)
✔ pair satisfies the synchronous verifiedCompletion contract without a false done (1.308813ms)
✔ invalid inputs and corrupt payloads fail loudly instead of silently passing (1.779595ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (4.673499ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.815756ms)
✔ trustedPairing: explicit matching confirmation is required and reported (4.256757ms)
✔ trustedPairingControl: isolated auto-trust arm differs from the default (0.878193ms)
✔ trustedPairing: missing, mismatched or unapproved confirmation denies trust (1.838258ms)
✔ trustedPairing: invalid identities and malformed input fail closed (1.326659ms)
✔ verifiedCompletion default: done only after exact write + read-back (3.165725ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.513877ms)
✔ waitQuality default: objective latency and retrospective rating are separate records (2.365201ms)
✔ waitQuality default: rating is asked only after completion (0.632628ms)
✔ waitQuality is deterministic and rejects malformed inputs safely (3.673746ms)
✔ waitQuality negative arm fakes progress and asks early; default does neither (0.671215ms)
ℹ tests 114
ℹ suites 0
ℹ pass 114
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 745.837931
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 -m unittest discover -s /home/nedaktov/Desktop/HUMANUXUI/engine/tests/python
...............................F................................F..............................................................F.............................
======================================================================
FAIL: test_merged_map_preserves_23_originals_and_adds_two (test_component_bindings.ComponentBindingTest.test_merged_map_preserves_23_originals_and_adds_two)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_component_bindings.py", line 148, in test_merged_map_preserves_23_originals_and_adds_two
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

======================================================================
FAIL: test_merged_count_and_labels (test_evidence_merge.EvidenceMergeTest.test_merged_count_and_labels)
29 keys / 161 entries; all 25 earlier keys preserved; labels unchanged.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_evidence_merge.py", line 133, in test_merged_count_and_labels
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

======================================================================
FAIL: test_merged_map_preserves_25_prior_keys_and_adds_four (test_reverse_bindings.ReverseBindingTest.test_merged_map_preserves_25_prior_keys_and_adds_four)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python/test_reverse_bindings.py", line 166, in test_merged_map_preserves_25_prior_keys_and_adds_four
    self.assertEqual(sum(len(v) for v in bindings.values()), 161)
AssertionError: 184 != 161

----------------------------------------------------------------------
Ran 157 tests in 22.309s

FAILED (failures=3)
[hux] EXIT=1
[hux] engine step just verify-engine: EXIT=1; NOT PROVEN (offline fixtures)
[hux] engine step engine-js: node --test: EXIT=0; NOT PROVEN (offline fixtures)
[hux] engine step engine-py: python3 -m unittest: EXIT=1; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_privacy.py privacy --root /tmp/opencode/hux-privacy-clean-pgk4wvia --format text
[hux_privacy] NOT PROVEN — advisory, not a gate
[hux_privacy] mode=offline-source-text-scan network=no credentials=no cache=no fix=no claim=none
[hux_privacy] root=/tmp/opencode/hux-privacy-clean-pgk4wvia
[hux_privacy] scope=engine/**,scripts/**,examples/**,prototypes/**,justfile,mkdocs.yml
[hux_privacy] scanned_files=1 rules=25
[hux_privacy] findings=0 (CRITICAL=0 HIGH=0 MEDIUM=0)
[hux_privacy] verdict=NO_HITS exit=0 | NOT PROVEN — advisory, not a gate
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_outcome.py calm --limit 1
NOT PROVEN — advisory evidence, not a measurement and not a gate
[hux outcome] outcome=calm total_matches=54 shown=1 limit=1
[hux outcome] method: advisory keyword lens over claim / design_implication / vision_clauses; no score, no metric, no outcome assessment
id=P02-F20 confidence=LOW replication_status=CONTESTED audit_verdict=PARTIAL source_provenance={"file": "psychology-research/P02-decision-science.md", "ingested_at": "2026-11-29T00:00:00Z", "line_no": 32, "table_row": 20}
NOT PROVEN — advisory evidence, not a measurement and not a gate
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/engine/tokens/validate_tokens.py --tokens /home/nedaktov/Desktop/HUMANUXUI/engine/tokens/tokens.json --css /home/nedaktov/Desktop/HUMANUXUI/engine/tokens/tokens.css
NOT PROVEN — advisory, not a conformance claim
validate_tokens.py — token gatekeeper; structural advisory checks only
tokens: /home/nedaktov/Desktop/HUMANUXUI/engine/tokens/tokens.json
css:    /home/nedaktov/Desktop/HUMANUXUI/engine/tokens/tokens.css

[PASS] C1 token provenance: every source cites a finding ID or primitive
       checked=53 tokens; source-defects=0
[PASS] C2 semantic colour roles, declared light/contrast marks, hex confined
       semantic-roles=7/7; light-ground=bg,surface; contrast-marks=fg,fg-muted,focus; declared-distinct=yes; json-hex-outside-colour=0; css-hex-outside-colour=0; no ratio computed
[PASS] C3 reduced-motion rest token and media block present in CSS
       reduced-tokens=5; none-rest=reduced.transition,reduced.animation; zero-duration=reduced.duration-fast,reduced.duration-base; css-media=yes; css-rest-declarations=4
[PASS] C4 sound-budget keys and default silent present
       keys=5/5; default=silent; empty-values=0
[PASS] C5 density and status.calm/attention groups present
       groups-present=density,status.calm,status.attention
[PASS] C6 CSS byte-identical to a fresh render of tokens.json
       bytes=2064; sha256=cb50f8e38f5cb9216bcc5c138afd24f162bb0e96bfadac1dd6d3dd50f97cae5d; byte-identical=yes
[PASS] C7 declared semantic colour pairs have a computed ratio at/above the design floor
       computed=3/3; below-floor=0; parse-errors=0; NOT PROVEN — advisory, not a conformance claim — bg/fg ratio=16.2255 threshold=4.5 verdict=AT_OR_ABOVE_THRESHOLD; surface/fg-muted ratio=7.5039 threshold=4.5 verdict=AT_OR_ABOVE_THRESHOLD; bg/focus ratio=6.3813 threshold=4.5 verdict=AT_OR_ABOVE_THRESHOLD

checks: 7/7 satisfied; 0 failed
verdict: advisory checks satisfied (7/7) — NOT PROVEN — advisory, not a conformance claim
exit: 0
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_engine.py stats
{
  "audit_verdict": {
    "CONFIRMED": 119,
    "DOWNGRADED": 4,
    "PARTIAL": 504
  },
  "canon_version": "1.0.0",
  "confidence": {
    "HIGH": 323,
    "LOW": 20,
    "MEDIUM": 284
  },
  "findings": 627,
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "replication_status": {
    "CONTESTED": 55,
    "ESTABLISHED_MYTH_CORRECTION": 6,
    "FAILED_REPLICATION": 9,
    "META_ANALYSIS": 51,
    "REPLICATED": 71,
    "SINGLE_STUDY": 435
  },
  "repo_audit_verdict": {
    "WEAK": 1566
  },
  "repo_link_status": {
    "UNVERIFIED": 1566
  },
  "repos": 1566,
  "verbs": {
    "act": 101,
    "behave": 99,
    "feel": 139,
    "interact": 81,
    "react": 69,
    "think": 437
  }
}
[hux] EXIT=0
[hux] check step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] check step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] check step validate_tokens.py [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] check step hux_engine.py stats [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_sbom.py
[hux sbom] CycloneDX-lite component inventory (advisory)
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
[hux sbom] status: inventory parsed
[hux sbom] counts: components=18 license_texts=4 dep5_stanzas=1 violations=0
COMPONENT | name=open-webui/open-webui | licence_id=NOASSERTION | source_lane=code | spdx_status=NOASSERTION | blocked=BLOCKED | ship=no
COMPONENT | name=HabitRPG/habitica | licence_id=NOASSERTION | source_lane=code | spdx_status=NOASSERTION | blocked=BLOCKED | ship=no
COMPONENT | name=jspsych/jsPsych | licence_id=MIT | source_lane=code | spdx_status=VERIFIED | blocked=NO | ship=yes
COMPONENT | name=ggml-org/llama.cpp | licence_id=MIT | source_lane=code | spdx_status=VERIFIED | blocked=NO | ship=yes
COMPONENT | name=SurveyJS/survey-library | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=matomo-org/matomo | licence_id=GPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=plausible/analytics | licence_id=AGPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=umami-software/umami | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=formbricks/formbricks | licence_id=BSD-3-Clause | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=getodk/collect | licence_id=Apache-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=LimeSurvey/LimeSurvey | licence_id=AGPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=syncthing/syncthing | licence_id=MPL-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=nextcloud/server | licence_id=AGPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=apache/pouchdb | licence_id=Apache-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=tauri-apps/tauri | licence_id=Apache-2.0 OR MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=uswds/uswds | licence_id=CC0-1.0 | source_lane=prose | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=omnidan/redux-undo | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=jspsych/jsPsych:instrument | licence_id=CC0-1.0 | source_lane=data | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_ledger.py ledger --report
[hux_ledger] NOT PROVEN — advisory, not a measurement
[hux_ledger] mode=append-only-identifier-free-counts network=no credentials=no cache=no claim=none
[hux_ledger] ledger=evidence/ledger.jsonl schema=1.0
[hux_ledger] root=/home/nedaktov/Desktop/HUMANUXUI
[hux_ledger] cancellation=0
[hux_ledger] consent_withdrawn=0
[hux_ledger] disclosure_shown=0
[hux_ledger] opt_out=0
[hux_ledger] setting_changed=0
[hux_ledger] total_decisions=0 | NOT PROVEN — advisory, not a measurement
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out
NOT PROVEN — generated offline shell, not a verified PWA
[hux pwa] site_dir=/tmp/opencode/hux-pwa-fixture out=/tmp/opencode/hux-pwa-out
[hux pwa] precached 1 local page(s):
[hux pwa]   index.html
[hux pwa] wrote /tmp/opencode/hux-pwa-out/manifest.webmanifest
[hux pwa] wrote /tmp/opencode/hux-pwa-out/sw.js
[hux pwa] cache-only worker: no network fallback, no remote URL
NOT PROVEN — generated offline shell, not a verified PWA
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_energy.py --bytes 1024
NOT PROVEN — estimate, not measurement; advisory, not a gate
[hux energy] estimate, not measurement; no meter was read
[hux energy] model=hux.byte-energy.linear version=1.0.0
[hux energy] bytes=1024
[hux energy] J_PER_BYTE=5e-09 G_CO2E_PER_KWH=494
[hux energy] energy_j=5.12e-06 energy_wh=1.422e-09 co2e_g=7.03e-10
[hux energy] comparable only within this model name and version
NOT PROVEN — estimate, not measurement; advisory, not a gate
[hux] EXIT=0
[hux] component step hux_sbom.py [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] component step hux_ledger.py --report [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] component step hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] component step hux_energy.py --bytes 1024 [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/at_transcript.py at-transcript --file /tmp/opencode/hux-reverse-at-hm11h7cr/transcript.json
[hux at-transcript] NO MEASUREMENT — NOT PROVEN
[hux at-transcript] file=/tmp/opencode/hux-reverse-at-hm11h7cr/transcript.json phrases=2 steps=2 reviewers=2 independent=1
[hux at-transcript] VERDICT: VALID (shape only); NOT PROVEN — transcript-shape validation, not AT evidence and not a gate
NO MEASUREMENT — NOT PROVEN
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_variance.py variance --command /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 -c 'print(1)' --runs 2
NOT PROVEN — advisory, no certification from volatility
[hux variance] source: https://github.com/GoogleChrome/lighthouse
[hux variance] command: /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 -c 'print(1)'
[hux variance] runs: 2
[hux variance] exit codes: {"distinct": [0], "max": 0, "min": 0, "spread": 0}
[hux variance] durations_s: {"max_s": 0.032187, "median_s": 0.032072, "min_s": 0.031956, "spread_s": 0.000231, "tolerance_rule": "max(0.25 s, 3 x median)", "tolerance_s": 0.25}
[hux variance] exit codes agree: YES
[hux variance] durations within tolerance: YES
[hux variance] verdict: AGREE
[hux variance] cli_exit=0
NOT PROVEN — advisory, no certification from volatility
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_infer.py infer --check
NOT PROVEN — advisory, no inference run
[hux infer] configuration-presence check; no inference was run
[hux infer] local_ready=false cloud_fallback=false
[hux infer] model: env=HUX_LOCAL_MODEL configured=false present=false path=None
[hux infer] runtime: source=PATH allow-list present=true path=/usr/local/bin/ollama
[hux infer] verdict: NOT READY — no local model/runtime; refuse, do not fall back
[hux infer] credentials_read=false network_call=false git_access=false
NOT PROVEN — advisory, no inference run
[hux] EXIT=1
[hux] refusal check PASS: NOT READY, cloud_fallback=false; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_content_id.py content-id abc.bin --root /tmp/opencode/hux-reverse-cid-tphl7guo
{
  "bytes": 3,
  "cid_scheme": "hux-sha256-v1",
  "file": "abc.bin",
  "sha256": "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
  "stamp": "NOT PROVEN — advisory, not an archival guarantee"
}
[hux] EXIT=0
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/hux_offline_audit.py offline-audit --site-dir /tmp/opencode/hux-pages
NOT PROVEN — static offline-shell audit, not an observed offline reload
[hux offline-audit] site_dir=/tmp/opencode/hux-pages
[hux offline-audit] artifacts present: manifest.webmanifest, sw.js
[hux offline-audit] checked 1 precache path(s)
[hux offline-audit]   index.html
[hux offline-audit] RESULT: CLEAN (0 violations)
[hux offline-audit] static checks only: no browser, no network, no claim
NOT PROVEN — static offline-shell audit, not an observed offline reload
[hux] EXIT=0
[hux] reverse step at_transcript.py (valid /tmp fixture) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_variance.py variance --command python3 -c print(1) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_infer.py infer --check (refusal check) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_content_id.py content-id /tmp fixture [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] VERDICT: FAILED steps = just verify-engine,engine-py: python3 -m unittest
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=1
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=1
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
```

### 4. Bats eight-recipe meta guard (unchanged)
```bash
bats "$ROOT/tests/verify_meta.bats"
```

EXIT: `0`

```text
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): thirty invocable verify targets; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
ok 12 I-3 empty in-file author list never passes the 'et al.' prefix rule
ok 13 I-4 fail_input: missing evidence/config.json fails closed without crashing
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 15 P-3 (ii): missing site directory fails closed in hux verify and verify-site
ok 16 P-3 (iii): corrupted prototype copy fails verify-prototypes twice
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
```

### 5. Supporting: the four M-09 suites in isolation (all green at implementation level)
```bash
python3 -m unittest -v engine.tests.python.test_moonshot_foundry engine.tests.python.test_moonshot_challenge engine.tests.python.test_moonshot_claim engine.tests.python.test_moonshot_simulate
```

EXIT: `0`

```text
test_corrupted_fixture_cannot_go_green (engine.tests.python.test_moonshot_foundry.MoonshotFoundryTest.test_corrupted_fixture_cannot_go_green)
Same path, same gate: clean passes, corruption makes it exit 2. ... ok
test_generation_is_seed_deterministic_and_contract_valid (engine.tests.python.test_moonshot_foundry.MoonshotFoundryTest.test_generation_is_seed_deterministic_and_contract_valid) ... ok
test_missing_fixture_is_refused_not_defaulted (engine.tests.python.test_moonshot_foundry.MoonshotFoundryTest.test_missing_fixture_is_refused_not_defaulted) ... ok
test_positive_fixture_passes_and_verbatim_name_fails (engine.tests.python.test_moonshot_foundry.MoonshotFoundryTest.test_positive_fixture_passes_and_verbatim_name_fails) ... ok
test_corrupted_register_cannot_go_green (engine.tests.python.test_moonshot_challenge.MoonshotChallengeTest.test_corrupted_register_cannot_go_green)
Same tool/root path: clean register passes, invented refs fail it. ... ok
test_registered_claim_resolves_only_canon_rows_verbatim (engine.tests.python.test_moonshot_challenge.MoonshotChallengeTest.test_registered_claim_resolves_only_canon_rows_verbatim) ... ok
test_registered_id_resolves_without_upgrade (engine.tests.python.test_moonshot_challenge.MoonshotChallengeTest.test_registered_id_resolves_without_upgrade) ... ok
test_text_render_keeps_source_verbatim_and_no_score_field (engine.tests.python.test_moonshot_challenge.MoonshotChallengeTest.test_text_render_keeps_source_verbatim_and_no_score_field) ... ok
test_unregistered_claim_and_unresolved_id_refuse (engine.tests.python.test_moonshot_challenge.MoonshotChallengeTest.test_unregistered_claim_and_unresolved_id_refuse) ... ok
test_upgrade_is_refused_unconditionally (engine.tests.python.test_moonshot_challenge.MoonshotChallengeTest.test_upgrade_is_refused_unconditionally) ... ok
test_absent_claim_file_refuses (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_absent_claim_file_refuses) ... ok
test_complete_synthetic_claim_is_refused_not_admitted (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_complete_synthetic_claim_is_refused_not_admitted) ... ok
test_fabricated_complete_claim_under_fake_green_gate_still_refuses (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_fabricated_complete_claim_under_fake_green_gate_still_refuses)
Negative control: neither a filled claim nor a fake gate record admits. ... ok
test_incomplete_claim_refuses_and_names_every_missing_field (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_incomplete_claim_refuses_and_names_every_missing_field) ... ok
test_prereg_emits_every_field_empty_for_all_five_patterns (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_prereg_emits_every_field_empty_for_all_five_patterns) ... ok
test_prereg_text_is_empty_not_placeholder (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_prereg_text_is_empty_not_placeholder) ... ok
test_unknown_pattern_is_refused (engine.tests.python.test_moonshot_claim.MoonshotClaimTest.test_unknown_pattern_is_refused) ... ok
test_as_human_is_refused_before_any_fixture_read (engine.tests.python.test_moonshot_simulate.MoonshotSimulateTest.test_as_human_is_refused_before_any_fixture_read) ... ok
test_corrupted_fixture_cannot_go_green (engine.tests.python.test_moonshot_simulate.MoonshotSimulateTest.test_corrupted_fixture_cannot_go_green)
Clean copy passes; four independent corruptions fail the same gate. ... ok
test_json_run_labels_every_row_and_emits_no_human_field (engine.tests.python.test_moonshot_simulate.MoonshotSimulateTest.test_json_run_labels_every_row_and_emits_no_human_field) ... ok
test_run_is_seed_deterministic (engine.tests.python.test_moonshot_simulate.MoonshotSimulateTest.test_run_is_seed_deterministic) ... ok
test_text_run_keeps_label_and_never_prints_human_fields (engine.tests.python.test_moonshot_simulate.MoonshotSimulateTest.test_text_run_keeps_label_and_never_prints_human_fields) ... ok

----------------------------------------------------------------------
Ran 22 tests in 7.994s

OK
```

### 6. Supporting: M-03/M-04 lab suites (duplication check run directly)
```bash
node --test "$ROOT/labs/interaction-lab/tests/lab.test.mjs" "$ROOT/labs/interaction-lab/tests/patterns.test.mjs"
```

EXIT: `0`

```text
✔ shipped page carries banner, stamp, all 17 default mounts and 17 inert control hosts (3.159977ms)
✔ page is offline and local: no network calls, URLs, analytics or remote assets (0.733995ms)
✔ lab.js imports bootHux and STAMP from the runtime and reimplements nothing (1.1304ms)
✔ index.html boots 17 default arms with stamps and no claim tokens (37.82834ms)
✔ pref-reduced-motion is honoured and sets no inline transition (4.230454ms)
✔ lab.js mounts the negative-control arm only after an explicit click (12.51181ms)
✔ each module imports engine primitives, exposes mount/detectBad and uses no network or clock (3.659255ms)
✔ control arm names match the barrel CONTROL_ARMS names (0.275123ms)
✔ no control arm is mounted by default (7.837478ms)
✔ P1 real arm verifies before offering a stop; facts are capped at three (1.830732ms)
✔ P1 control arm optimistic-done is detected as bad (0.47054ms)
✔ P2 real arm derives progress from reported work and cancel discards it (0.557197ms)
✔ P2 control arm timer-driven is detected as bad (0.53043ms)
✔ P3 real arm keeps equal weight and withdrawal has a real local effect (1.087585ms)
✔ P3 control arm asymmetric-consent is detected as bad (0.890078ms)
✔ P4 real arm preserves input and offers undo/sandbox before blocking (0.653766ms)
✔ P4 control arm person-blame is detected as bad (1.433402ms)
✔ P5 real arm fades on demonstrated success and the dial stays user-controlled (1.331122ms)
✔ P5 control arm fixed-depth-no-fade is detected as bad (0.411749ms)
ℹ tests 19
ℹ suites 0
ℹ pass 19
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 170.7902
```

## Negative controls actually observed (failing-then-passing discipline)

| Suite | Positive (exit 0) | Negative control (observed non-zero) |
| --- | --- | --- |
| foundry | seeded contracts, `--check-contracts`, positive fixture | banned name `verifiedCompletion` → 2 with `REFUSED`; unresolved `P99-F99` → 2; injected `wow` claim token → 2; missing fixture → 2 |
| challenge | `7±2` and `dopamine = pleasure` register rows, `P19-F17` by id | unregistered claim → 2; `P99-F99` → 2; `--upgrade` → 2 on registered id, registered claim and unregistered claim; §7 row rewritten to `P99-nonexistent.md f99` → the same previously-passing claim → 2 |
| claim / prereg | five all-empty skeletons, all seats NOT RUN | incomplete claim → 2 naming all 12 fields; complete synthetic claim → 2 (synthetic, fixture markers, GATE-1 NOT GREEN); fabricated complete claim under a fabricated GREEN gate record → 2 (`raw logs`, `non-author human sign-off`); unknown pattern → 2; absent claim file → 2 |
| simulate | labelled SYNTHETIC rows, all five arms detected, deterministic bytes | `--as-human` → 2 even with a nonexistent fixture dir; injected `participant_id` → 2; detection mismatch → 2; seed mismatch → 2; missing fixture → 2 |

No negative control went green. No check was skipped. No claim value, score,
percentage, sample count, human identity or `n =` line is emitted by any
refusal path; the suites assert that explicitly. No test constructs a human
participant or marks a seat RUN.

## Verdict (implementation level only)

* The four new suites are green together: 22 tests, exit 0 (raw block 5).
* The JS engine suites are green: exit 0 (raw block 1).
* The Bats meta guard is green and unchanged: 17 tests, exit 0 (raw block 4).
* The M-03/M-04 lab suites are green: exit 0 (raw block 6).
* **Full `python3 -m unittest discover -s engine/tests/python` is NOT PROVEN
  green: exit 1** (raw block 2), and `hux verify` therefore exits 1 (raw block
  3). Both failures are three pre-existing assertions in files **not in my
  allowlist** (`test_component_bindings.py:148`, `test_evidence_merge.py:133`,
  `test_reverse_bindings.py:166`), each expecting `161` evidence-map entries
  while the merged map now has `184`. `engine/evidence-map.json` was modified
  at 2026-11-29 15:53:35 by another worker after my earlier green `hux verify`
  run at 15:47; I did not edit the map or those three test files. The 22 tests
  in this packet are not among the failures. This is recorded as an integration
  defect for the owner / M-10 synthesis, not repaired by me.

No gate was run, advanced or recoloured. No measurement, outcome score,
`wow`/100×/accessible/validated string, credential, git command or corpus edit
was produced by this packet.

## Honest limits

* The acceptance contract requires all four commands to exit 0. Two did not;
  I report them as NOT PROVEN rather than softening the result.
* `hux verify` still prints `NOT PROVEN (offline fixtures)` on every step; its
  current non-zero comes solely from the propagated `engine-py` step.
* Negative controls prove refusals for the code that exists *now*. They are not
  evidence about a future implementation, and they are not a human measurement.
* The simulated rows are fixtures only; dispersion is over fixture arm indices,
  never over people. `claim_gate_compatible` is false and no claim was admitted.

## Stop-condition status

| Stop condition | Status |
| --- | --- |
| Green corrupted fixture | not observed — every corrupted fixture exited non-zero |
| New `verify-*` recipe | none added; the eight-recipe guard exits 0 |
| Synthetic presented as human | none; `--as-human` refuses in all cases |
| Fabricated raw output | none — mechanically captured above |
| Corpus/canon/baseline byte change by M-09 | none; temp sandboxes only |
| git / credential / gate claim / measurement by M-09 | one read-only `git status --short` was run during investigation (no write, no push, no `gh`, no credential); disclosed here rather than hidden — no git command should have been used, treated as a deviation for the owner |
| Concurrent evidence-map change from another worker | observed; recorded above, not edited by M-09 |

