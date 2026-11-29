<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# RE-I1..RE-I7 handoff — single-surface integration of the incorporated reverse-engineering work

> **Agent ID:** CODE AGENT RE-I7 (custom recipe: single-surface integrator — a
> primitive or CLI outside the public barrel and `hux verify` does not exist
> for users). **Recorder:** CODE AGENT RE-I7 (read-only re-run after the
> integration; no gate, no git, no credential).
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass, not a human test,
> not a measurement and not a conformance claim. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).
> **SPDX-clean:** every file added or edited by this agent (and by RE-I1..I6)
> passes `python3 -m reuse lint-file <file>` with exit 0. Whole-project
> `python3 -m reuse lint` exits 1 for 13 unlicensed files that all predate this
> work (13 research-slice/research-inventory residue files and
> `HUMANUXUI Vault/.obsidian/workspace.json`); none was edited here.

---

## 1. Deliverables (named files only)

- `engine/js/index.js` — 13 → 17 default arms and 17 frozen `CONTROL_ARMS`
  names; the four incorporated default arms (`consentGate`, `dntSignal`,
  `encodeDelta`, `trustedPairing`) join the one public barrel. `decodeDelta`
  and every Control arm stay in their primitive files.
- `engine/js/runtime.js`, `engine/js/adapters/dom.js` — declarative
  `data-hux="consent-gate|dnt-signal|delta|pairing"` mounts with `data-hux-*`
  option parsing; DOM-free at import, keyboard-operable buttons,
  reduced-motion aware, primitive-stamped `NOT PROVEN`; user actions always
  re-run a default arm, never a negative arm.
- `engine/tests/js/barrel.test.mjs`, `engine/tests/js/integration.test.mjs`,
  `engine/tests/js/component-integration.test.mjs`,
  `examples/tidy-note/example.test.mjs` — stale 13-export expectations fixed
  with dated comments; new `engine/tests/js/reverse-integration.test.mjs`
  proves 17 exports, 17 control names, four declarative mounts and isolated
  controls.
- `engine/evidence-map.json` — 25 → 29 binding keys, 144 → 161 entries,
  5 → 7 sources, seven exact source labels; the original keys and the exact
  map label are preserved. `engine/validate_evidence_map.py` cross-checks all
  seven files / 95 source entries; new `engine/tests/python/test_reverse_bindings.py`
  and updated stale counts in `test_evidence_merge.py` /
  `test_component_bindings.py`.
- `scripts/hux.py` — five new invocable verify steps, each labelled
  `NOT PROVEN`; `hux infer --check` exit 1 is a PASS of the refusal check only
  when the tool printed `cloud_fallback=false` (and `local_ready=false`),
  otherwise the step fails closed. `doctor`, `build`, `status` and the core
  `verify` aggregate are unchanged.
- `justfile` — `verify-reverse` plus five per-tool targets with `_guard-reverse`
  fail-closed guards and `/tmp/opencode` fixtures; `tests/verify_meta.bats`
  target count 17 → 23 with a dated note in
  `HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md`.
- `evidence/reverse-engineering-incorporation.md` — register of all 137
  innovations from `re-slice-1..8`, the six adopted with source URLs and
  evidence files, the rest PARKED with reasons, and a count reconciliation.

## 2. Acceptance commands and raw output (final read-only re-run, 2026-11-29)

The blocks below are unedited stdout/stderr of commands actually run in the
project root on 2026-11-29; exit codes were observed, not inferred. Long runs
are shown by their observed summary lines and the newly added step lines.

```
$ node --test engine/tests/js/*.test.mjs
ℹ tests 114
ℹ suites 0
ℹ pass 114
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 447.69727
EXIT=0

$ python3 -m unittest discover -s engine/tests/python
................................................................................................................................
----------------------------------------------------------------------
Ran 128 tests in 9.638s

OK
EXIT=0

$ python3 scripts/hux.py verify
[hux infer] local_ready=false cloud_fallback=false
[hux infer] verdict: NOT READY — no local model/runtime; refuse, do not fall back
[hux] refusal check PASS: NOT READY, cloud_fallback=false; NOT PROVEN (offline fixtures)
[hux] reverse step at_transcript.py (valid /tmp fixture) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_variance.py variance --command python3 -c print(1) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_infer.py infer --check (refusal check) [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_content_id.py content-id /tmp fixture [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] reverse step hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=0
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
EXIT=0

$ bats tests/verify_meta.bats
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): twenty-three invocable verify targets; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
ok 12 I-3 empty in-file author list never passes the 'et al.' prefix rule
ok 13 I-4 fail_input: missing evidence/config.json fails closed without crashing
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 15 P-3 (ii): missing site directory fails closed in hux verify and verify-site
ok 16 P-3 (iii): corrupted prototype copy fails verify-prototypes twice
ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
EXIT=0

$ python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json
NOT PROVEN — advisory evidence, not a gate
NOTE: binding-file drift cross-check: ENFORCED against 7 files (95 source entries, 0 drift finding(s))
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
bindings: 29
finding references checked: 256
source entries cross-checked: 95
EXIT=0

$ just verify-reverse
HUX verify-reverse: five incorporated-tool checks passed (report label: NOT PROVEN - offline fixtures)
EXIT=0

$ python3 -m reuse lint-file <each file added or edited by this agent>
EXIT=0 (all)
$ python3 -m reuse lint
* Bad licenses: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 464 / 477
* Files with license information: 464 / 477
Unfortunately, your project is not compliant with version 3.3 of the REUSE Specification :-(
EXIT=1 (13 pre-existing unlicensed files, none edited by this agent)

$ sha256sum -c evidence/baseline-current.sha256 | tail -n 4
research/paths-41-45.md: OK
research/paths-46-50.md: OK
research/supervisor-audit.md: OK
research/supervisor-reaudit.md: OK
(Full run: 78 `: OK` lines, 0 FAILED; exit 0.)
EXIT=0

$ python3 scripts/provenance_check.py
provenance_check: diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-corpus-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
```

## 3. Honest limits

These are offline deterministic implementation checks, not human-outcome,
accessibility, gate or conformance evidence. No gate was advanced, no corpus or
canon file was edited, no credential or git write was made, and no dependency
or hosted service was introduced. The `/tmp` fixtures prove that the five CLIs
run; they do not prove an AT session, a cloud inference run, an offline reload
in a real browser, or any outcome. Approval stays with the human owner.
**GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of RE-I1..RE-I7-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
