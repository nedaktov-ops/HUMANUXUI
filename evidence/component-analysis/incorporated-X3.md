<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record X-3 — consent-effect realist

**Date:** 2026-11-29. **Status:** `NOT PROVEN — advisory, not a validated outcome`.
This is an evidence/incorporation note, not a gate result and not a UX outcome
claim. No human test or impression measurement was run.

## 1. Source (verbatim)

- Repository: <https://github.com/fabiodalez-dev/FAZ-Cookie-Manager>
- Cited in the new primitive's file header and in
  `engine/evidence-bindings/consent-effect.json` → `incorporation.source_url`.

## 2. Superior mechanism incorporated

The source's superior mechanism is that it **enforces consent state, not just
the display of a consent banner**. Applied as a custom recipe: "the user
clicked accept" is not consent unless withdrawal actually removes state.

The primitive therefore requires a real withdrawal effect: on an explicit
`false` decision it invokes the caller-supplied
`adapters.deleteNamespace(namespace)` (state removal) and
`adapters.stopBehaviours()` (behaviour stop), and only then produces a
deterministic local export. If either effect is missing, non-callable or throws,
the export records `withdrawal.effective: false` and no consent claim is made.
The isolated negative control (`consentEffectControl`) only hides the UI: it keeps
every key, leaves behaviours running, calls neither adapter and reports
`withdrawal.effective: false`.

Only the mechanism is incorporated. No source code was vendored, and there is no
network, clock, DOM, global state or storage import in the primitive: all effects
are injected by the caller through `adapters`.

## 3. Change — files written

| File | Purpose |
| --- | --- |
| `engine/js/primitives/consent-effect.js` | New pure primitive `consentEffect` + isolated `consentEffectControl`; returns `{ granted, effects, revoked, export }`; carries the `NOT PROVEN — advisory, not a validated outcome` stamp. |
| `engine/tests/js/consent-effect.test.mjs` | Seven `node:test` cases: grant does not delete; withdrawal deletes keys and stops behaviours; export deterministic; control does neither; symmetric defaults vs asymmetric control; realist gate on missing/throwing effects; malformed input safe. |
| `engine/evidence-bindings/consent-effect.json` (+ `.license`) | Advisory binding with **9 canon IDs verified to exist** in `canon/data/findings.jsonl`; `confidence`, `replication_status`, `audit_verdict`, `source_provenance` copied verbatim; `verified_against` recorded; no gate authority. |

Not touched: `engine/js/index.js`, `engine/js/primitives/symmetric-consent.js`,
`engine/evidence-map.json`, `engine/validate_evidence_map.py`, the corpus, any
credential, and any other agent's file. No git operation was performed.

## 4. Acceptance — commands and observed output

### 4.1 `node --test engine/tests/js/consent-effect.test.mjs`

```
✔ consentEffect default: granting does not delete state or stop behaviours (4.216816ms)
✔ consentEffect withdrawal deletes namespace keys and stops behaviours (0.507ms)
✔ consentEffect export is deterministic across input order and repeated calls (0.546337ms)
✔ consentEffectControl only hides the UI: no deletion, no behaviour stop (0.476789ms)
✔ consentEffect keeps symmetric defaults; control is asymmetric and pre-checked (0.349908ms)
✔ realist gate: acceptance without a working withdrawal is not claimed effective (0.295047ms)
✔ consentEffect and control are safe on malformed input (0.474373ms)
ℹ tests 7
ℹ suites 0
ℹ pass 7
ℹ fail 0
```

`node --test engine/tests/js/*.test.mjs` (whole engine JS suite): **81 pass, 0
fail**.

### 4.2 Python canon-ID check

Inline check: every `finding_id` resolves in `canon/data/findings.jsonl` and all
four canon fields equal the canon values verbatim.

```
VERIFIED P17-F13: HIGH/SINGLE_STUDY/CONFIRMED (verbatim)
VERIFIED P17-F14: MEDIUM/SINGLE_STUDY/CONFIRMED (verbatim)
VERIFIED P17-F15: MEDIUM/SINGLE_STUDY/CONFIRMED (verbatim)
VERIFIED P07-F22: HIGH/SINGLE_STUDY/PARTIAL (verbatim)
VERIFIED P07-F17: HIGH/SINGLE_STUDY/PARTIAL (verbatim)
VERIFIED P07-F18: MEDIUM/SINGLE_STUDY/PARTIAL (verbatim)
VERIFIED P11-F21: MEDIUM/REPLICATED/PARTIAL (verbatim)
VERIFIED P04-F25: MEDIUM/SINGLE_STUDY/CONFIRMED (verbatim)
VERIFIED P12-F23: HIGH/SINGLE_STUDY/CONFIRMED (verbatim)
ID CHECK OK: 9 canon IDs verified and copied verbatim; source URL cited in file header + incorporation record
exit=0
```

No status was upgraded: `PARTIAL` rows remain `PARTIAL` exactly as in canon.

### 4.3 Existing evidence-map validator (regression check)

`python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json`
exited **0**: `binding-file drift cross-check: ENFORCED against 3 files (64 source
entries, 0 drift finding(s))`, `E-06 evidence map OK`. The new binding file is
standalone advisory evidence; it is not added to the consolidated three-file map
by this agent.

## 5. Limits (not claims)

- Deterministic local tests prove the injected effects are invoked and the
  export is stable. They do **not** prove a real product's storage was erased,
  that a consent flow is legally compliant, or any UX improvement.
- The binding statuses are advisory and copied from canon; `PARTIAL` rows stay
  `PARTIAL`, `CONFIRMED` rows stay `CONFIRMED`. No human test was run.
- A full-repo `node --test` has one unrelated pre-existing failure in
  `examples/tidy-note/example.test.mjs` (it still expects five barrel primitives
  while the barrel now exports eleven). That file belongs to another workstream
  and was not edited here; the engine JS suite is green.
