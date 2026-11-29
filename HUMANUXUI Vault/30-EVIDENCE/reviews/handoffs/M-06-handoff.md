<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-06-20261129 -->

# M-06 handoff — evidence bindings for the new patterns with verified canon IDs

> **Agent ID:** CODE AGENT M-06 (*verbatim binding implementer*, CW-2). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-06.
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or claimed.

---

## 1. Deliverables (named files only)

- `engine/evidence-bindings/moonshot-patterns.json` — advisory bindings for the five patterns. `version: 0.1.0`, `label`/`stamp`: `NOT PROVEN — advisory evidence, not a gate`, a `sources` field naming the canon file, the build plan and all five pattern docs, a `patterns` index (p1…p5 → fixed primitive, cited IDs, control arm, prototype stamp) and `bindings` keyed **only** by the five fixed ENGINE-BUILD-PLAN §1.1 primitive names (`verifiedCompletion`, `honestProgress`, `symmetricConsent`, `blamelessError`, `adaptiveDepth`). 23 cited IDs, all resolving; 23/23 canon field sets copied programmatically field-for-field.
- `engine/evidence-bindings/moonshot-patterns.json.license` — `CC0-1.0` sidecar matching the existing binding convention.
- `tools/fixtures/evidence/drift-binding.json` — negative control: a byte-copy of `engine/evidence-map.json` with **exactly one** canon field drifted (`bindings.verifiedCompletion[0].confidence` `HIGH` → `LOW`) plus descriptive `Trace`/`negative_control` metadata. It must be rejected by the same fail-closed validator.
- `engine/tests/python/test_moonshot_bindings.py` — 7 stdlib `unittest` checks: every cited ID resolves and verbatim fields match canon; no new primitive keys / no status promotion; five patterns indexed with sources and stamp; `role`/`note` free of forbidden tokens; real map still validates; drift fixture rejected; drift fixture differs by exactly one field.
- This handoff.

**Not touched:** `engine/evidence-map.json` (left byte-identical for M-10 to merge), canon/corpus/baseline/provenance, any other packet's file, gate record, justfile, credential, lockfile. No git/gh, no network, no measurement, no claim.

### Programmatic copy — generator output (raw)

Fields were copied by a script reading `canon/data/findings.jsonl` with `json.loads`, not typed by hand. The script refused to write on any unresolved ID; none occurred.

```
$ python3 /tmp/opencode/m06_generate.py
TRACE: HUX-BUILD-M-06-20261129
resolved IDs: 23 across 5 patterns
unresolved IDs: 0
binding keys: verifiedCompletion, honestProgress, symmetricConsent, blamelessError, adaptiveDepth
LOW/DOWNGRADED labels flagged (not promoted): none in cited set
wrote: engine/evidence-bindings/moonshot-patterns.json
wrote: engine/evidence-bindings/moonshot-patterns.json.license
wrote: tools/fixtures/evidence/drift-binding.json (drift HIGH -> LOW)
```

### Pattern → primitive → cited IDs (read from each pattern doc §2, cross-checked against §M-04)

| Pattern | Primitive key | Cited IDs |
| --- | --- | --- |
| p1 calm-completion | `verifiedCompletion` | P03-F22, P19-F06, P24-F05, P21-F07, P18-F05 |
| p2 honest-wait | `honestProgress` | P19-F17, P19-F13, P19-F24, P19-F07, P15-F04 |
| p3 consent-symmetry | `symmetricConsent` | P07-F22, P17-F13, P02-F07, P07-F12, P25-F01, P04-F25 |
| p4 blameless-error-recovery | `blamelessError` | P18-F01, P18-F06, P18-F16, P18-F07 |
| p5 competence-adaptive-depth-dial | `adaptiveDepth` | P09-F11, P09-F14, P01-F23 |

No new primitive key was introduced: each pattern is an implementation composition of existing primitives, so no §1.1-equivalent seed list and no five-step Architect amendment is required by this packet. No `DOWNGRADED`/`LOW` label appears in the cited set; the generator flags rather than promotes any such label if one is cited later.

## 2. Exact acceptance commands — raw output + EXIT

All three commands were run on 2026-11-29 from `ROOT`, foreground, offline, with the session-default Python. Raw stdout/stderr is pasted verbatim below.

### Command 1 — real map must pass (exit 0)

```
$ python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/engine/evidence-map.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
NOT PROVEN — advisory evidence, not a gate
NOTE: binding-file drift cross-check: ENFORCED against 7 files (95 source entries, 0 drift finding(s))
NOTE: rule-ID cross-check: ENFORCED against /home/nedaktov/Desktop/HUMANUXUI/engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
version: 0.1.0
label: NOT PROVEN — advisory evidence, not a gate
bindings: 29
finding references checked: 256
rule-ID keys checked: 12
binding files cross-checked: attention-sound.json, wait-recovery.json, wayfinding-locale.json, consent-effect.json, mergeable-state.json, consent-gate-dnt.json, delta-pairing.json
source entries cross-checked: 95
consolidated primitive keys: consentEffect, consentGate, dntSignal, encodeDelta, informationScent, localeReadiness, mergeableState, protectedAttention, recoveryGuarantee, soundBudget, trustedPairing, waitQuality
section 1.1 seeds resolved: 39
verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance
NOT PROVEN — advisory evidence, not a gate
EXIT=0
```

