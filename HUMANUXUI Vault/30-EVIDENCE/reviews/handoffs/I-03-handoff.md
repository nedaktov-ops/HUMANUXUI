<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# I-03 handoff — entry-point integrator (Fleet 3)

> **Agent ID:** I-03 (*entry-point integrator*, this recorder). **Packet:** `ENHANCEMENT-PLAN.md` step 9.
> **Date:** 2026-11-29. **Recorder:** CODE AGENT I-3 (Fleet 3). **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**
> **Constraint honoured:** no git, no credential, no corpus/canon edit, no other agent's file, no workflow file, no gate claim. Only `scripts/hux.py`, `justfile`, `tests/verify_meta.bats`, the dated `ENGINE-DECISIONS.md` addendum and these handoffs were written by this recorder.

---

## 1. Deliverables (named files only)

- `scripts/hux.py` — `cmd_verify` gained four child steps: `hux_privacy.py privacy` against a deliberately clean synthetic source tree under `/tmp` (exit 0 witnesses the checker; the real tree's findings are never relabelled a pass), `hux_outcome.py calm --limit 1`, `engine/tokens/validate_tokens.py` and `python3 scripts/hux_engine.py stats`. Each printed step line carries `NOT PROVEN`. `doctor`, `build`, `status`, the existing aggregate and the single `node --test` Engine step are unchanged.
- `justfile` — four invocable recipes `verify-privacy`, `verify-outcome`, `verify-tokens`, `verify-canon`, each with a fail-closed guard (`_guard-privacy`, `_guard-outcome`, `_guard-tokens`, `_guard-canon`). No recipe is a dependency of the offline `verify` aggregate; no workflow file was authored.
- `tests/verify_meta.bats` — §ZB-A02 (i) updated honestly from eight to twelve `verify*` recipes (eleven offline + `verify-live`), naming the four new targets; the aggregate-leakage assertion now covers all six extra targets.
- `HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md` — dated 2026-11-29 addendum recording the count amendment, the aggregate contract, scope and unchanged gate truth.
- This handoff plus N-01..N-06 and I-01..I-02 — read-only re-run evidence for the fleet deliverables.

## 2. Acceptance commands and raw output (read-only re-run, 2026-11-29)

Verbatim excerpt of `python3 scripts/hux.py verify` (lines selected with grep; full capture `/tmp/opencode/i3-final/hux-verify-final2.out`):

```
[hux] check step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] check step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] check step validate_tokens.py [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] check step hux_engine.py stats [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] VERDICT: FAILED steps = just verify-engine,engine-js: node --test
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=1
[hux] step engine-js: node --test: EXIT=1
[hux] step engine-py: python3 -m unittest: EXIT=0
[hux] step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0
[hux] step validate_tokens.py [NOT PROVEN]: EXIT=0
[hux] step hux_engine.py stats [NOT PROVEN]: EXIT=0
EXIT=1
```

All four newly wired steps exited 0. The overall command exited 1 only because the pre-existing Engine JS step fails on stale E-07 expectations in `engine/tests/js/barrel.test.mjs` (it still asserts five barrel exports while `engine/js/index.js` now exports eleven). That test is another fleet's file and was deliberately not edited; no bypass or relaxation was added to hide the failure.

```
$ bats tests/verify_meta.bats
1..17
ok 4 ZB-A02 (i): twelve invocable verify targets; aggregate stays offline
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
... (17 ok, 0 not ok)
EXIT=0
```

```
$ HUX_PRIVACY_ROOT=<clean /tmp fixture> just --justfile justfile verify-privacy
[hux_privacy] findings=0 (CRITICAL=0 HIGH=0 MEDIUM=0)
[hux_privacy] verdict=NO_HITS exit=0 | NOT PROVEN — advisory, not a gate
EXIT=0

$ just --justfile justfile verify-outcome     # EXIT=0
$ just --justfile justfile verify-tokens      # checks: 6/6 satisfied; 0 failed; EXIT=0
$ just --justfile justfile verify-canon       # "findings": 627, "repos": 1566; EXIT=0

$ just --justfile justfile verify-privacy     # guard probe, HUX_PRIVACY_ROOT unset
HUX-GATE-PRIVACY: HUX_PRIVACY_ROOT is empty; privacy check is fail-closed
error: recipe `_guard-privacy` failed with exit code 1
EXIT=1
```

```
$ python3 scripts/manifest.py --out /tmp/opencode/i3-final/manifest-after.sha256
manifest: lines=78 expect=78
EXIT=0
$ python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/opencode/i3-final/manifest-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
$ sha256sum -c evidence/baseline-current.sha256   # 78 OK / 0 FAILED
EXIT=0
$ reuse lint
* Invalid SPDX License Expressions: 0
* Files with copyright information: 352 / 355
EXIT=1   # three pre-existing engine/evidence-bindings/*.json lack metadata; not files of this recorder
$ reuse lint-file <each file listed in §1>       # every checked file EXIT=0
```

## 3. Honest limits

All four new steps are advisory and stamped `NOT PROVEN`; none advances a gate. The aggregate is currently red for an out-of-scope stale test, and whole-project `reuse lint` remains red for three pre-existing binding files. No claim of a green gate, conformance, measurement or validity is made. Human disposition and sign-off stay with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of I-03-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
