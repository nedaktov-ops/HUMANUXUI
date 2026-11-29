<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# U-02 handoff — single-script runtime

> **Agent ID:** U-02 (*single-script runtime*). **Packet:** `ENHANCEMENT-PLAN.md` step 2.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT F1-X (surgical closer; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**
> No corpus/canon edit, no credential, no dependency, no measurement and no "wow"/validated/certified/accessible claim.

---

## 1. Deliverables (named files only)

- `engine/js/runtime.js` — `bootHux()` discovers `[data-hux]`; idempotent `mount()`, `destroy()`
  restoring original children, `state()`; resolves `document` at call time, never at import.
- `engine/js/hux.js` — single-import entry point re-exporting `bootHux`, `STAMP`, `CONTROL_ARMS`
  and the primitives; imports cleanly with no DOM side effect.
- `engine/tests/js/runtime.test.mjs` — three tests including a `document` spy proving zero DOM reads at import.

No other agent's file, no gate recipe, no git state and no credential was touched.

## 2. Acceptance commands and raw output (read-only re-run by this recorder, 2026-11-29)

Verbatim command from `SUPERVISOR-FLEET1.md` §1 row 2. Raw output below was obtained by this
recorder re-running the command; nothing is copied from an author self-report.

```
$ node --test engine/tests/js/runtime.test.mjs
✔ importing runtime.js and hux.js never touches the DOM (7.663494ms)
✔ declarative boot mounts all five behaviours, is idempotent, and destroys cleanly (5.978314ms)
✔ bootHux() resolves the global document at call time, not at import (0.299559ms)
ℹ tests 3
ℹ suites 0
ℹ pass 3
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 80.135917
U02_EXIT=0
```

Three tests, three pass, zero fail. Import safety is proven with a spy; no real page was wired to
`bootHux()` (G3/G4 residual, recorded in `SUPERVISOR-FLEET1.md` §5) and no accessibility result is asserted.

## 3. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (product value), `SUPERVISOR-FLEET1.md` §2 U-2: PASS (code) — with advisory gaps G3/G4.**
  "One `<script type="module">import { bootHux } from './engine/js/hux.js'; bootHux();</script>`;
  `[data-hux]` discovery for all five behaviours; idempotent `mount()`, `destroy()` restoring original
  children, `state()`; import-safety proven by a `document` spy with zero accesses."
- **Reviewer (correctness), `REVIEWER-FLEET1.md` §7: PASS.** No network/analytics token in any new JS;
  no module-scope DOM; no `validated`/`wow` claim in rendered state.

## 4. Honest limits / hand-on

- The one-import path is documented only in source comments (G3 open); capability is proven but
  discoverability is not, and real-page usability is inferred, not browser-verified (G4).
- Human sign-off and any gate decision stay with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked;
  NOT A VALIDITY CLAIM.**

*End of U-02-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
