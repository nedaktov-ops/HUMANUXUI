<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Reviewer — HUMANUXUI Platform Enhancement, Fleets 2 and 3 (FINAL)

**Reviewer:** TestingRealityChecker (integration/reality-check role)
**Date:** 2026-11-29
**ROOT:** `/home/nedaktov/Desktop/HUMANUXUI`
**Scope reviewed:** Fleet 2 (steps 5–8: new primitives, no-egress verifier, outcome lens, token validator) and Fleet 3 (step 9: tests + integration). Fleet 1 was reviewed separately.
**Report label:** `NOT PROVEN — advisory evidence, not a gate` throughout.

## Verdict

**CERTIFIED — implementation only.**

This is a certification of the *built code, tests, and integration mechanics* against the enhancement plan's stated acceptance commands. It is **not** user validation, not a product/outcome claim, and it does not advance any gate. Default-to-NEEDS-WORK was applied; the enumerated checks below all produced passing raw output, which is the overwhelming evidence required to certify implementation. Two non-blocking observations are recorded in §Defects/Notes; neither fails implementation.

**GATE-1 NOT GREEN / GATE-2 blocked (0/6) — unchanged.** No "wow", "validated", "accessible", "certified" badge, or 100× claim was advanced.

---

## 1. Mandated commands — raw outputs (all run in ROOT)

All commands were executed and their full output read. Exit codes are the observed ones.

| # | Command | Expected | Observed | Exit |
|---|---------|----------|----------|------|
| 1 | `node --test engine/tests/js/*.test.mjs` | 68/68 | `tests 68 / pass 68 / fail 0 / skipped 0` | 0 |
| 2 | `PYTHONPATH=engine/python python3 -m unittest discover -s engine/tests/python -v` | 30 OK | `Ran 30 tests ... OK` | 0 |
| 3 | `python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json` | 23 bindings, 194 refs | `bindings: 23`, `finding references checked: 194`, `rule-ID keys checked: 12`, `0 drift` | 0 |
| 4 | `python3 scripts/hux_engine.py stats` | frozen stats | `findings 627`, `repos 1566`, `audit_verdict CONFIRMED 119 / DOWNGRADED 4 / PARTIAL 504`, `label NOT PROVEN` | 0 |
| 5 | `python3 scripts/hux_outcome.py calm --limit 1` | advisory, no score | `outcome=calm total_matches=54 shown=1`, `no score, no metric, no outcome assessment`, `id=P02-F20 ... CONTESTED/PARTIAL` | 0 |
| 6 | `python3 engine/tokens/validate_tokens.py --tokens engine/tokens/tokens.json --css engine/tokens/tokens.css` | 6/6 | `checks: 6/6 satisfied; 0 failed`, `css byte-identical=yes sha256=cb50f8e3...` | 0 |
| 7 | `python3 scripts/hux_privacy.py --root /tmp/opencode/hux_privacy_test/negative` | clean exit 0 | **exit 2 (invocation mismatch — see Defects/Notes D1)**; corrected form `... privacy --root ...` → `findings=0 verdict=NO_HITS exit=0` | 2 / 0* |
| 8 | `python3 scripts/hux.py verify` | exit 0 | `VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)` | 0 |
| 9 | `bats tests/verify_meta.bats` | 17 ok | `1..17`, `ok 1` … `ok 17` | 0 |
| 10 | `reuse lint` | exit 0 | `Bad licenses: 0`, `Files with license information: 358/358`, REUSE 3.3 compliant | 0 |
| 11 | manifest + provenance | 78 + PROVEN | `manifest: lines=78 expect=78`; `PROVENANCE: PROVEN - before and after are byte-identical (empty diff)` | 0 |

\* The literal task command for #7 is missing the tool's required `privacy` subcommand. With the documented subcommand the tool is clean. See D1.

### Command 8 (`hux.py verify`) step-by-step exit propagation (all 0)

