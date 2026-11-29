<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# X-03 handoff — consent-effect realist primitive and binding

> **Agent ID:** CODE AGENT X-3 (custom recipe: consent-effect realist). **Recorder:** CODE AGENT X-7 (single-surface integrator;
> read-only re-run, no gate, no git, no credential).
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).
> **SPDX-clean:** every file added or edited by this agent passes
> `python3 -m reuse lint-file <file>` with exit 0; this handoff carries the
> two-line SPDX header on its first lines. Whole-project `reuse lint` is exit 1
> for pre-existing gaps outside this work.

---

## 1. Deliverables (named files only)

- `engine/js/primitives/consent-effect.js` — new pure `consentEffect` plus isolated `consentEffectControl`; withdrawal invokes caller-injected effects.
- `engine/tests/js/consent-effect.test.mjs` — seven `node:test` gates, including the realist gate on missing/throwing effects.
- `engine/evidence-bindings/consent-effect.json` (+ `.license`) — nine verbatim canon IDs; source URL `https://github.com/fabiodalez-dev/FAZ-Cookie-Manager`.
- `evidence/component-analysis/incorporated-X3.md` — incorporation record.
- Barrel/runtime integration was performed later by X-7; X-3 did not edit another agent's files.

## 2. Acceptance commands and raw output (read-only re-run, 2026-11-29)

The blocks below are the unedited stdout/stderr of commands actually run in the
project root. No output was reconstructed or invented; the exit codes were
observed. Seven of seven gates pass on the observed Node v24.22.3.

```
$ node --test engine/tests/js/consent-effect.test.mjs
✔ consentEffect default: granting does not delete state or stop behaviours (3.681158ms)
✔ consentEffect withdrawal deletes namespace keys and stops behaviours (0.555346ms)
✔ consentEffect export is deterministic across input order and repeated calls (0.537956ms)
✔ consentEffectControl only hides the UI: no deletion, no behaviour stop (0.571819ms)
✔ consentEffect keeps symmetric defaults; control is asymmetric and pre-checked (0.357687ms)
✔ realist gate: acceptance without a working withdrawal is not claimed effective (0.306593ms)
✔ consentEffect and control are safe on malformed input (0.541834ms)
ℹ tests 7
ℹ suites 0
ℹ pass 7
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 85.582694
EXIT=0

```

## 3. Honest limits

These are offline deterministic implementation checks, not human-outcome,
conformance, accessibility, energy-measurement or gate evidence. No gate was
advanced, no corpus/canon file was edited, no credential or git write was made,
and no dependency or hosted service was introduced. Approval stays with the
human owner. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of X-03-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
