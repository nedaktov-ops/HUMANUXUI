<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# N-04 handoff — recovery guarantee primitive

> **Agent ID:** N-04 (*recovery guarantee*). **Packet:** `ENHANCEMENT-PLAN.md` step 5.
> **Date:** 2026-11-29. **Recorder:** CODE AGENT I-3 (Fleet 3 entry-point integrator; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**
> **ID attribution:** no author self-report was present in the checkout when this handoff was written; N-01..N-06 are attributed to the six step-5 primitives in the order listed in `ENHANCEMENT-PLAN.md`. Attribution is from code, not self-certification.

---

## 1. Deliverables (named files only)

- `engine/js/primitives/recovery-guarantee.js` — pure, deterministic `recoveryGuarantee({ condition, input, actions, recurring })`: blames a changeable condition rather than a person, preserves input verbatim, always offers a working action, sandboxes/undoes before blocking and escalates recurrence without data loss.
- `engine/tests/js/recovery-guarantee.test.mjs` — five tests covering default/negative arms, sandbox/undo ordering, recurrence and malformed actions.

No other agent's file, gate recipe, git state or credential was touched by this recorder.

## 2. Acceptance command and raw output (read-only re-run, 2026-11-29)

```
$ node --test engine/tests/js/recovery-guarantee.test.mjs
✔ recoveryGuarantee default: condition blamed, input kept, one or more working actions (2.080991ms)
✔ recoveryGuarantee default: sandbox and undo run before blocking and restore input (0.852355ms)
✔ recoveryGuarantee default: recurrence escalates without blame or data loss (1.193245ms)
✔ recoveryGuarantee default: empty or malformed actions still yield a working action (0.63758ms)
✔ recoveryGuarantee negative arm blames and loses input; default never does (0.437728ms)
ℹ tests 5
ℹ suites 0
ℹ pass 5
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 90.873667
EXIT=0
```

Five tests, five pass, zero fail. Implementation evidence only: no real error-recovery session with a human was re-audited.

## 3. Honest limits

Pure-function evidence under Node's test runner; no real form, undo stack or escalation channel is exercised. No error-recovery outcome for people is claimed. Human sign-off stays with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of N-04-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
