<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER — reverse-engineering integration (RE-I1..RE-I7)

**Reviewer:** TestingRealityChecker (evidence-obsessed, default NEEDS WORK).
**Date:** 2026-11-29 (raw clock: 2026-11-29 13:12:41 UTC). **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **HEAD:** `0aef1d4`.
**Method:** every command below was actually executed in ROOT; outputs are pasted verbatim or faithfully trimmed with the trim shown. No file was edited except this report.
**Report label:** NOT PROVEN — advisory review, not a gate pass, not a conformance/human/measurement claim.

## VERDICT: NEEDS WORK (minor) — integration code is sound; one reviewer-supplied command is mis-aimed

The integration itself passes every one of its own gates and every structural/claim/dependency check. The single failing command in the review brief (`hux_offline_audit.py --site-dir /tmp/hux-pages`, exit 2) is a **wrong-fixture-path error in the review instruction**, not a defect in the integration: the tool correctly fails closed on a directory that was never generated with PWA artifacts, and the same tool passes when pointed at the artifact-bearing directory or via `just verify-reverse`. That mis-aimed command is still recorded as defect **D1** because, as specified, it does not pass. Independently of D1, nothing here advances any gate: GATE-0/GATE-1 are NOT GREEN and GATE-2 is blocked (0/6), so no "production ready" claim is supportable.

No fantasy approval is granted. Estimated effort to clear D1: correct the path in the review checklist (documentation-only), then re-run.

---

## 1. Raw outputs — required RUN commands

| # | Command (all in ROOT) | Expected | Actual | Exit |
| --- | --- | --- | --- | --- |
| 1 | `node --test engine/tests/js/*.test.mjs` | 114/114 | `ℹ tests 114 / ℹ pass 114 / ℹ fail 0 / ℹ skipped 0` | 0 |
| 2 | `python3 -m unittest discover -s engine/tests/python` | 128 OK | `Ran 128 tests … OK` | 0 |
| 3 | `python3 scripts/hux.py verify` | exit 0 | `VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)` | 0 |
| 4 | `bats tests/verify_meta.bats` | 17 ok | `1..17` … `ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)` | 0 |
| 5 | `reuse lint` | exit 0, 477/477 | `Files with copyright information: 477 / 477` … `Files with license information: 477 / 477` … `Congratulations! … compliant with REUSE 3.3` (deprecation warning for `.reuse/dep5` only) | 0 |
| 6 | `python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json` | pass | `E-06 evidence map OK` / `bindings: 29` / `finding references checked: 256` / `rule-ID keys checked: 12` / `binding files cross-checked: … consent-gate-dnt.json, delta-pairing.json` / `source entries cross-checked: 95` / `NOT PROVEN — advisory evidence, not a gate` | 0 |
| 7 | `python3 scripts/hux_infer.py --check` | exit 1, `cloud_fallback=false` | `[hux infer] local_ready=false cloud_fallback=false` / `[hux infer] verdict: NOT READY — no local model/runtime; refuse, do not fall back` / `[hux infer] credentials_read=false network_call=false git_access=false` | 1 (expected) |
| 8 | `python3 scripts/hux_content_id.py evidence/baseline-current.sha256` | hash | `bytes: 8049` / `sha256: b586e4f86d58690d2ce5d09e07ea1aa296a3993a7374b854d651b3aa3d176d25` / `stamp: NOT PROVEN — advisory, not an archival guarantee` | 0 |
| 9 | `python3 scripts/hux_offline_audit.py --site-dir /tmp/hux-pages` | (implicitly CLEAN) | `ERROR: required artifact is missing: /tmp/hux-pages/manifest.webmanifest` / `NOT PROVEN — static offline-shell audit` → **defect D1** | **2** |
| 10 | `python3 scripts/hux_variance.py --command "python3 -c 'print(1)'" --runs 3` | pass | `exit codes agree: YES` / `durations within tolerance: YES` / `verdict: AGREE` / `cli_exit=0` / `NOT PROVEN — advisory` | 0 |
| 11 | `python3 scripts/manifest.py` | exit 0 | `manifest: lines=78 expect=78` | 0 |
| 12 | `python3 scripts/provenance_check.py` | PROVEN | `diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-corpus-after.sha256` / `before_lines=78 after_lines=78` / `PROVENANCE: PROVEN - before and after are byte-identical (empty diff).` | 0 |

### 1b. Diagnostic follow-ups for D1 (read-only)

