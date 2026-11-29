<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER-COMPONENTS.md — independent review of the GitHub-component incorporation work

**Verdict: CERTIFIED** — *for the incorporation work only*. All 11 mandated commands were
re-run independently and exited 0; all 10 CHECK items were satisfied against files on
disk. Three minor, non-blocking defects are recorded below (one is a stale, conservative
documentation claim; two are operational/scope notes). This is **not** a product, gate,
accessibility, outcome or production-readiness certification — the work itself is stamped
`NOT PROVEN — advisory evidence, not a gate`, and the gates are unchanged.

**Reviewer:** TestingRealityChecker (independent reviewer subagent).
**Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **HEAD:** `56c0102`.
**Method:** every command below was executed in the project root; output was captured to
`/tmp/reviewer-components-raw/` and is reproduced verbatim (abridged only where noted).
Nothing in this report was taken from another agent's assertion without a fresh re-run.

---

## 1. Scope note (read this before the verdict)

This review certifies exactly one thing: that the X-1..X-7 incorporation work did what it
claims — six GitHub mechanisms were re-derived locally in stdlib/offline code, each
cites a real source repo URL, no dependency/product/service was vendored, no paid or
surveillance dependency was added, shipped code makes no network requests, the barrel
exposes 13 primitives with controls isolated, gates were not advanced, and the tests are
green.

Explicitly **out of scope**: GATE-0/1/2 status (unchanged — GATE-0 GREEN *caveated*, GATE-1
NOT GREEN, GATE-2 blocked 0/6), human testing (0/5 volunteer sessions), accessibility
conformance (axe remains SMOKE ONLY), energy measurement (model estimate only), PWA
runtime verification (generated offline shell only), and any "wow"/validated/accessible
claim. No such claim is made here. No gate was run or advanced by this review.

---

## 2. Mandatory commands — raw outputs

### 2.1 `node --test engine/tests/js/*.test.mjs` → EXIT=0

```
✔ soundBudget negative arm is maximal/manipulative; default arm never is (0.869829ms)
✔ write -> readBack round trip prefers IndexedDB and returns exact bytes (8.253229ms)
✔ namespaces isolate bytes across instances sharing one driver (1.089129ms)
✔ fallback order is IndexedDB, then localStorage, then memory (1.066979ms)
✔ prefer reorders backends; an unknown preference is ignored (0.61687ms)
✔ async-only drivers are not treated as available by the sync contract (0.85825ms)
✔ failure path: both durable backends unavailable still round-trips in memory, isolated (0.91553ms)
✔ pair satisfies the synchronous verifiedCompletion contract without a false done (1.310897ms)
✔ invalid inputs and corrupt payloads fail loudly instead of silently passing (1.66996ms)
✔ symmetricConsent default: value first, unchecked, equal weight, reversible (3.40605ms)
✔ symmetricConsent negative arm is pre-checked/asymmetric; default arm never is (0.56304ms)
✔ verifiedCompletion default: done only after exact write + read-back (3.065222ms)
✔ verifiedCompletion negative arm is optimistic; default arm is never false-done (0.410338ms)
✔ waitQuality default: objective latency and retrospective rating are separate records (2.450685ms)
✔ waitQuality default: rating is asked only after completion (0.633003ms)
✔ waitQuality is deterministic and rejects malformed inputs safely (3.400245ms)
✔ waitQuality negative arm fakes progress and asks early; default does neither (0.85917ms)
ℹ tests 88
ℹ suites 0
ℹ pass 88
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 568.868296
```
**88/88 PASS** as specified.

### 2.2 `python3 -m unittest discover -s engine/tests/python` → EXIT=0

```
..........................................................................
----------------------------------------------------------------------
Ran 74 tests in 10.411s

OK
```
**74 OK** as specified.

### 2.3 `python3 scripts/hux.py verify` → EXIT=0

Tail of captured output (all invoked steps exited 0; each component step self-labels
`NOT PROVEN`):

```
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
[hux] VERDICT: all invoked checks exited 0; NOT PROVEN (offline fixtures)
```

