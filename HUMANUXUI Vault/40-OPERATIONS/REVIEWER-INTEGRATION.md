<!--
SPDX-License-Identifier: CC-BY-SA-4.0
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
-->

# REVIEWER-INTEGRATION — review of integration agents P-1 .. P-3

**Role:** Integration reviewer (adversarial). Default posture NEEDS WORK; every
claim below was re-run by this reviewer, not taken from an agent report.
**Date:** 2026-11-29
**ROOT:** `/home/nedaktov/Desktop/HUMANUXUI`
**Scope reviewed:** the uncommitted integration deliverables — new `scripts/hux.py`,
`scripts/prototype_check.py`, `scripts/site_check.py`, evidence JSONs, the three
new `justfile` recipes and the `tests/verify_meta.bats` additions.

## VERDICT

**OVERALL: NEEDS WORK.** The verification contract itself is sound: every
required command exited 0 with raw output matching the recorded evidence, no
skip/bypass switch, no fabricated pass, no validity/wow/accessible claim, no
credential, prototypes remain labelled, and a negative control this reviewer
executed genuinely failed (exit 1). The checkers explicitly do **not** certify
any gate. NEEDS WORK is held for the concrete defects in §4 — chiefly that the
deliverables are uncommitted and the handed-off `site_check.py` invocation is
incomplete (exits 2 as written). **Nothing here advances GATE-1 or GATE-2.**

## 1. Commands executed (raw output)

All run from ROOT unless noted. Exit codes captured explicitly.

### 1.1 `python3 scripts/prototype_check.py` → exit 0
```
PROTOTYPE CHECK — unvalidated-artefact guardian (labels + safety only)
root: /home/nedaktov/Desktop/HUMANUXUI
node: /home/nedaktov/.local/share/mise/installs/node/24/bin/node v24.22.3
[PASS] calm-completion: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
[PASS] honest-wait: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
[PASS] consent-symmetry: banner=ok no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
SUMMARY: 3/3 prototypes pass; 0 fail
EXIT=0
```
Matches `evidence/prototype-check.json` (`3/3`, `0 fail`, `skipped_checks: []`).

### 1.2 `python3 scripts/site_check.py --site-dir /tmp/hux-pages` → exit 2 (see defect D2)
```
usage: site_check.py [-h] --site-dir SITE_DIR --root ROOT [--json JSON_OUT]
site_check.py: error: the following arguments are required: --root
EXIT=2
```
Re-run with the required `--root`:
```
site: /tmp/hux-pages
root: /home/nedaktov/Desktop/HUMANUXUI
pages: 97
prototype_pages: 3
leaked_files: 0
strip_pages: 4
  front_door: OK
  prototypes: OK
  certification_strips: OK
  leaked_files: OK
  tracking_tokens: OK
VERDICT: PASS
EXIT=0
```
Matches the expected `97/3/0/4` and `evidence/site-check.json`.
`/tmp/hux-pages` holds 153 files, built 2026-11-29 06:29.

### 1.3 `python3 scripts/hux.py doctor` → exit 0
```
[hux] doctor
[hux] report label: NOT PROVEN (offline fixtures)
[hux] doctor python3: AVAILABLE version=Python 3.12.15
[hux] doctor node: AVAILABLE version=v24.22.3
[hux] doctor just: AVAILABLE version=just 1.59.0
[hux] doctor mkdocs: AVAILABLE version=python -m mkdocs, version 1.11.3 ...
[hux] doctor reuse: AVAILABLE version=python -m reuse, version 6.3.0
[hux] doctor: all five tools reported; no install attempted
EXIT=0
```

### 1.4 `python3 scripts/hux.py verify` → exit 0
Runs `just verify` (four offline gates), then `prototype_check.py`; all steps
exited 0. Key lines:
```
verify_structure.py ... 50/25/332 expected=50/25/332 GATE: PASS (NOT PROVEN (offline fixtures))
compare_metadata.py ... claims=4 MATCH=4 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 GATE: PASS
controls.py ... controls=4 corrected_match=4/4 GATE: PASS
bats tests/verify_meta.bats ... 1..16 (all ok)
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
[hux] step just verify: EXIT=0
[hux] step prototype_check.py: EXIT=0
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
EXIT=0
```
Note: `verify` does **not** run the site check unless `--site-dir` is passed.
This is by design and disclosed; it is not a hidden omission.