```
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0        (3/3 prototypes pass; 0 fail)
[hux] step just verify-engine: EXIT=0
[hux] step engine-js: node --test: EXIT=0     (68/68)
[hux] step engine-py: python3 -m unittest: EXIT=0  (30 OK)
[hux] step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0  (findings=0)
[hux] step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0
[hux] step validate_tokens.py [NOT PROVEN]: EXIT=0
[hux] step hux_engine.py stats [NOT PROVEN]: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
```

### Command 11 provenance detail

```
manifest: lines=78 expect=78                       (exit 0)
provenance_check: diff -u .../before.sha256 .../after.sha256
before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).   (exit 0)
```
A fresh corpus manifest vs the *stale* `/tmp/hux-corpus-after.sha256` (dated 03:15) differs; see D2.

---

## 2. CHECK items — verification with evidence

**Eleven primitives exported and controls isolated — PASS.**
`engine/js/index.js` exports exactly: `verifiedCompletion, honestProgress, symmetricConsent, blamelessError, adaptiveDepth, protectedAttention, soundBudget, waitQuality, recoveryGuarantee, informationScent, localeReadiness` (11). `CONTROL_ARMS` is `Object.freeze(...)` and holds **names only**; control implementations are deliberately not re-exported from the default path. Tests confirm `barrel exports exactly the eleven primitives`, `barrel exposes only control-arm NAMES, never a control implementation`, and `every Control arm is isolated behind control:true (all eleven)`. `package.json`: `"dependencies": {}`, `"devDependencies": {}`, `"sideEffects": false`.

**DOM-free at import — PASS.** Tests `import is DOM-free and every adapter mounts into the supplied root`, `importing runtime.js and hux.js never touches the DOM`, and `bootHux() resolves the global document at call time, not at import`. Independent grep of `index.js`, `runtime.js`, `hux.js`, `primitives/*.js` for module-level `document|window|globalThis|navigator|localStorage|fetch|WebSocket` returned no matches; DOM use is confined to `adapters/dom.js` and resolved at call time.

**No network / CDN / analytics in engine/js — PASS.** Running `hux_privacy.py privacy --root . --format json` over the real tree produced 41 findings total (only in research-tooling scripts such as `linkcheck.py`, `live_audit_36.py`, `resolve_live.py`), with **`engine/js findings: 0`** and **`all engine/ findings: 0`**.

**Evidence bindings verbatim and no label upgrade — PASS.** Validator reported `verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance`, `binding-file drift cross-check: ENFORCED against 3 files (64 source entries, 0 drift finding(s))`, `rule-ID cross-check: ENFORCED ... (12 rule IDs)`. Python tests cover `test_forbidden_claim_token_in_a_binding_is_rejected`, `test_unknown_rule_binding_rejected_against_rules_json`, `test_unresolved_finding_id_is_rejected`, `test_every_source_entry_is_verbatim_in_merged_map`, `test_map_side_drift_is_rejected`, `test_source_side_drift_is_rejected`, `test_merged_count_and_labels` (23 keys / 130 entries; 17 originals preserved; labels unchanged). All three binding JSON files carry `NOT PROVEN` labels (`attention-sound.json`, `wait-recovery.json`, `wayfinding-locale.json`); no label was upgraded.

**No "wow"/validated/accessible positive claim — PASS.** An adversarial grep across `engine/js`, `engine/python`, `scripts`, tests, evidence map/bindings, all new handoffs and the 40-OPERATIONS enhancements found no affirmative claim. Every `wow|validated|accessible|certified|100×` hit was a negation, a prohibition, or a gatekeeping rule (e.g. `no "wow"/validated/accessible claim`, `not a validated outcome`, `do not present them as validated laws`, `no claim that PARTIAL/SINGLE_STUDY findings are validated rules`). The enhancement plan's rules re-forbid these claims.