### 2.4 `bats tests/verify_meta.bats` → EXIT=0

```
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
```
**17 ok** as specified — including the negative/fail-closed arms, which is the evidence
that matters.

### 2.5 `reuse lint` → EXIT=0

```
/home/nedaktov/.local/lib/python3.12/site-packages/reuse/project.py:332: PendingDeprecationWarning: '.reuse/dep5' is deprecated.
# SUMMARY
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 417 / 417
* Files with license information: 417 / 417
Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
```
**417/417 files compliant, EXIT=0.** (See DEFECT D-1 — two evidence docs still claim
exit 1.)

### 2.6 `python3 scripts/hux_engine.py stats` → EXIT=0

```
{
  "audit_verdict": {"CONFIRMED": 119, "DOWNGRADED": 4, "PARTIAL": 504},
  "canon_version": "1.0.0",
  "confidence": {"HIGH": 323, "LOW": 20, "MEDIUM": 284},
  "findings": 627,
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "replication_status": {"CONTESTED": 55, "ESTABLISHED_MYTH_CORRECTION": 6,
    "FAILED_REPLICATION": 9, "META_ANALYSIS": 51, "REPLICATED": 71, "SINGLE_STUDY": 435},
  "repo_audit_verdict": {"WEAK": 1566},
  "repo_link_status": {"UNVERIFIED": 1566},
  "repos": 1566,
  "verbs": {"act": 101, "behave": 99, "feel": 139, "interact": 81, "react": 69, "think": 437}
}
```

### 2.7 evidence-map validator → EXIT=0

`python3 engine/validate_evidence_map.py --map engine/evidence-map.json --findings
canon/data/findings.jsonl --rules engine/python/hux_engine/rules.json`

```
NOT PROVEN — advisory evidence, not a gate
NOTE: binding-file drift cross-check: ENFORCED against 5 files (78 source entries, 0 drift finding(s))
NOTE: rule-ID cross-check: ENFORCED against engine/python/hux_engine/rules.json (12 rule IDs)
E-06 evidence map OK
version: 0.1.0
bindings: 25
finding references checked: 222
rule-ID keys checked: 12
binding files cross-checked: attention-sound.json, wait-recovery.json, wayfinding-locale.json, consent-effect.json, mergeable-state.json
source entries cross-checked: 78
consolidated primitive keys: consentEffect, informationScent, localeReadiness, mergeableState, protectedAttention, recoveryGuarantee, soundBudget, waitQuality
section 1.1 seeds resolved: 39
verbatim canon fields: confidence/replication_status/audit_verdict/source_provenance
NOT PROVEN — advisory evidence, not a gate
```

### 2.8 `python3 scripts/hux_sbom.py` → EXIT=0

```
[hux sbom] CycloneDX-lite component inventory (advisory)
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
[hux sbom] status: inventory parsed
[hux sbom] counts: components=18 license_texts=4 dep5_stanzas=1 violations=0
...
COMPONENT | name=jspsych/jsPsych | licence_id=MIT | source_lane=code | spdx_status=VERIFIED | blocked=NO | ship=yes
COMPONENT | name=ggml-org/llama.cpp | licence_id=MIT | source_lane=code | spdx_status=VERIFIED | blocked=NO | ship=yes
... (remaining 16 rows are BLOCKED/REVIEW, ship=no) ...
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
```
Only two `ship=yes` rows, both MIT/VERIFIED; **zero BLOCKED components with ship=yes**.

### 2.9 `python3 scripts/hux_energy.py --bytes 1024` → EXIT=0

```
NOT PROVEN — estimate, not measurement; advisory, not a gate
[hux energy] estimate, not measurement; no meter was read
[hux energy] model=hux.byte-energy.linear version=1.0.0
[hux energy] bytes=1024
[hux energy] J_PER_BYTE=5e-09 G_CO2E_PER_KWH=494
[hux energy] energy_j=5.12e-06 energy_wh=1.422e-09 co2e_g=7.03e-10
NOT PROVEN — estimate, not measurement; advisory, not a gate
```

