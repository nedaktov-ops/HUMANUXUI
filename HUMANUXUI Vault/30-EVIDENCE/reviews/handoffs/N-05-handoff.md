<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# N-05 handoff — information scent primitive

> **Agent ID:** N-05 (*information scent*). **Packet:** `ENHANCEMENT-PLAN.md` step 5.
> **Date:** 2026-11-29. **Recorder:** CODE AGENT I-3 (Fleet 3 entry-point integrator; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**
> **ID attribution:** no author self-report was present in the checkout when this handoff was written; N-01..N-06 are attributed to the six step-5 primitives in the order listed in `ENHANCEMENT-PLAN.md`. Attribution is from code, not self-certification.

---

## 1. Deliverables (named files only)

- `engine/js/primitives/information-scent.js` — pure, deterministic `informationScent({ labels, targets, context })` checker: flags vague labels, missing destination previews and more than one salient element per view. No DOM, clock, network or global mutable state; advisory only.
- `engine/tests/js/information-scent.test.mjs` — four tests covering the default pass, each flagged defect, the permissive negative control and input safety.

No other agent's file, gate recipe, git state or credential was touched by this recorder.

## 2. Acceptance command and raw output (read-only re-run, 2026-11-29)

```
$ node --test engine/tests/js/information-scent.test.mjs
✔ informationScent default: concrete labels with previews and one salient element pass (2.73159ms)
✔ informationScent default flags vague labels, missing previews and multiple salient elements (0.412989ms)
✔ informationScent negative control accepts every problem the default rejects (1.135459ms)
✔ informationScent is input-safe: no labels or empty input is deterministic (0.253855ms)
ℹ tests 4
ℹ suites 0
ℹ pass 4
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 101.730587
EXIT=0
```

Four tests, four pass, zero fail. Implementation evidence only: no real navigation task or findability measurement was re-audited.

## 3. Honest limits

Pure-function evidence under Node's test runner; a "pass" means the declared heuristics matched, not that a human found anything. No usability or accessibility outcome is claimed. Human sign-off stays with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of N-05-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
