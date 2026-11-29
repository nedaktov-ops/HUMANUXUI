<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# X-02 handoff — deterministic-merge primitive and binding

> **Agent ID:** CODE AGENT X-2 (custom recipe: deterministic-merge engineer). **Recorder:** CODE AGENT X-7 (single-surface integrator;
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

- `engine/js/primitives/mergeable-state.js` — new pure `mergeableState` with an isolated `mergeableStateControl` negative arm.
- `engine/tests/js/mergeable-state.test.mjs` — six `node:test` gates (replay, commutation, conflicts, negative arm, malformed input, lazy clock).
- `engine/evidence-bindings/mergeable-state.json` (+ `.license`) — five verbatim canon IDs; mechanisms `https://github.com/automerge/automerge`, `https://github.com/yjs/yjs`.
- `evidence/component-analysis/incorporated-X2.md` — incorporation record.
- Reachable from the public barrel and runtime by X-7, not by X-2: `engine/js/index.js`, `runtime.js` and `adapters/dom.js` were deliberately left untouched by X-2.

## 2. Acceptance commands and raw output (read-only re-run, 2026-11-29)

The blocks below are the unedited stdout/stderr of commands actually run in the
project root. No output was reconstructed or invented; the exit codes were
observed. Six of six gates pass on the observed Node v24.22.3.

```
$ node --test engine/tests/js/mergeable-state.test.mjs
✔ mergeableState: replay of the same updates is identical (3.184785ms)
✔ mergeableState: updates commute — arrival order does not change the result (0.295646ms)
✔ mergeableState: equal-counter concurrent writes are reported, not hidden (0.407991ms)
✔ mergeableStateControl: isolated order-dependent arm differs from the default (0.433436ms)
✔ mergeableState: malformed input is safe — no throw, empty result (0.540349ms)
✔ mergeableState: caller-supplied clock is lazy and never implicit (0.397137ms)
ℹ tests 6
ℹ suites 0
ℹ pass 6
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 81.980003
EXIT=0

```

## 3. Honest limits

These are offline deterministic implementation checks, not human-outcome,
conformance, accessibility, energy-measurement or gate evidence. No gate was
advanced, no corpus/canon file was edited, no credential or git write was made,
and no dependency or hosted service was introduced. Approval stays with the
human owner. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of X-02-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