### Command 2 — drifted fixture must be rejected (non-zero)

```
$ python3 "$ROOT/engine/validate_evidence_map.py" --map "$ROOT/tools/fixtures/evidence/drift-binding.json" --findings "$ROOT/canon/data/findings.jsonl" --rules "$ROOT/engine/python/hux_engine/rules.json"
ERROR: binding['verifiedCompletion'][0]: confidence not verbatim from canon (entry='LOW', canon='HIGH')
E-06 FAIL: 1 error(s); evidence map NOT ACCEPTED. NOT PROVEN — advisory evidence, not a gate
NOT PROVEN — advisory evidence, not a gate
NOTE: binding-file drift cross-check: ENFORCED against 7 files (95 source entries, 0 drift finding(s))
NOTE: rule-ID cross-check: ENFORCED against /home/nedaktov/Desktop/HUMANUXUI/engine/python/hux_engine/rules.json (12 rule IDs)
EXIT=1
```

The single error is the deliberately drifted field. The seven cross-checked source files and all 39 section 1.1 seeds remain intact; the negative control fails for the intended reason only.

### Command 3 — stamp present in the binding

```
$ grep -F 'NOT PROVEN' "$ROOT/engine/evidence-bindings/moonshot-patterns.json"
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "stamp": "NOT PROVEN — advisory evidence, not a gate",
EXIT=0
```

### Supporting check — new regression suite (not an extra acceptance command)

```
$ python3 -m unittest engine.tests.python.test_moonshot_bindings -v
test_drift_fixture_drifts_exactly_one_canon_field (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_drift_fixture_drifts_exactly_one_canon_field) ... ok
test_drift_fixture_is_rejected_by_validator (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_drift_fixture_is_rejected_by_validator) ... ok
test_every_cited_id_resolves_and_verbatim_fields_match_canon (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_every_cited_id_resolves_and_verbatim_fields_match_canon) ... ok
test_five_patterns_indexed_with_sources_and_stamp (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_five_patterns_indexed_with_sources_and_stamp) ... ok
test_no_new_primitive_keys_or_status_promotion (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_no_new_primitive_keys_or_status_promotion) ... ok
test_real_map_still_validates (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_real_map_still_validates) ... ok
test_role_and_note_carry_no_forbidden_claim_tokens (engine.tests.python.test_moonshot_bindings.MoonshotBindingsTest.test_role_and_note_carry_no_forbidden_claim_tokens) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.155s

OK
EXIT=0
```

Full Python discovery (as M-09 will run it) was also run and stayed green: `Ran 135 tests in 14.429s / OK / EXIT=0`.

## 3. Verdict (implementation level only)

**Tested and observed:** all 23 cited finding IDs resolve in canon; `confidence`, `replication_status`, `audit_verdict` and `source_provenance` match canon field-for-field for all 23 entries; the real evidence map still validates with exit 0; the drifted fixture exits 1 on exactly the one drifted field; the stamp is present in the binding; the seven new unit checks pass and the full Python discovery suite stays green. No new primitive key and no Architect amendment was needed.

**Not observed and not claimed:** no pattern was executed as a product, no participant or seat was involved, no outcome/effect/score/"wow"/100×/accessibility/conformance was measured or asserted, no gate was run or greened, and no finding label was promoted. AS-1/AS-2/AS-3 have not returned; AI self-report is not certification. **NOT PROVEN — advisory evidence, not a gate.**

## 4. Honest limits

- The bindings are advisory evidence for later measurement, not design rules or outcomes. A `PARTIAL`/`SINGLE_STUDY`/`CONFIRMED` canon label is copied as-is and is not upgraded here.
- `bindings` keys stay within the five fixed §1.1 primitive names so no seed list or amendment is invented; the `patterns` index is descriptive metadata only. M-10 owns merging this file into `engine/evidence-map.json`; this packet deliberately left that file byte-identical.
- The validator's rule-ID and seed checks enforce the existing map contract; they say nothing about a pattern's effect. A green validator run is not a validation of any interaction concept.
- The generator script lives in `/tmp/opencode/` and is not a deliverable; the produced JSON is the artefact. Re-running it would rewrite the same allowlisted files deterministically from canon.

## 5. Stop-condition status

| Stop trigger | Status |
| --- | --- |
| Invented / unresolved finding ID | Not triggered — all 23 IDs resolved before writing; generator refuses on any miss. |
| Field drift from canon | Not triggered in the binding — 23/23 verbatim field sets match; the only drift is the labelled negative control, which is rejected. |
| Promoted verdict / status upgrade | Not triggered — four canon fields copied programmatically; no `DOWNGRADED`/`LOW` label in the cited set and no promotion logic. |
| Forbidden claim token in `role`/`note` | Not triggered — unit test asserts none of `validated`/`certified`/`wow`. |
| New primitive key without Architect amendment | Not triggered — only the five fixed §1.1 primitive names used. |
| Corpus/canon/baseline byte change | Not triggered — canon opened read-only; `engine/evidence-map.json` untouched. |
| Credential or git/gh use | Not triggered — none executed. |
| Measurement while GATE-1 NOT GREEN | Not triggered — no measurement performed. |
| Two workers needing the same file | Watched — M-06 wrote only its five named files; M-10 has not run. |

*End of M-06-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate. Gates unchanged.*