### 2.10 `python3 scripts/hux_pwa.py --site-dir /tmp/hux-pages --out /tmp/hux-pwa-check` → EXIT=0

Fixture `/tmp/hux-pages` **is present** (verified by `ls -la`), so this is a real run, not a
NOT PROVEN-by-absence report.

```
NOT PROVEN — generated offline shell, not a verified PWA
[hux pwa] site_dir=/tmp/hux-pages out=/tmp/hux-pwa-check
[hux pwa] precached 96 local page(s):
[hux pwa]   404.html
[hux pwa]   index.html
[hux pwa]   ... (96 local pages, all under the fixture root) ...
[hux pwa] wrote /tmp/hux-pwa-check/manifest.webmanifest
[hux pwa] wrote /tmp/hux-pwa-check/sw.js
[hux pwa] cache-only worker: no network fallback, no remote URL
NOT PROVEN — generated offline shell, not a verified PWA
```
**No network fallback, no remote URL** — confirms the advisory CLI makes no requests.

### 2.11 manifest 78 + provenance → CONFIRMED

`evidence/github-link-inventory.json`: `{"count": 1109, "links": {…1109 entries…}}`.
Provenance rows across the five binding files, counted by walking `source_provenance`:

```
attention-sound.json source_provenance rows: 18
consent-effect.json source_provenance rows: 9
mergeable-state.json source_provenance rows: 5
wait-recovery.json source_provenance rows: 26
wayfinding-locale.json source_provenance rows: 20
TOTAL source-provenance rows: 78
```
This matches the validator's independently enforced `source entries cross-checked: 78` /
`0 drift finding(s)`. `evidence/manifest.json` was read: it is the `hux-evidence-manifest-v1`
fixture lockfile labelled `NOT PROVEN (offline fixtures)` with four SHA-256 fixture pins.

---

## 3. CHECK-item verification

| # | Required check | Result | Evidence |
| --- | --- | --- | --- |
| 1 | 1109-link inventory exists | **PASS** | `github-link-inventory.json` `count=1109`, `links` map length 1109; `.csv` twin present |
| 2 | 8 slice analyses, ≥12 components each | **PASS** | slice-1=16, 2=14, 3=14, 4=14, 5=17, 6=15, 7=14, 8=16 (counted `### N`, table rows, `## C-NN`, `### C-NN`, `### C8-NN`) |
| 3 | `component-incorporation.md` lists 6 adopted components with real source URLs | **PASS** | §3 table: X-1..X-6 each with `https://github.com/…` URLs (contrastcap-mcp, automerge, yjs, FAZ-Cookie-Manager, scancode-toolkit, licensee, Ackee, vite-plugin-pwa, if) |
| 4 | Every new primitive/binding/tool cites its source repo URL | **PASS** | `mergeable-state.js` (automerge, yjs), `consent-effect.js` (FAZ + `SOURCE_URL`), both bindings' `mechanism_sources`/`source_url`, `contrast.py`, `hux_sbom.py`, `hux_ledger.py`, `hux_pwa.py`, `hux_energy.py` all cite URLs |
| 5 | No paid/proprietary/surveillance dependency added | **PASS** | `engine/js/package.json` `dependencies: {}`, `devDependencies: {}`; no lockfile/node_modules; adopted sources are open-source mechanisms only; hosted/telemetry/AGPL paths explicitly excluded in registers |
| 6 | No network in shipped code except advisory CLIs that make no requests | **PASS** | Grep for `urlopen/urllib.request/requests./httpx/socket./fetch(/XMLHttpRequest/WebSocket/sendBeacon/.post(` in the 7 new files → NONE. Only network-capable file is pre-existing `scripts/resolve_live.py` (commit `99c4cd2`, advisory live resolver, not shipped, not invoked by `hux verify`) |
| 7 | 13 barrel exports, controls isolated | **PASS** | `index.js` has exactly 13 primitive re-exports + names-only `CONTROL_ARMS`; `barrel.test.mjs` asserts `PRIMITIVES.length===13`, `Object.keys(barrel)` deep-equals primitives+`CONTROL_ARMS`, and no key ends in `Control` |
| 8 | No "wow"/validated/accessible positive claim | **PASS** | Grep found only negations ("no wow/100×/accessible/validated/conformance claim", "not a validated outcome") and technical uses ("validated columns", "validated relative paths") |
| 9 | Gates unchanged | **PASS** | `GATE-STATUS.md`: GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked 0/6; X-07 handoff states "Gates unchanged"; no gate file modified by this work |
| 10 | X-01..X-07 handoffs exist | **PASS** | All seven present in `HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/` with 60–147 lines each and pasted raw output; X-07 spot-checked |

