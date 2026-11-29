<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# I-01 handoff — eleven-primitive integration gate

> **Agent ID:** I-01 (identified in code at `engine/tests/js/integration.test.mjs:4`: "Fleet 3 / I-1 integration gate"). **Packet:** `ENHANCEMENT-PLAN.md` step 9.
> **Date:** 2026-11-29. **Recorder:** CODE AGENT I-3 (Fleet 3 entry-point integrator; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**

---

## 1. Deliverables (named files only)

- `engine/tests/js/integration.test.mjs` — nine tests over the public surface: all eleven primitives leave the barrel, the original five keep byte-identical references, one-import `hux.js` surface, eleven declarative boots with idempotent `mount`/`destroy`, option parsing into the six new primitives, Control arms isolated behind `control:true`, keyboard/reduced-motion/stamp on the six new mounts, delegation instead of reimplementation, and unchanged original behaviours.

No other agent's file, gate recipe, git state or credential was touched by this recorder.

## 2. Acceptance command and raw output (read-only re-run, 2026-11-29)

```
$ node --test engine/tests/js/integration.test.mjs
✔ barrel exports exactly all eleven primitives and a frozen CONTROL_ARMS map (2.446914ms)
✔ original five barrel exports remain byte-identical references (0.185092ms)
✔ hux.js one-import surface carries primitives, mounts, runtime and stamp (0.18321ms)
✔ all eleven declarative boots mount, stamp, are idempotent and destroy cleanly (9.215291ms)
✔ six new behaviours parse data-hux-* options into their primitives (1.971964ms)
✔ every Control arm is isolated behind control:true (all eleven) (4.901603ms)
✔ six new mounts are keyboard-operable, reduced-motion aware and stamped (1.982684ms)
✔ new mounts delegate to the primitives instead of reimplementing them (1.075313ms)
✔ original five behaviours are unchanged (0.440299ms)
ℹ tests 9
ℹ suites 0
ℹ pass 9
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 114.198991
EXIT=0
```

Nine tests, nine pass, zero fail. Implementation evidence only: fake-DOM/runtime stubs, not a real browser page.

## 3. Honest limits

The integration proof runs under Node with stubs; no real page, assistive technology or human session was re-audited and no accessibility or "wow"/validated claim is made. A separate stale E-07 test (`barrel.test.mjs`, five-export expectation) is outside this handoff's files and is not touched here. Human sign-off stays with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of I-01-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