### 1.5 `python3 scripts/hux.py status` → exit 0
Quotes 27 gate lines verbatim; recomputes nothing. Authoritative current line:
```
> **CURRENT (read §10 before §2):** GATE-0 is **GREEN (caveated)**; GATE-1 is **NOT GREEN**; GATE-2 is **blocked (0/6)**. ...
```
and repeatedly: `GATE-1 — NOT GREEN` (0/5 volunteer sessions `NOT RUN`, axe
`NOT PROVEN (smoke only)`), `GATE-2 — blocked (0/6)`, Wave 2 scoped exception
with non-negotiables (a)–(g). `GATE-STATUS.md` is **unmodified** in git.

### 1.6 `bats tests/verify_meta.bats` (standalone) → 16 ok, exit 0
```
1..16
ok 1 entry point: exactly five fail-closed verify targets, no skip or hidden workflow
...
ok 14 P-3 (i): hux.py has no bypass switch and exposes exactly four subcommands
ok 15 P-3 (ii): missing site directory fails closed in hux verify and verify-site
ok 16 P-3 (iii): corrupted prototype copy fails verify-prototypes twice
EXIT=0
```

### 1.7 `reuse lint` → exit 0
```
# SUMMARY
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 256 / 256
* Files with license information: 256 / 256
Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
EXIT=0
```
(Count had already moved 241 → 249 → 256 as evidence/spdx files landed; this
run is read-only and does not close GATE-1 check #9.)

### 1.8 manifest + provenance → exit 0 / exit 0
```
$ python3 scripts/manifest.py --out /tmp/hux-i.sha256
manifest: lines=78 expect=78
MANIFEST_EXIT=0
$ python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/hux-i.sha256
provenance_check: diff -u evidence/baseline-current.sha256 /tmp/hux-i.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
PROV_EXIT=0
```
The 78-file certified corpus is byte-identical to the baseline: **no corpus edit**.

## 2. justfile review — the three new recipes

Diff adds exactly three invocable recipes (`verify-prototypes`, `verify-site`,
`hux-status`) plus two fail-closed guards (`_guard-prototypes`, `_guard-site`).
The offline `verify` aggregate remains byte-for-byte intact:
```
verify: verify-structure verify-compare verify-controls verify-meta
```
- **No skip flag / bypass:** grep for `skip` in `justfile` → 0 lines. No
  `|| true`, `--skip`, `--bypass`, `continue-on-error`, `force-success` or
  `verification_bypass=true` in `hux.py`, `prototype_check.py`, `site_check.py`
  or the new recipes. (`prototype_check.py` has a `SKIPPED` *status* for a
  missing node, explicitly reported as `SKIP` / "NOT PROVEN", never a pass —
  see defect D3.)
- **No hidden workflow file:** `.github/workflows/` contains only the
  pre-existing `mirror-codeberg.yml` (sanctioned Stage 1 wiring, commit
  `02e1bf2`); no workflow file is added, modified or untracked by these agents.
- **No corpus edit:** `git diff --name-only` = `justfile`,
  `tests/verify_meta.bats` only; manifest/provenance confirms 78/78 identical.
- The extra checkers are deliberately **not** dependencies of the `verify`
  aggregate, so no checker result can silently replace one of its four targets.

## 3. CHECK list results

| Check | Result | Evidence |
| --- | --- | --- |
| No fabricated pass | PASS | Every recorded JSON verdict matched an independent re-run (§1.1, §1.2). Strip values re-derived from certified reports by `site_check.py`; `certification_strips: ok`. |
| No validity / wow / accessible claim | PASS | `prototypes/index.md` explicitly: "No 'wow', '100×', 'accessible', 'validated' or conformance claim is made here." READMEs repeat `UNVALIDATED / NOT PROVEN`; `readme_claims: ok` on all three. |
| No credential | PASS | Scan for `secrets.`, `ghp_/gho_/github_pat_`, `AKIA`, private-key headers, `password=`, `api_key=`, token literals in all new files → no matches. |
| Prototypes remain labelled | PASS | All three `index.html` carry first-content literal `UNVALIDATED PROTOTYPE — NOT A CLAIM`; `site_check` `unlabelled: []`. |
| GATE-1 NOT GREEN / GATE-2 blocked unchanged | PASS | `hux status` verbatim quotes; `GATE-STATUS.md` unmodified. |
| Negative controls genuinely re-runnable | PASS | Reviewer-executed control below (exit 1); Bats test #16 re-ran a corrupted prototype twice (both non-zero). |

### 3.1 Reviewer-executed negative control (banner removal)
```
$ rm -rf /tmp/hux-neg && mkdir -p /tmp/hux-neg/prototypes && cp -R prototypes/. /tmp/hux-neg/prototypes/
before: banner count in consent-symmetry/index.html = 1
$ sed -i '/UNVALIDATED PROTOTYPE — NOT A CLAIM/d' /tmp/hux-neg/prototypes/consent-symmetry/index.html
after:  banner count = 0
$ python3 scripts/prototype_check.py --root /tmp/hux-neg
[PASS] calm-completion: banner=ok ...
[PASS] honest-wait: banner=ok ...
[FAIL] consent-symmetry: banner=FAIL no_network_urls=ok no_tracking=ok node_check=ok control_arm_gating=ok readme_claims=ok
SUMMARY: 2/3 prototypes pass; 1 fail
NEG_EXIT=1
```
The guardian genuinely detects a removed label and fails closed. This was run
by the reviewer on a copy; the certified tree was not touched.

## 4. Defects found

- **D1 (blocking for adoption): deliverables are uncommitted.** `git status`
  shows `M justfile`, `M tests/verify_meta.bats` and eight untracked files
  (`scripts/hux.py`, `scripts/prototype_check.py`, `scripts/site_check.py`,
  `.license`, two evidence JSONs + sidecars). None is staged or committed at
  HEAD `9d2515b`. A checker that is not in the tree cannot be relied on by a
  self-hosted runner and is not covered by the provenance baseline.
- **D2 (real interface defect): handed-off `site_check.py` command exits 2.**
  `python3 scripts/site_check.py --site-dir /tmp/hux-pages` fails because
  `--root` is mandatory. The task's/entry-point's documented one-liner and the
  CLI disagree. Use `--root /home/nedaktov/Desktop/HUMANUXUI`, or give `--root`
  a default, or fix the handoff text. (The `just verify-site` recipe passes
  `--root` correctly; `hux.py verify --site-dir ...` also passes it.)
- **D3 (latent, not observed): `prototype_check.py` can print "3/3 pass" with
  exit 0 while two checks are SKIPPED.** If `node` is absent, `node_check` and
  `control_arm_gating` are marked `SKIPPED`, `overall` is PASS unless a check
  is FAIL, and the headline still reads `3/3 prototypes pass`. The JSON does
  disclose `skipped_checks`, but a reader of the headline alone could mistake
  a static-only run for a full pass. Node was present here, so no skip occurred;
  recommend making any SKIP drive a non-zero or a distinct "NOT PROVEN" headline.
- **D4 (test-strength note, no live failure): Bats test #14 is titled "exposes
  exactly four subcommands" but only asserts that `doctor/verify/build/status`
  appear in `--help`.** A fifth hidden subcommand would not be caught. The
  reviewer ran `hux.py --help` and confirmed the actual set is exactly those
  four, so there is no present violation — tighten the assertion if the title
  is to be trusted.
- **D5 (documentation scope): "exactly five fail-closed verify targets" in Bats
  test #1 is now stale** — the same file's test #4 says "seven offline targets
  plus verify-live" (eight `verify*` recipes total). Cosmetic provenance drift,
  not a gate failure.

## 5. What remains blocked (unchanged by this review)

- **GATE-1 — NOT GREEN.** Five volunteer sessions `NOT RUN`; axe-core
  `NOT PROVEN (smoke only)`; named non-author IA sign-off outstanding. The new
  checkers are label/safety guards, not evidence and not a certification.
- **GATE-2 — blocked (0/6).** Wave 2 stays under the scoped construction
  exception; no measurement, no "wow"/"100×"/"accessible"/"validated" claim.
- **GATE-0 — GREEN (caveated)** — unchanged; not re-certified here.
- This review wrote only this report file; it ran no gate, claimed no green,
  committed nothing, edited no corpus, and handled no credential.

**Integration reviewer:** RealityIntegration (adversarial, evidence-gated)
**Evidence base:** raw outputs in §1 and §3.1; `evidence/prototype-check.json`,
`evidence/site-check.json`, `evidence/baseline-current.sha256`.
**Re-assessment required:** after D1 (commit) and D2 (invocation) are fixed;
GATE-1/GATE-2 remain closed regardless of these deliverables.
