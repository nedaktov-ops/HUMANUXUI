<!--
SPDX-License-Identifier: Apache-2.0 OR MIT
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
-->

# E-07 tests — residue only

NOT PROVEN — advisory evidence, not a gate. These files are tests, not a
certification. Nothing here asserts a "validated" outcome.

## Run (offline, stdlib / node built-ins only)

```bash
ROOT=/home/nedaktov/Desktop/HUMANUXUI
PY="$ROOT/engine/python"
TESTS="$ROOT/engine/tests"

node --test "$TESTS/js"
PYTHONPATH="$PY" python3 -m unittest discover -s "$TESTS/python" -v

# Corrupted-fixture meta-proof (real copy injected into an EXPECT: NONE fixture):
cp -r "$ROOT/tools/fixtures/dark_pattern_seeded" /tmp/hux-bad-fixture && printf '<!-- EXPECT: DP-NAG-001 -->\n' > /tmp/hux-bad-fixture/negative/clean_prompt.html
PYTHONPATH="$PY" python3 "$ROOT/scripts/hux_engine.py" audit /tmp/hux-bad-fixture --format json >/dev/null 2>&1; test $? -ne 0
```

`test_*.py` are discovered by `unittest`; `*.test.mjs` are discovered by
`node:test`. There is no pytest dependency, no network call, no snapshot reused
as a pass, no skipped/disabled test and no test framework package.

## Coverage contract

| File | Gate |
| --- | --- |
| `js/verified-completion.test.mjs` | default arm: done only after exact read-back; negative arm: optimistic-done, default never false-done |
| `js/honest-progress.test.mjs` | default arm: work-based value, cancel discards, time is wall-clock only; negative arm: timer-driven, default never is |
| `js/symmetric-consent.test.mjs` | default arm: value-first, unchecked, equal weight, one-click both ways, reversible; negative arm: pre-checked/asymmetric, default never is |
| `js/blameless-error.test.mjs` | default arm: condition blamed, input preserved, one next action; negative arm: person-blame, default never is |
| `js/adaptive-depth.test.mjs` | default arm: worked example first, fade on demonstrated skill, user dial; negative arm: fixed/no-fade, default never is |
| `js/barrel.test.mjs` | five primitives exported; control implementations unreachable from the default import path (names only) |
| `python/test_canon_api.py` | E-02: counts 627/1,566, id order, unknown ID omitted, sandbox count drift fails closed |
| `python/test_cli_audit.py` | E-03: exit 0 clean / 1 findings / 2 usage error, zero-FP negative fixture, unresolved advisory citation fails closed |
| `python/test_evidence_map.py` | E-06: real map passes with rules.json cross-check ENFORCED; unresolved finding ID, unknown rule binding and forbidden claim token rejected |
| `python/test_corrupted_fixture.py` | corrupted-fixture meta-test: clean sandbox passes, same sandbox with real DP copy injected must fail |

Twelve JS tests (six files × two gates) and thirteen Python tests cover the
contract. Every negative control is asserted both to exhibit its anti-pattern
and to be absent from the default arm.

## Data-root overrides

Tests pass an isolated temporary directory as a data/rules/map root only to
prove fail-closed behaviour on corrupted input. No override relaxes a check,
skips a count, or reuses another root's cached green result. The real canon,
the real evidence map and all seeded fixtures are read-only.

## Known environment defect (reported, not waived)

`node --test "$TESTS/js"` is the acceptance command in the build plan. On the
available runtime (`node v24.22.3`) it fails with `MODULE_NOT_FOUND` before
running any test: since Node 21, a directory argument is treated as a glob and
executed as a module (nodejs/node issue #64555). The equivalent form
`node --test "$TESTS/js"/*.test.mjs` runs all 12 tests green. This is recorded
as an open defect for the coordinator; the directory-form command is NOT PROVEN
on this runtime and is not waived.

The third/fourth acceptance commands audit the **whole** copied fixture tree,
which includes `positive/`; that tree already yields 18 findings and exit 1
**before** any corruption (`/tmp/hux-clean-fixture` probe). The `EXPECT:`
comment alone is a label, not a scanner pattern. So the command's non-zero is
not, by itself, proof that the gate rejects corruption. The stronger proof is
`python/test_corrupted_fixture.py`: it audits only an isolated copy of
`negative/` (exit 0, zero findings), injects real DP-NAG-001 copy into the file
labelled `EXPECT: NONE`, and requires the same gate to return non-zero with a
DP-NAG-001 hit. This weakness is reported, not waived.
