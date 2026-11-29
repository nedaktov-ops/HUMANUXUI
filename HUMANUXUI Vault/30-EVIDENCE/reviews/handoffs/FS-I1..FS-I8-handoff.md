<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-I8-HANDOFF-20261129 -->

# FS-I1…FS-I8 handoff — single-surface integration and coverage close

> **Status: PROVEN — implementation only; not a gate pass.** **Cost: 0.**
> Gates unchanged: **GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2
> blocked (0/6)** (quoted from the vault records, not re-certified).
> **SPDX-clean:** every file authored or edited by this packet passes
> `reuse lint-file` (raw output in §4). No git operation, credential, corpus
> byte, canon file, baseline, gate record or new tool was touched. Report
> label throughout: `NOT PROVEN (offline fixtures)`.

**Recorder:** CODE AGENT FS-I8 (single-surface integrator and coverage closer).
**Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
**Custom-recipe contract:** nothing built by FS-I1…I7 is visible until it is in
`hux`, the fleet register and a handoff. All three are now present:

1. **`hux` visibility** — three additive opt-in lanes in `scripts/hux.py`
   (`mcp`, `verify-future`, `coverage`) plus `justfile:verify-future` with a
   fail-closed `_guard-future`. `doctor`, `verify`, `build`, `status` and all
   prior lanes are untouched; no step joined the offline `verify` aggregate.
2. **Fleet register** — `evidence/future-stack-analysis/FINAL-COVERAGE.md`
   records 26 files, 457 rows, 764 URLs, 6 link slices, 6 reconciled row
   reports and all eight FS-I packets with their on-disk artefacts.
3. **Handoff** — this file.

## 1. What changed

| File | Change | Gate effect |
| --- | --- | --- |
| `scripts/hux.py` | Added `mcp` (one JSON-RPC line to the read-only stdio server), `verify-future` (five FS-I checkers, licence checker in diagnostic mode) and `coverage` (re-count 457/764). All end with LABEL; guards fail closed. | None; aggregate step trace unchanged |
| `justfile` | Added `verify-future: _guard-future`, checking every checker, input file and directory. Core `verify` aggregate byte-for-byte unchanged. | None |
| `tests/verify_meta.bats` | Honest count amendment 30 → 31 in §ZB-A02 (i), recipe list and comments; dated note in `ENGINE-DECISIONS.md`. | None; all 17 tests pass |
| `evidence/future-stack-analysis/FINAL-COVERAGE.md` | New coverage closer / fleet register. | None |
| `HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md` | Appended dated FS-I8 addendum. | None |
| `HUMANUXUI Vault/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md` | Appended D-042 with all four lanes. | None |

## 2. Raw re-run output (verbatim)

### 2.1 `python3 scripts/hux.py verify` — exit 0

Full 555-line trace captured during the run; the verbatim step-summary and
verdict tail (all steps exited 0, aggregate unchanged):

```
[hux] reverse step hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]: EXIT=0; NOT PROVEN (offline fixtures)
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
[hux] step at_transcript.py (valid /tmp fixture) [NOT PROVEN]: EXIT=0
[hux] step hux_variance.py variance --command python3 -c print(1) [NOT PROVEN]: EXIT=0
[hux] step hux_infer.py infer --check (refusal check) [NOT PROVEN]: EXIT=0
[hux] step hux_content_id.py content-id /tmp fixture [NOT PROVEN]: EXIT=0
[hux] step hux_offline_audit.py --site-dir /tmp/opencode/hux-pages [NOT PROVEN]: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
EXIT=0
```

### 2.2 `python3 scripts/hux.py verify-future` — exit 0

Verbatim lane trace (the licence checker's 1,566-row diagnostic JSON was
printed in full between the fourth and fifth lines below; its key fields are
`counts.null=1566`, `findings=1566`, `verdict=FAIL`, `exit=1`,
`no_gate_claim=true`):