```
$ ls -la /tmp/hux-pages
  # 153-file static site build (index.html, docs/, research/, psychology-research/ …)
  # NO manifest.webmanifest, NO sw.js  -> source site dir, not an --out dir
$ ls -la /tmp/opencode/hux-pages
  ls: cannot access '/tmp/opencode/hux-pages': No such file or directory
  # hux.py verify / just verify-reverse create this fixture then clean it up on exit
$ python3 scripts/hux_offline_audit.py --site-dir /tmp/hux-pwa-check   # artifact-bearing --out dir
  [hux offline-audit] artifacts present: manifest.webmanifest, sw.js
  [hux offline-audit] checked 96 precache path(s) … RESULT: CLEAN (0 violations)
  NOT PROVEN — static offline-shell audit, not an observed offline reload   EXIT=0
$ just verify-reverse
  … hux infer: refusal check PASS (NOT READY, cloud_fallback=false); NOT PROVEN
  … [hux offline-audit] site_dir=/tmp/opencode/hux-pages … RESULT: CLEAN (0 violations)
  HUX verify-reverse: five incorporated-tool checks passed (report label: NOT PROVEN - offline fixtures)   EXIT=0
$ just verify
  ok 17 P-F1: absent node makes prototype_check fail closed (no pass on SKIP)
  HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)   EXIT=0
```

Conclusion: the audit tool is correct and passes both against the generated `--out` dir and via its own guarded `just` recipe. The brief's `/tmp/hux-pages` is the **source** site; `hux_pwa.py` writes the artifact pair into its `--out` dir (`/tmp/hux-pwa-check`), and the gate recipes build a fresh fixture under `/tmp/opencode/`.

---

## 2. Raw outputs — required CHECK items

