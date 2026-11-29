<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# E-05 handoff — working example app using the core

> **Agent ID:** E-05 (*Example Consumer Realist*). **Packet:** `ENGINE-BUILD-PLAN.md` §E-05.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT E-F2 (Architect; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`; `EXAMPLE=$ROOT/examples/tidy-note`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate; **GATE-1 NOT GREEN / GATE-2 blocked**.
> Observed runtime: Node **v24.22.3** / Python **3.12.15** (reported, not asserted against pinned
> 26.13.1 / 3.15.2 targets). No gate advanced; no "wow"/validated/certified/accessible claim.

---

## 1. Deliverables (named files only)

- `$EXAMPLE/index.html` — harness only, not a marketing page; links `../../engine/tokens/tokens.css`
  as a relative stylesheet; no external stylesheet.
- `$EXAMPLE/app.js` — real ESM import of `../../engine/js/index.js`; calls all five primitives by
  import, never reimplements their bodies; `?arm=control` exposes each negative control, labelled
  on screen.
- `$EXAMPLE/example.test.mjs` — 12 `node:test` tests including a structural test that the harness
  imports the barrel and neither reimplements the core nor egresses.
- `$EXAMPLE/README.md` — residue; the harness is explicitly not the centrepiece and not the product.

No corpus/canon file, no other agent's file, no git state and no credential was touched.

## 2. Exact acceptance commands and raw output (read-only re-run by this recorder, 2026-11-29)

Verbatim commands from `ENGINE-BUILD-PLAN.md` §E-05 lines 249–254. Raw output below was obtained by
this recorder re-running each command; nothing is copied from an author handoff.

```
$ grep -q 'engine/js/index.js' "$EXAMPLE/app.js"
(no output)
E05_C1_EXIT=0
$ grep -n 'engine/js/index.js' "$EXAMPLE/app.js"
16:} from '../../engine/js/index.js';

$ grep -qE '(fetch\(|XMLHttpRequest|https?://)' "$EXAMPLE/app.js"
(no output — no network token)
E05_GREP_RAW_EXIT=1
$ ! grep -qE '(fetch\(|XMLHttpRequest|https?://)' "$EXAMPLE/app.js"
E05_C2_WRAPPED_EXIT=0

$ grep -q 'tokens.css' "$EXAMPLE/index.html"
(no output)
E05_C3_EXIT=0
$ grep -n 'tokens.css' "$EXAMPLE/index.html"
9:  <link rel="stylesheet" href="../../engine/tokens/tokens.css">

$ node --test "$EXAMPLE/example.test.mjs"
✔ barrel exports the five primitives and the control-arm names (1.648704ms)
✔ verifiedCompletion reaches done only after exact read-back (0.450371ms)
✔ verifiedCompletion negative control is optimistic, not verified (0.179878ms)
✔ honestProgress is driven by real work units, never by elapsed time (0.293259ms)
✔ honestProgress negative control fills from time alone (0.225774ms)
✔ symmetricConsent is value-first, unchecked, equal-weight and reversible (0.244568ms)
✔ symmetricConsent negative control is pre-checked and asymmetric (0.224097ms)
✔ blamelessError blames a condition, preserves input and asks one next action (0.239698ms)
✔ blamelessError negative control blames the person and loses input (0.371584ms)
✔ adaptiveDepth shows a worked example first, then fades on demonstrated skill (0.293657ms)
✔ adaptiveDepth negative control is fixed depth that ignores the dial (0.198561ms)
✔ harness imports the barrel and does not reimplement or egress (0.474314ms)
ℹ tests 12
ℹ suites 0
ℹ pass 12
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 79.469756
E05_C4_EXIT=0
```

All four acceptance commands exit 0 in their documented form. The grep lines show a real relative
barrel import and a relative tokens link; the 12/12 suite includes a structural non-reimplementation
check. This is implementation evidence only: no browser user test, no measured outcome and no claim
that the example is the product.

## 3. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (value / V1–V9), 2026-11-29: ON_TRACK (value score HIGH).**
  Transcribed from `40-OPERATIONS/SUPERVISOR-ENGINE.md` §3: "Real ESM import of the barrel; negative
  controls imported directly and gated behind `?arm=control`, labelled on screen; no reimplemented
  primitive body; HTML is harness only, not centrepiece. Handoff missing." This handoff now files the
  missing raw output, closing the E-05 part of gap A1. §4 records the importable-product-not-page gap
  as closed by E-01/E-05.
- **Reviewer (correctness / coherence), 2026-11-29: NEEDS WORK at programme level; no E-05-specific
  defect raised.** Transcribed from `40-OPERATIONS/REVIEWER-ENGINE.md` §1/§2: scan of `engine/` +
  `examples/` finds no network/CDN/analytics code, and the example imports rather than duplicates the
  core (test assertion forbidding `fetch`/`XMLHttpRequest`/`http`). Programme NEEDS WORK rests on
  D1–D4, not on this packet.
- **Architect (single live default): no §6 amendment required.** No signature, path, version or
  `verify` aggregate change was made by E-05; the one live default remains unchanged. The harness
  must not be promoted to the primary deliverable.

## 4. Honest limits / hand-on

- The example proves third-party usability of the primitives; it is not a user test, not a marketing
  page and not a validation of any design.
- The `?arm=control` arms are negative controls only; they are never the default path.
- Human sign-off and any gate decision stay with `nedaktov-ops` after human confirmation.
  **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of E-05-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
