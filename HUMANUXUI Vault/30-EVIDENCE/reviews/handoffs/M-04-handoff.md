<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-04-20261129 -->

# M-04 handoff — five interaction patterns with real implementations

> **Agent ID:** CODE AGENT M-10 (*single-surface integrator + record keeper*, recording the M-04 surface). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-04.
> **Date:** 2026-11-29 (re-run by M-10). **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Cost: 0.**
> **Report label:** UNVALIDATED PROTOTYPE — NOT A CLAIM.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or claimed.

## 1. Deliverables (named paths, present)

- `invention/patterns/p1-calm-completion.md` … `p5-competence-adaptive-depth-dial.md` — preregistered hypothesis, kill criterion and dignity stop kept verbatim; every measurement field empty.
- `labs/interaction-lab/patterns/*.js` — five runnable compositions of existing primitives; `detectBad` for the five control arms `optimistic-done`, `timer-driven`, `asymmetric-consent`, `person-blame`, `fixed-depth-no-fade`.
- `labs/interaction-lab/tests/patterns.test.mjs` — 13 checks: all five mount, all five control arms detected as bad, no arm mounted by default, no network or clock.
- This handoff. **Not touched:** corpus/canon/baseline/provenance, preregistrations, gate record, other packets' files; no measurement or claim.

## 2. Exact acceptance commands — raw output + EXIT

### Command 1 — pattern suite (exit 0)

```
$ node --test "$ROOT/labs/interaction-lab/tests/patterns.test.mjs"
✔ each module imports engine primitives, exposes mount/detectBad and uses no network or clock (4.106212ms)
✔ control arm names match the barrel CONTROL_ARMS names (0.310897ms)
✔ no control arm is mounted by default (7.658672ms)
✔ P1 real arm verifies before offering a stop; facts are capped at three (1.640648ms)
✔ P1 control arm optimistic-done is detected as bad (0.538839ms)
✔ P2 real arm derives progress from reported work and cancel discards it (0.702212ms)
✔ P2 control arm timer-driven is detected as bad (0.741468ms)
✔ P3 real arm keeps equal weight and withdrawal has a real local effect (1.158592ms)
✔ P3 control arm asymmetric-consent is detected as bad (0.967594ms)
✔ P4 real arm preserves input and offers undo/sandbox before blocking (3.959471ms)
✔ P4 control arm person-blame is detected as bad (1.399262ms)
✔ P5 real arm fades on demonstrated success and the dial stays user-controlled (0.682482ms)
✔ P5 control arm fixed-depth-no-fade is detected as bad (0.397763ms)
ℹ tests 13
ℹ suites 0
ℹ pass 13
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 162.503389
EXIT=0
```

### Command 2 — Engine suites via the one entry point (exit 0)

The build-time packet named `hux verify-engine`, which was not yet exposed at build time. M-10 added it as an **additive opt-in shim** (never altering `verify`); both invocations now re-run and exit 0.

```
$ python3 "$ROOT/scripts/hux.py" verify-engine
...
HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)
[hux] EXIT=0
[hux] verify-engine: EXIT=0; NOT PROVEN (offline fixtures)
EXIT=0
```

```
$ just --justfile "$ROOT/justfile" verify-engine   # raw tail; full capture /tmp/opencode/acc/just-verify-engine.txt
python3 -m unittest discover -s "/home/nedaktov/Desktop/HUMANUXUI/engine/tests/python"
.............................................................................................................................................................
----------------------------------------------------------------------
Ran 157 tests in 21.604s

OK
HUX verify-engine: JS + Python Engine suites passed (report label: NOT PROVEN - offline fixtures)
EXIT=0
```

### Command 3 — forbidden result tokens in pattern docs (no findings, exit 1)

```
$ grep -R -nE 'validated|wow|100×|accessible|[0-9]+ (pairs|participants|sessions)' "$ROOT/invention/patterns/"
EXIT=1
```

No lines: no filled measurement field, participant/session count, or claim token in any pattern document.

## 3. Verdict (implementation only)

**PROVEN — implementation only; NOT a gate pass.** Five compositions run and all five negative arms are detected as bad. Nothing here establishes a hypothesis, a result or a "wow" effect.

## 4. Honest limits

- No baseline, after-value, effect size, session count or participant is filled in; no measurement command was run.
- A detected control arm proves the harness can distinguish bad plumbing, not that the real pattern works for people.
- The three preregistered patterns and two follow-ons remain unvalidated; the third follow-on (sound-budget status language) stays a named backlog item.
- No animation >200 ms, auto-redirect or points; no accessibility or conformance claim.

## 5. Stop-condition status

No stop condition fired: no measurement field filled, no dignity-violation path, no sixth pattern, no control arm detected as good. GATE truth unchanged; no corpus edit, credential or git command.