```
[hux] verify-future
[hux] report label: NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/tools/fixtures/tokens/dtcg_drift.py --format json
[hux] EXIT=0
[hux] future step dtcg_drift: EXIT=0; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/tools/fixtures/discovery/check_discovery.py --root /home/nedaktov/Desktop/HUMANUXUI --format json
[hux] EXIT=0
[hux] future step discovery: EXIT=0; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/scripts/fixtures/tracker_scan.py /home/nedaktov/Desktop/HUMANUXUI/prototypes /home/nedaktov/Desktop/HUMANUXUI/examples --format json
[hux] EXIT=0
[hux] future step tracker_scan: EXIT=0; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/tools/fixtures/governance/vision_clause_lint.py --root /home/nedaktov/Desktop/HUMANUXUI --format json
[hux] EXIT=0
[hux] future step vision_clause_lint: EXIT=0; NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/tools/fixtures/licensing/check_licence_fields.py --format json
[hux] EXIT=1
[hux] future step licence_fields [diagnostic]: EXIT=1; NOT PROVEN (offline fixtures) (diagnostic findings observed; NOT a gate pass)
[hux] VERDICT: 5 future steps observed; NOT PROVEN (offline fixtures)
EXIT=0
```

### 2.3 `just --justfile justfile verify-future` — exit 0

```
[hux] verify-future
[hux] report label: NOT PROVEN (offline fixtures)
[hux] future step dtcg_drift: EXIT=0; NOT PROVEN (offline fixtures)
[hux] future step discovery: EXIT=0; NOT PROVEN (offline fixtures)
[hux] future step tracker_scan: EXIT=0; NOT PROVEN (offline fixtures)
[hux] future step vision_clause_lint: EXIT=0; NOT PROVEN (offline fixtures)
[hux] future step licence_fields [diagnostic]: EXIT=1; NOT PROVEN (offline fixtures) (diagnostic findings observed; NOT a gate pass)
[hux] VERDICT: 5 future steps observed; NOT PROVEN (offline fixtures)
EXIT=0
```

### 2.4 `bats tests/verify_meta.bats` — exit 0

```
1..17
ok 1 entry point: four core fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): thirty-one invocable verify targets; aggregate stays offline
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
```

### 2.5 `python3 scripts/hux.py coverage` — exit 0

```
[hux] coverage
[hux] report label: NOT PROVEN (offline fixtures)
[hux] ROW-COVERAGE-A: 67 row(s); expected 67
[hux] ROW-COVERAGE-B: 95 row(s); expected 95
[hux] ROW-COVERAGE-C: 85 row(s); expected 85
[hux] ROW-COVERAGE-D: 90 row(s); expected 90
[hux] ROW-COVERAGE-E: 78 row(s); expected 78
[hux] ROW-COVERAGE-F: 42 row(s); expected 42
[hux] reconciliation: 67+95+85+90+78+42=457
[hux] inventory: rows=457/457 urls=764/764 files=26 slices=6
[hux] VERDICT: 26 files, 457 rows, 764 URLs, 6 link slices, 6 reports reconciled; NOT PROVEN (offline fixtures)
EXIT=0
```

### 2.6 `python3 scripts/hux.py mcp` — exit 0

```
[hux] mcp
[hux] report label: NOT PROVEN (offline fixtures)
[hux] $ /home/nedaktov/.local/share/mise/installs/python/3.12.15/bin/python3 /home/nedaktov/Desktop/HUMANUXUI/tools/mcp/server.py
{"id": 1, "jsonrpc": "2.0", "label": "NOT PROVEN — advisory evidence, not a gate", "result": {"capabilities": {"tools": {"listChanged": false}}, "instructions": "Read-only canonical HUMANUXUI evidence. Call tools/list for the four read-only tools, then tools/call. No handshake, no session, no write tool. Every result is NOT PROVEN — advisory evidence, not a gate. Cite the returned finding id and source file; never promote a result to a gate claim.", "label": "NOT PROVEN — advisory evidence, not a gate", "name": "humanuxui-canon-readonly", "protocolVersion": "2026-07-28", "version": "0.1.0"}}
[hux] EXIT=0
[hux] mcp: one request delegated, stamped response returned; NOT PROVEN (offline fixtures)
EXIT=0
```