---

## 4. Defects and observations

**D-1 (minor, documentation accuracy — should fix).** `evidence/component-incorporation.md`
§5 and `X-07-handoff.md` header both state: *"Whole-project `reuse lint` remains exit 1 for
pre-existing gaps (4 invalid SPDX expressions and 11 unlicensed files, all outside this
work)."* Fresh re-run shows the opposite: `reuse lint` **EXIT=0**, `Invalid SPDX License
Expressions: 0`, `417/417` files licensed, compliant with REUSE 3.3. The SPDX sidecars
landed at 13:41, after the two documents were written (13:37/13:38), so the claim is stale.
It errs in the conservative direction (understating quality) and invalidates no gate — but
the evidence record is factually wrong against the current tree and should be corrected to
"exit 0, 417/417, 0 violations" with a date.

**D-2 (operational, by design — document it).** The new `just verify-components` aggregator
is fail-closed and **exits 1 with no environment configured**:
`HUX-GATE-PWA: HUX_PWA_SITE_DIR is empty; PWA check is fail-closed`. With
`HUX_PWA_SITE_DIR=/tmp/hux-pages HUX_PWA_OUT=/tmp/hux-pwa-check` it exits 0 and prints
`HUX verify-components: four component checkers passed`. The other three guards also
fail closed on missing scripts. This is correct fail-closed behavior, not a bug — but the
X-07 handoff does not show a passing `verify-components` invocation or state the two
required env vars, so a reader may reasonably expect it to be zero-config.

**D-3 (scope, transparency).** The incorporation deliverables are **uncommitted** in the
working tree: 14 modified tracked files plus ~40 untracked new files (`engine/js/primitives/
{mergeable-state,consent-effect}.js`, both bindings, the five tool/test files, the eight
slice JSONs, the ten analysis/handoff docs, the inventory). The docs' "Cost: 0. No git write"
is literally true (no commit was made) but could be misread as "nothing changed on disk."
This is a handoff-readiness note, not a correctness defect.

**Benign discrepancy (honestly handled).** The task brief described "122 candidate
components"; §1 of `component-incorporation.md` counts 120 from the registers and records
the two-figure difference instead of inventing entries. No action required.

---

## 5. Certification and limits

**Overall verdict: CERTIFIED** — the incorporation work is complete, internally
consistent, source-attributed, dependency-free, network-free in shipped code, and
independently re-verified green (11/11 commands, 10/10 CHECK items). The three defects
above are non-blocking documentation/operational corrections.

**Not certified:** production readiness, GATE-0/1/2, accessibility conformance, human
outcomes, any energy/PWA runtime measurement, or any "wow"/validated claim. Everything
remains `NOT PROVEN — advisory evidence, not a gate`; GATE-1 NOT GREEN and GATE-2 0/6 are
unchanged. First implementations normally need 2–3 revision cycles; this one is a
well-evidenced *advisory incorporation*, not a shipped product.

**Evidence location:** raw command output in `/tmp/reviewer-components-raw/`; source
evidence in `evidence/component-incorporation.md`, `evidence/component-analysis/`,
`evidence/github-link-inventory.{json,csv}`, `evidence/github-slice-1..8.json`, and
`HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/X-01..X-07-handoff.md`.

**Re-assessment required:** after D-1 (and optionally D-2/D-3) is corrected in the evidence
documents; no re-assessment of gates is implied.

**Integration Agent:** TestingRealityChecker (independent reviewer)
**Assessment date:** 2026-11-29