**Gates unchanged — PASS.** `justfile` `verify:` recipe is byte-for-byte unchanged: `verify: verify-structure verify-compare verify-controls verify-meta`. The justfile diff appends four advisory recipes (`verify-privacy`, `verify-outcome`, `verify-tokens`, `verify-canon`) with fail-closed guards and an explicit comment that none is a dependency of the offline aggregate; no skip/bypass/relax/force switch was introduced. `tests/verify_meta.bats` updated `eight` → `twelve` invocable targets (additive, consistent). `hux.py` still exposes exactly four subcommands (`doctor, verify, build, status`) with no bypass switch (bats ok 14). Governance truth intact: GATE-1 NOT GREEN / GATE-2 blocked (0/6).

**All handoffs exist — PASS.** `N-01..N-06`, `I-01..I-03`, and `U-01..U-04` all present under `HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/` (also `C-*`, `E-*` from Fleet 1). U-handoffs range 65–216 lines each (420 lines total), i.e. substantive, not empty.

**Fleet 3 new invocable targets — PASS.** `just verify-outcome`, `just verify-tokens`, `just verify-canon` each exit 0. `HUX_PRIVACY_ROOT=/tmp/opencode/hux_privacy_test/negative just verify-privacy` exits 0 (`findings=0`); with the root unset it fails closed (`HUX-GATE-PRIVACY: HUX_PRIVACY_ROOT is empty; privacy check is fail-closed`, exit 1). No relaxation path.

---

## 3. Defects / Notes (non-blocking for implementation certification)

- **D1 — Invocation-spec mismatch (LOW, documentation/spec, not product).** The task's literal CMD7 `python3 scripts/hux_privacy.py --root <fixture>` exits 2 because `hux_privacy.py` defines a required `privacy` subcommand (`prog="hux"`, usage `hux privacy [--root ROOT]`). The tool is internally consistent: its own docstring, the `hux.py verify` internal call, and the `just verify-privacy` recipe all use `hux_privacy.py privacy --root ...`, which exits 0 with zero findings. Recommendation: correct the acceptance-command text to include the `privacy` subcommand (the `hux.py` CLI itself has no `privacy` subcommand — `hux privacy` in the plan is phrasing, not a shipped subcommand). Implementation is not defective.
- **D2 — Stale `/tmp` provenance baseline (INFORMATIONAL, not Fleet 2/3).** A freshly generated 78-line corpus manifest differs from `/tmp/hux-corpus-after.sha256` (dated 03:15) due to committed corpus renames (`psy-01.md`→`P01-cognitive-architecture.md`, `12-neurodiversity.md`→`P12-neurodiversity.md`, `p16-...`→`P16-...`, etc.) and content edits in six files. `git status` of `research/`, `psychology-research/`, `future-stack/` is clean — these are committed, not part of Fleet 2/3's uncommitted diff. The project's own provenance check (default before/after fixtures) passes with an empty diff, and the fresh manifest still yields the required 78 lines. Recommendation: if a live provenance assertion is desired, regenerate the before/after fixtures from the current HEAD rather than relying on the 03:15 files; do not treat the stale diff as a Fleet 2/3 regression.

No critical or medium implementation defects were found. No gate, claim, or corpus-integrity regression attributable to Fleets 2/3 was found.

---

## 4. Scope note (explicit)

This CERTIFIED verdict covers **implementation only**, as verified by the raw command outputs above: code exists, is import-safe, isolated, offline, and its runnable acceptance commands pass with the expected counts. It is **not** a certification of user outcomes, accessibility conformance, "wow", or any validated effect. All checkers remain labelled `NOT PROVEN — advisory evidence, not a gate`. **GATE-1 remains NOT GREEN and GATE-2 remains blocked (0/6), unchanged by this work**; no new badge, claim, or gate advance was made. Re-assessment is required if the code, the gate recipes, or the corpus changes.

**Integration Agent:** TestingRealityChecker
**Assessment date:** 2026-11-29
**Evidence:** raw command outputs reproduced in §1–§2; no screenshots are applicable (offline code/CI scope, no UI build in Fleets 2/3).