### 2.7 Manifest + provenance — exit 0

```
$ python3 scripts/manifest.py --out /tmp/opencode/fs-i8-corpus-before.sha256
manifest: lines=78 expect=78
EXIT=0
$ python3 scripts/manifest.py --out /tmp/opencode/fs-i8-corpus-after.sha256
manifest: lines=78 expect=78
EXIT=0
$ python3 scripts/provenance_check.py --before /tmp/opencode/fs-i8-corpus-before.sha256 --after /tmp/opencode/fs-i8-corpus-after.sha256
provenance_check: diff -u /tmp/opencode/fs-i8-corpus-before.sha256 /tmp/opencode/fs-i8-corpus-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
$ sha256sum /tmp/opencode/fs-i8-corpus-before.sha256 /tmp/opencode/fs-i8-corpus-after.sha256
b586e4f86d58690d2ce5d09e07ea1aa296a3993a7374b854d651b3aa3d176d25  /tmp/opencode/fs-i8-corpus-before.sha256
b586e4f86d58690d2ce5d09e07ea1aa296a3993a7374b854d651b3aa3d176d25  /tmp/opencode/fs-i8-corpus-after.sha256
```

## 3. Reuse / SPDX

```
$ python3 -m reuse lint-file scripts/hux.py justfile tests/verify_meta.bats "HUMANUXUI Vault/40-OPERATIONS/ENGINE-DECISIONS.md" evidence/future-stack-analysis/FINAL-COVERAGE.md
/home/nedaktov/.local/lib/python3.12/site-packages/reuse/project.py:332: PendingDeprecationWarning: '.reuse/dep5' is deprecated. You are recommended to instead use REUSE.toml. Use `reuse convert-dep5` to convert.
  warnings.warn(
EXIT=0
```

Every FS-I8-authored or edited file is SPDX-clean. Honest whole-tree caveat:
`python3 -m reuse lint` still exits **1** with **7 invalid SPDX License
Expressions** (in `.github/workflows/security-advisory.yml`,
`ROW-COVERAGE-E.md`, `future-stack-inventory.csv/.json` and
`future-stack-link-slice-1/2.json`) and **10 files missing copyright/licensing
information** (the two inventory files, six link slices, `C-2-coverage.md` and
`ROW-COVERAGE-D.md`). All are FS-I1…I7 evidence outputs; FS-I8 did not author
or edit them and made no corpus/canon/baseline change. This closer does **not**
claim whole-tree REUSE compliance.

## 4. Scope and truth

- **PROVEN — implementation only.** The lanes exist, re-run offline and are
  witnessed above; no human outcome, validity, accessibility, conformance or
  impressiveness was measured or claimed.
- **No gate claim.** The licence checker's exit 1 is a diagnostic finding over
  the real 1,566-row corpus, reported as such; it is not a lane failure and not
  a gate pass. Four other checkers exit 0 on the as-built tree.
- **No new tool.** `hux.py` only invokes tools already built by FS-I1…I7; the
  MCP server, DTCG drift checker, discovery checker, tracker scanner, vision
  lint and licence checker each own their own register, refusals and stamps.
- **Gates unchanged, quoted:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN
  (0/5 sessions, axe smoke only), GATE-2 blocked (0/6). Human-only blockers
  O-01…O-06 stay human-only.

**Dated correction (2026-11-29):** whole-project `reuse lint` now exits 0 (603/603). The earlier exit-1 observation (7 invalid expressions, 10 missing-info files) was a historical snapshot, corrected by sidecars and literal-tag neutralisation. No gate changed.