| Check | Evidence gathered | Result |
| --- | --- | --- |
| 949-link research inventory + 8 slices | `wc -l evidence/research-link-inventory.csv` = 950 (1 header + 949 data); `tail -n +2 … | wc -l` = **949**; unique URLs = **949**; `evidence/research-slice-{1..8}.json` all present | PASS |
| 8 reverse-engineering reports, 137 innovations | `evidence/reverse-engineering/re-slice-{1..8}.md` all present (8); enumerated counts 18+15+16+19+20+15+15+19 = **137** (verified via summary-table rows, `3.x` sections, `R-01..19`, 20 numbered sections, `Innovation 1..15`, 15-item index, `RE8-01..19`). Also 6 `incorporated-RE-I{1..6}.md` records. | PASS |
| incorporation doc reconciles 137 | `grep -cE '^\| [0-9]+ \| re-slice-'` on `evidence/reverse-engineering-incorporation.md` = **137**; ADOPTED = **10**, PARKED = **127** (10+127=137); §1 count table totals 137; register ends at row `137 … RE8-19`. | PASS |
| 6 adopted records cite real source URLs | All six records carry GitHub source URLs: RE-I1 cookieconsent + privacybadger; RE-I2 guidepup; RE-I3 yjs + syncthing; RE-I4 lighthouse + raw variability.md; RE-I5 transformers.js + vosk-api; RE-I6 kubo + vite-plugin-pwa. Each of these URLs is also cited in the corresponding `re-slice-*.md` (verified by grep — e.g. `GoogleChrome/lighthouse` in 2 re-slices, every other in 1). No URL was invented for the register. (`example.com` / `tracker.example` in RE-I4/RE-I6 are explicit negative-control fixtures, not adoption sources.) | PASS |
| 17 barrel exports with isolated controls | `engine/js/index.js`: 17 default-arm `export` lines (13 pre-existing + `consentGate`, `dntSignal`, `encodeDelta`, `trustedPairing`); `CONTROL_ARMS` frozen object names 17 isolated negative arms; comment + tests confirm Control implementations are NOT re-exported and are mounted only when `data-hux-control` is explicitly true. Node tests confirm negative arms differ from defaults and fail closed. | PASS |
| no paid/proprietary/surveillance dependency | `engine/js/package.json`: `dependencies: {}`, `devDependencies: {}`, no build tool. `engine/python/pyproject.toml`: `dependencies = []`, `dynamic = []`, no build-system stanza/lockfile. No third-party imports in new tools/scripts (stdlib only); no `import socket`/`requests`/`urllib.request`/`fetch`/beacon/analytics in adopted tool code — grep hits are refusal lists, citations and comments only (`hux_variance.py` uses `shell=False`, a read-only executable allowlist, and refuses network/eval tokens). | PASS |
| no positive wow/validated/accessible claim | `\bwow\b` occurrences are denylists (`engine/validate_evidence_map.py FORBIDDEN_TOKENS`), negations ("The 'wow' demand is open"), or external research quotes. Every `validated`/`certified` hit in RE surfaces is a negation (`NOT PROVEN`, "not a validated outcome", "no certification"). `accessible` hits are research quotes or the `getAccessibleName` API name. Zero "wow factor"/"WCAG AA achieved"/"production ready" positive claims. | PASS |
| gates unchanged | Diffs of `tests/verify_meta.bats` (17→23 verify targets, aggregate still excludes verify-live AND verify-reverse) and `engine/validate_evidence_map.py` (5→7 binding files, 6→12 primitives, all cross-checks still "hard non-zero exit … no label is upgraded") are additive only. `scripts/hux.py` adds fixtures + `_run_refusal_check` that fails without `cloud_fallback=false`; no bypass (bats #14/#6 confirm: hux.py has no bypass switch / justfile has no skip flag). `just verify` aggregate unchanged (4 checks). `GATE-STATUS.md`: GATE-0 NOT GREEN, GATE-1 NOT GREEN, GATE-2 blocked 0/6; "Wave 2 may NOT start". `just verify` and `just verify-reverse` both exit 0. | PASS |
| RE-I1..I7 handoffs exist | `HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/RE-I1..RE-I7-handoff.md` present (8,904 bytes) with §1 deliverables, §2 acceptance commands/raw output, §3 honest limits; each of RE-I1..RE-I7 referenced across ≥2 files. | PASS |

---

## 3. Defects / findings

**D1 — reviewer-supplied offline-audit command mis-aimed (LOW; harness/documentation, not integration code).**
`python3 scripts/hux_offline_audit.py --site-dir /tmp/hux-pages` exits **2**: `ERROR: required artifact is missing: /tmp/hux-pages/manifest.webmanifest`. `/tmp/hux-pages` is the source static-site build (no `manifest.webmanifest`/`sw.js`). The generated artifact pair lives in `hux_pwa.py`'s `--out` dir (`/tmp/hux-pwa-check`) or in a fresh `/tmp/opencode/hux-pages` fixture created by `hux.py verify`/`just verify-reverse`. Against `/tmp/hux-pwa-check` the same tool reports `RESULT: CLEAN (0 violations)` exit 0, and `just verify-reverse` passes. **Fix:** change the review checklist command to point at the artifact-bearing dir (or run `just verify-reverse`). The tool's fail-closed behavior on a wrong dir is correct and should not be "fixed".

**O1 — stale note in the handoff (LOW).** `RE-I1..RE-I7-handoff.md` says whole-project `reuse lint` "exits 1 for 13 unlicensed files" (workspace.json + residue slices). Current `reuse lint` exits 0, 477/477 — those `.license` files were added after the handoff was written. Current state is clean; the handoff note is historical, not a live defect.

**O2 — documented prose/count mismatch in re-slice-5 (LOW, already recorded).** re-slice-5 prose says "All 18 innovations" but enumerates 20 numbered sections. The incorporation register explicitly records this and reconciles using the enumerated 20. Recorded, not silently fixed — acceptable.

**O3 — scope label boundary (INFORMATIONAL).** The handoff header says `Status: PROVEN — implementation only` while its report label is `NOT PROVEN`. The qualifier is explicit ("not a gate pass, not a human test, not a measurement, not a conformance claim"). No wow/validated/accessible claim is made, but reviewers should not quote the word "PROVEN" out of context.

No critical or medium defects were found in the integration code itself.

---

## 4. Scope note / realistic certification

- **What was proven:** the RE integration is internally consistent and its own gates are green: 114/114 JS tests, 128 Python tests, `just verify` and `just verify-reverse` exit 0, 137-row reconciliation, 949-link inventory, 17 isolated barrel arms, zero dependencies, zero prohibited claims, gate files additive-only, gates unchanged.
- **What was NOT proven and cannot be claimed here:** the five ported mechanisms are advisory (`NOT PROVEN`) by design — no real AT session, no inference run, no browser offline reload, no human outcome measurement, no certification from volatility. `hux_infer --check` intentionally refuses (exit 1, cloud_fallback=false). Static/offline audits are shape checks, not runtime proof.
- **Quality rating:** B (implementation completeness good; evidence hygiene strong; one review-command path error). **Design implementation level:** Good. **System completeness vs. brief:** ~100% of enumerated checks satisfied except the mis-aimed D1 command.
- **Production readiness:** **NEEDS WORK / NOT CERTIFIABLE** — not because of integration defects, but because D1 must be corrected in the review checklist and, more fundamentally, because GATE-0/GATE-1 are NOT GREEN and GATE-2 is blocked (0/6). No gate was advanced by this review.
- **Re-assessment:** required only after D1's command path is corrected; a clean re-run of that one command would close the only failing item. No code change is required.

**Integration Agent:** TestingRealityChecker (reality-based reviewer)
**Evidence location:** raw outputs in this report; repo fixtures under `evidence/`, `evidence/reverse-engineering/`, `engine/`, `HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/`.

## Dated correction — D1 command path (2026-11-29)

D1 was a reviewer command error, not a tool defect. `hux_offline_audit.py --site-dir /tmp/hux-pages` correctly exits 2 because that directory is the MkDocs source output and contains no PWA artifacts. The tool reports CLEAN against the artifact-bearing `/tmp/hux-pwa-check`, and `just verify-reverse` passes. No code change required; no gate advanced.
