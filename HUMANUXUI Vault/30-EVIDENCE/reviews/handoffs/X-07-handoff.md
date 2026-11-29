<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# X-07 handoff — single-surface integration of the component primitives and tools

> **Agent ID:** CODE AGENT X-7 (custom recipe: single-surface integrator — a primitive or tool not reachable from `hux verify` or the public barrel does not exist for users). **Recorder:** CODE AGENT X-7 (single-surface integrator;
> read-only re-run, no gate, no git, no credential).
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).
> **SPDX-clean:** every file added or edited by this agent passes
> `python3 -m reuse lint-file <file>` with exit 0; this handoff carries the
> two-line SPDX header on its first lines. Whole-project `reuse lint` is exit 1
> for pre-existing gaps outside this work.

---

## 1. Deliverables (named files only)

- `engine/js/index.js` — 11 → 13 exports and 13 frozen `CONTROL_ARMS` names (`order-dependent-last-write-wins`, `banner-only-without-withdrawal`).
- `engine/js/runtime.js`, `engine/js/adapters/dom.js` — declarative `data-hux="merge"` and `data-hux="consent-effect"` mounts; two new adapters; import-safe, keyboard-operable, reduced-motion aware, `NOT PROVEN` stamped; all pre-existing rules unchanged.
- `engine/tests/js/barrel.test.mjs`, `engine/tests/js/integration.test.mjs`, `examples/tidy-note/example.test.mjs` — stale five/eleven-export expectations updated with dated comments; new `engine/tests/js/component-integration.test.mjs` (six gates).
- `engine/evidence-map.json` — 23 → 25 binding keys, 144 entries, five sources, exact label preserved; `engine/validate_evidence_map.py` cross-checks five files / 78 entries; new `engine/tests/python/test_component_bindings.py` (eight gates); `test_evidence_merge.py` expectations updated.
- `scripts/hux.py` — four new invocable component steps (each labelled `NOT PROVEN`), no duplicate `node --test`; `justfile` — `verify-components`, `verify-sbom`, `verify-ledger`, `verify-pwa`, `verify-energy` with fail-closed guards; `tests/verify_meta.bats` count 12 → 17 with a dated note in `HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md`.
- `evidence/component-incorporation.md` — 120 counted candidate rows from slice-1..8 (the brief's 122 could not be reproduced; recorded, not invented) and the six incorporated mechanisms with source URLs and evidence.
- This handoff and X-01..X-06 handoffs.

## 2. Acceptance commands and raw output (final read-only re-run, 2026-11-29)

The blocks below are the unedited stdout/stderr of commands actually run in the
project root. No output was reconstructed or invented; every exit code was
observed. Where a `| tail -n N` appears, the command was run with that pipe and
only that output is shown. `python3 -m reuse lint` is exit 1 for four invalid SPDX
expressions and eleven unlicensed files that all predate this work; every file
written by X-7 passes `reuse lint-file` with exit 0.

```
$ node --test engine/tests/js/component-integration.test.mjs
✔ one barrel: 13 primitives, 13 frozen control-arm names, no control bodies (2.035315ms)
✔ the one-import surface carries both new primitives, mounts and runtime (0.190608ms)
✔ no primitive was copied: barrel and adapters import, delegation is by identity (3.960504ms)
✔ data-hux="merge" boots declaratively: deterministic state, stamp, reduced motion (2.073579ms)
✔ data-hux="consent-effect" boots: withdrawal invokes real effects, grant does not (1.258246ms)
✔ both new control arms stay behind data-hux-control and never leak (1.106419ms)
ℹ tests 6
ℹ suites 0
ℹ pass 6
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 114.280048
EXIT=0

$ python3 -m unittest discover -s engine/tests/python -p 'test_component_bindings.py'
........
----------------------------------------------------------------------
Ran 8 tests in 0.330s

OK
EXIT=0

$ bats tests/verify_meta.bats
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): seventeen invocable verify targets; aggregate stays offline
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
NOTE: binding-file drift cross-check: ENFORCED against 5 files (78 source entries, 0 drift finding(s))
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
version: 0.1.0
label: NOT PROVEN — advisory evidence, not a gate
bindings: 25
finding references checked: 222
rule-ID keys checked: 12
binding files cross-checked: attention-sound.json, wait-recovery.json, wayfinding-locale.json, consent-effect.json, mergeable-state.json
source entries cross-checked: 78
consolidated primitive keys: consentEffect, informationScent, localeReadiness, mergeableState, protectedAttention, recoveryGuarantee, soundBudget, waitQuality
section 1.1 seeds resolved: 39
verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance
NOT PROVEN — advisory evidence, not a gate
EXIT=0

$ sha256sum -c evidence/baseline-current.sha256 | tail -n 3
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

$ python3 scripts/hux.py verify | tail -n 18
[hux] component step hux_sbom.py [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] component step hux_ledger.py --report [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] component step hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] component step hux_energy.py --bytes 1024 [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] step just verify-engine: EXIT=0
[hux] step engine-js: node --test: EXIT=0
[hux] step engine-py: python3 -m unittest: EXIT=0
[hux] step hux_privacy.py (clean /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_outcome.py calm --limit 1 [NOT PROVEN]: EXIT=0
[hux] step validate_tokens.py [NOT PROVEN]: EXIT=0
[hux] step hux_engine.py stats [NOT PROVEN]: EXIT=0
[hux] step hux_sbom.py [NOT PROVEN]: EXIT=0
[hux] step hux_ledger.py --report [NOT PROVEN]: EXIT=0
[hux] step hux_pwa.py --site-dir /tmp/opencode/hux-pwa-fixture --out /tmp/opencode/hux-pwa-out [NOT PROVEN]: EXIT=0
[hux] step hux_energy.py --bytes 1024 [NOT PROVEN]: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
EXIT=0

```

## 3. Honest limits

These are offline deterministic implementation checks, not human-outcome,
conformance, accessibility, energy-measurement or gate evidence. No gate was
advanced, no corpus/canon file was edited, no credential or git write was made,
and no dependency or hosted service was introduced. Approval stays with the
human owner. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of X-07-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*

**Dated correction (2026-11-29):** whole-project `reuse lint` now exits 0 (417/417). The `verify-components` target requires `HUX_PWA_SITE_DIR` (a built site directory) and `HUX_PWA_OUT` (an output directory); both are fail-closed by design and were absent during the original run. No gate claim changes.
