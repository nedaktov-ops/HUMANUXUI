<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# N-01 handoff — protected attention primitive

> **Agent ID:** N-01 (*protected attention*). **Packet:** `ENHANCEMENT-PLAN.md` step 5.
> **Date:** 2026-11-29. **Recorder:** CODE AGENT I-3 (Fleet 3 entry-point integrator; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**
> **ID attribution:** no author self-report was present in the checkout when this handoff was written; N-01..N-06 are attributed to the six step-5 primitives in the order listed in `ENHANCEMENT-PLAN.md`. Attribution is from code, not self-certification.

---

## 1. Deliverables (named files only)

- `engine/js/primitives/protected-attention.js` — pure, deterministic `protectedAttention({ events, boundaries, rules, urgent })`: delivers at cheap interruption boundaries, defers the rest, records (never hides) silenced excess. No clock, DOM, network or global mutable state.
- `engine/tests/js/protected-attention.test.mjs` — six tests covering default/negative arms, urgent break-through, per-boundary cap and input safety.

No other agent's file, gate recipe, git state or credential was touched by this recorder.

## 2. Acceptance command and raw output (read-only re-run, 2026-11-29)

```
$ node --test engine/tests/js/protected-attention.test.mjs
✔ protectedAttention default: defers at protected boundaries, delivers cheaply, batches to next safe boundary (2.171205ms)
✔ protectedAttention default: urgent breaks through, is announced explicitly and never silent (1.049003ms)
✔ protectedAttention default: per-boundary cap silences-and-records the excess (no silent nudges) (0.325542ms)
✔ protectedAttention default: unknown boundary protects attention; silenceExcess=false defers instead (0.505075ms)
✔ protectedAttention negative arm is covert/manipulative; default arm never is (0.403279ms)
✔ protectedAttention negative cases: empty input and determinism (0.297735ms)
ℹ tests 6
ℹ suites 0
ℹ pass 6
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 77.620112
EXIT=0
```

Six tests, six pass, zero fail. Implementation evidence only: no real-browser interruption behaviour and no human-outcome measurement was re-audited.

## 3. Honest limits

Pure-function evidence under Node's test runner; no page, no real notification boundary, no accessibility or attention result is claimed. Human sign-off stays with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of N-01-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
