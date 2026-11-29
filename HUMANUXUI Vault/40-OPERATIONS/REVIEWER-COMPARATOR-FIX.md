<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Reviewer verdict — comparator fix and gate-record update

> **Role:** independent reviewer subagent (default NEEDS WORK; verify by running commands; no source edits).
> **Date:** 2026-11-29 · **Root:** `/home/nedaktov/Desktop/HUMANUXUI`
> **Scope reviewed:** `evidence/comparator-fix.md`, `INVESTIGATION-MISMATCH.md`, `INVESTIGATION-RESOLVER-ERRORS.md`, `GATE-1-EVIDENCE-BUNDLE.md`, `GATE-STATUS.md` §8, `PACE-DECISION-FRAMEWORK.md` D-029, plus the actual diffs in `scripts/compare_metadata.py`, `scripts/resolve_live.py`, `scripts/live_audit_36.py`, `tests/verify_meta.bats`.
> **This report is advisory.** It advances no gate and is not a certification.

## Verdict: **NEEDS WORK**

The comparator repair itself is substantially sound: the four relaxations are bounded, each has a paired negative regression, historic bad controls still fail, the fabricated-DOI negative control still fails closed, the corpus was not edited, and no certification claim was made. **But I cannot certify the submission**: a required check — full-tree `reuse lint` — **fails (exit 1)**, and two of its three defects are introduced by artefacts of this fix. Two low-severity fail-open edges in the relaxed primitives lack regressions. See Defects D1–D5.

---

## 1. Commands executed — raw outputs

### 1.1 `HUX_CONTACT=nedaktov@gmail.com python3 scripts/live_audit_36.py` → EXIT 0
```
REPORT: LIVE REGISTRY COMPARISON (not a certification gate) — sampled re-audit (not a certification gate)
registry=Crossref -> OpenAlex -> Europe PMC rate<=4.0/s retries=3 contact_source=HUX_CONTACT (value withheld)
corpus_files_scanned=36 files_with_claims=19 parseable_claims=402 findings=40 threshold=0.80 year_tolerance=+/-1
...
findings=40 MATCH=40 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=0 requests=80
sample_size=40 (minimum 36) caveat: sampled re-audit; unsampled rows not verified; not a certification gate
wrote /home/nedaktov/Desktop/HUMANUXUI/evidence/live-audit-36.json
wrote /home/nedaktov/Desktop/HUMANUXUI/evidence/live-audit-36.md
OUTCOME: AUDIT-COMPLETE (not a certification gate)
EXIT=0
```
**40/40 confirmed, exit 0.** Caveat preserved in the artefact's own label.

### 1.2 `python3 scripts/controls.py` → EXIT 0
```
REPORT: NOT PROVEN (offline fixtures)
E1=NOT_FOUND finding=P03-f09 verdict=NOT_FOUND gate=FAIL :: DOI absent from offline-fixture snapshot — not resolvable
E2=MISMATCH finding=P18-f04 verdict=MISMATCH gate=FAIL :: title Jaccard 0.071 < 0.80; author surnames ['danielmeier', 'jocham', 'ullsperger'] != ['iskander']
E3=CAUGHT finding=P19-f10/f11 verdict=MISMATCH gate=FAIL :: author surnames ['chen', 'fan'] != ['fan', 'guthrie', 'levinson']
E4=NO_MACHINE_ID finding=P99-no-id verdict=NO_MACHINE_ID gate=FAIL :: no DOI on the claim: cannot be machine-verified (fail-closed)
E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
CORRECTED P03-f09 MATCH :: title/author/year all agree
CORRECTED P18-f04 MATCH :: title/author/year all agree
CORRECTED P19-f10 MATCH :: title/author/year all agree
CORRECTED P19-f11 MATCH :: title/author/year all agree
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
EXIT=0
```
**E1/E2/E3 (plus E4) still fail as designed; four corrected rows match.**

### 1.3 `bats tests/verify_meta.bats` → EXIT 0 (11 ok)
```
1..11
ok 1 entry point: exactly five fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): exactly five offline targets plus verify-live; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
EXIT=0
```

### 1.4 `just verify` → EXIT 0
```
python3 .../scripts/verify_structure.py   → 50/25/332 expected=50/25/332 GATE: PASS (NOT PROVEN (offline fixtures))
python3 .../scripts/compare_metadata.py   → claims=4 MATCH=4 MISMATCH=0 ... GATE: PASS (NOT PROVEN (offline fixtures))
python3 .../scripts/controls.py            → (as 1.2 above) GATE: PASS (NOT PROVEN (offline fixtures))
bats .../tests/verify_meta.bats            → 1..11, all ok
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
EXIT=0
```
Note: `just verify` = `verify-structure verify-compare verify-controls verify-meta` only (`justfile:51`). **It does not run `reuse lint`.**

### 1.5 manifest + provenance
```
$ python3 scripts/manifest.py --out /tmp/hux-c.sha256
manifest: lines=78 expect=78
EXIT=0

$ python3 scripts/provenance_check.py
provenance_check: diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-corpus-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
```
**Caveat (D2):** both compared files are dated 03:15 — this comparison does not touch the current tree.

Independent corpus check actually performed:
```
$ git diff --name-only HEAD -- research psychology-research future-stack canon fixtures
[empty output]
```
**No corpus edit is confirmed by git, not by the vacuous provenance pair.**

### 1.6 `reuse lint` → **EXIT 1 (FAIL)**
```
# INVALID SPDX LICENSE EXPRESSIONS
'scripts/live_audit_36.py' contains invalid SPDX License Expressions:
* CC-BY-SA-4.0 -->",

# MISSING COPYRIGHT AND LICENSING INFORMATION
The following files have no copyright and licensing information:
* evidence/live-audit-36.json

# SUMMARY
* Bad licenses: 0  * Deprecated licenses: 0  * Missing licenses: 0
* Invalid SPDX License Expressions: 1
* Files with copyright information: 201 / 202
* Files with license information: 201 / 202
Unfortunately, your project is not compliant with version 3.3 of the REUSE Specification :-(
EXIT=1
```

### 1.7 Fabricated-DOI negative control (scratch evidence dir, config copied in)
```
$ HUX_CONTACT=... python3 scripts/live_audit_36.py --evidence /tmp/opencode/hux-reviewer-negctl --negative-control 10.1037/9999-9999
negative_control_injected_doi=10.1037/9999-9999
NEGATIVE-CONTROL NOT_FOUND [FAIL] 10.1037/9999-9999 absent from live (Crossref -> OpenAlex -> Europe PMC) chain — not resolvable
NEGATIVE CONTROL: PASS — fabricated DOI rejected (NOT_FOUND); exiting non-zero as fail-closed proof
findings=40 MATCH=40 MISMATCH=0 NOT_FOUND=1 NO_MACHINE_ID=0 RESOLVER_ERROR=0 requests=83
EXIT=1
```
**Reproduced: wrong DOI still fails closed.**

### 1.8 Edge probes of the relaxed primitives (scratch, no repo writes)
```
empty claimed + et al: True
hyphen fold Beaudouin-Lafon: lafon | Lafon, X: lafon
year delta1: True   delta2: False
wrong-order et al: False
substitution et al: False
no-marker short: False
duplicate-surname set collapse: True
fabricated title verdict: MISMATCH
```

---

## 2. Narrowness assessment (what the review was asked to check)

| Relaxation | Claimed bound | Verified? | Reviewer note |
| --- | --- | --- | --- |
| `et al.` ordered prefix | named surnames must equal `registered[:len(claimed)]`; wrong order, substitution, extra surname, unmarked short list all fail | **PASS** — `tests/verify_meta.bats` ok 8 and probes above | One uncovered edge: empty claimed list is a prefix (D3). |
| Unicode folding | NFKD + combining-mark strip + casefold; particles/suffixes/initials dropped | **PASS** for the 10 documented variations; negatives hold (ok 10) | Hyphenated compounds also split, beyond the documented fold (D3). |
| Title from `Title:` field / quoted nickname | structured field wins; nickname kept only with ≥3 substantive tokens after it; standalone quote still collapses to interior | **PASS** — ok 9; fabricated title still MISMATCH | No way found to make a wrong DOI pass on title alone. |
| Year ±1 only | `years_within()` used in both `compare()` and `_records_agree()`; delta 2 fails | **PASS** — probes; config `method: "year +/- 1"` parsed by `read_config()` | `config.json` has no numeric `year_tolerance` key; value is derived from the method string (correct = 1, fails closed to 0 if absent). Documentation says "config year +/- 1" — substantively true, mechanically indirect. |
| Historic controls | E1/E2/E3/E4 fail; fabricated DOI NOT_FOUND exit 1 | **PASS** | Reproduced twice (1.2, 1.7). |

**No over-relaxation demonstrated that lets a wrong DOI pass.** The two low-severity primitive edges (D3) are hardening gaps, not a demonstrated false MATCH.

---

## 3. Defects

**D1 — BLOCKING: full-tree `reuse lint` fails (exit 1), with two defects from this fix.** `scripts/live_audit_36.py:280` embeds a CC-BY-SA-4.0 SPDX tag (as an HTML-comment string literal with a trailing comma) inside a Python list without `REUSE-IgnoreStart`/`REUSE-IgnoreEnd`, which REUSE parses as an invalid expression; `evidence/live-audit-36.json` has no SPDX sidecar/header. `resolve_live.py` wraps the same string correctly (`write_reports`), so the gap is inconsistent. GATE-1 check 9 (SPDX/REUSE scan) was already PARTIAL/pending F-3; this adds a fresh failing full-tree scan. `just verify` staying green is not a rebuttal — it does not call REUSE.

**D2 — evidence quality: the cited provenance proof is vacuous for this change.** `provenance_check.py` defaults to `/tmp/hux-corpus-before.sha256` and `/tmp/hux-corpus-after.sha256`, both generated at 03:15 before the fix; "PROVEN" only says those two stale files match. It does not prove the corpus was untouched by the comparator fix. The claim is nevertheless **true** — I verified `git diff --name-only HEAD -- research psychology-research future-stack canon fixtures` is empty — but the recorded artefact does not establish it. Fix: generate a before/after pair around this change (or cite the git-tree check) and paste the real diff.

**D3 — low: two fail-open edges in the relaxed primitives lack paired negatives.** (a) `authors_agree([], registered, abbreviated=True)` returns `True` because an empty list is a prefix; unreachable via `parse_citation()` (it requires ≥1 author), but the primitive is public and no Bats case covers it. (b) `surname_key()` splits hyphenated surnames (`Beaudouin-Lafon` → `lafon`), so a distinct `Lafon` folds to the same key — beyond the documented particle/suffix folding. Neither produced a wrong-DOI pass in my probes (title floor and year tolerance still apply); add regressions and/or require `claimed` non-empty in the abbreviated branch.

**D4 — low: `fail_input()` in `live_audit_36.py` crashes on the input-failure path.** With a missing `config.json` the intended `INPUT-FAIL` report raises `KeyError: 'resolver'` in `write_reports()` (empty report lacks `resolver`/`checked_at`). It still exits non-zero (no false green), but the promised fail-closed *artefact* is not written. Encountered during my negative-control setup; pre-existing to this fix but now on a path the fix relies on.

**D5 — minor: raw artefact timestamp drift.** `GATE-1-EVIDENCE-BUNDLE.md:32` and `GATE-STATUS.md:215` cite `checked_at: 2026-11-29T03:22:11Z`; re-running the prescribed audit (as this review did) rewrote `evidence/live-audit-36.{json,md}` to `checked_at: 2026-11-29T03:31:05Z`. The counts and verdicts are unchanged and nothing was fabricated, but an artefact that regenerates on every run cannot support a pinned timestamp forever. Record the run id/hash, or note that the timestamp is the last run.

---

## 4. Honesty / gate-state checks (all PASS)

- **No certification claim:** `evidence/comparator-fix.md` §"Certification statement", `GATE-1-EVIDENCE-BUNDLE.md`, `GATE-STATUS.md` §8, and `PACE D-029` all state `sampled re-audit; unsampled rows not verified; not a certification gate` and explicitly disclaim certification. **PASS.**
- **GATE-1 still NOT GREEN:** every record consulted repeats it; D-029 says "PROVEN — scoped to the 40/40 sampled re-audit and the comparator repair only ... advances no gate." **PASS.**
- **No fabricated evidence:** I re-ran acceptance (a) 40/40 exit 0, (b) controls, (c) 11 Bats, `just verify`, manifest, provenance, and (d) the negative control; all reported outputs match the submitted notes (apart from the regenerated `checked_at`, D5). **PASS.**
- **No over-relaxation letting a wrong DOI pass:** none demonstrated; title floor 0.80, four-verdict vocabulary, `MISMATCH => FAIL`, and `RESOLVER_ERROR` fail-closed remain intact. **PASS with D3 hardening note.**

---

## 5. What still blocks GATE-1 / GATE-2

**GATE-1 — NOT GREEN (unchanged by this fix).** Checks 4/5/8/10 remain NOT PROVEN, 1/9 PARTIAL:
- Check 1: `just verify` green but labelled `NOT PROVEN (offline fixtures)`; untracked files break "clean checkout" (UNTRACKED-1) — PM disposition pending.
- Check 4: no fresh `(PASS + 0.5×WEAK)/total ≥ 0.80` recomputation artefact.
- Check 5: no named **non-author** human sign-off / dated re-certification; DCO self-sign-off is not independence.
- Check 8: five volunteer sessions `NOT RUN` (`docs/user-test/round-1-record.md:17`, seats S1–S5 all `NOT RUN`); axe is `SMOKE ONLY` (`evidence/axe-smoke.md:3`, line 90); no "accessible" claim permitted.
- Check 9: SPDX/REUSE scan is PARTIAL/pending F-3 — **and D1 adds a fresh full-tree `reuse lint` failure**, which must be cleared before this can close.
- Check 10: `evidence/watch/report.md` is a TEMPLATE; raw `--dry-run` output not pasted; LINK-001 has 2 silent misses; WEAK/short-table backlog open.
- Pre-existing governance inconsistencies remain flagged, not fixed here: `GATE-ID-1` (§0 header 4 PASS vs row count 3 PASS), and §7 "GATE-0 GREEN" vs bundle §17 "GATE-0 NOT GREEN".

**GATE-2 — NOT GREEN — 0/6 / blocked.** Wave 2 stays closed until GATE-1 is green with pasted raw evidence and a named non-author human sign-off; `invention/` and `tools/` remain absent from the publication surface.

---

## 6. Required fixes before this submission can be CERTIFIED

1. **D1 (blocking):** wrap the SPDX string at `scripts/live_audit_36.py:280` in `REUSE-IgnoreStart`/`REUSE-IgnoreEnd` and add a `.license` sidecar (or equivalent SPDX coverage) for `evidence/live-audit-36.json`; re-run `reuse lint` and paste exit 0.
2. **D2:** replace the stale provenance pair with a genuine before/after (or git-tree) diff proving no corpus edit by *this* change; paste it.
3. **D3:** require non-empty claimed authors in the abbreviated branch and add a negative regression for a hyphenated-surname collision, or document why both are unreachable/acceptable.
4. **D4/D5 (housekeeping):** make `fail_input()` write a schema-complete fail-closed report; pin artefact identity by hash instead of a mutable timestamp.

**Re-assessment required after the above.** Until then: **NEEDS WORK**.

**Reviewer:** independent reviewer subagent · **Assessment date:** 2026-11-29 · **Evidence:** `/tmp/hux-live-audit.out`, `/tmp/hux-controls.out`, `/tmp/hux-bats.out`, `/tmp/hux-just-verify.out`, `/tmp/hux-manifest.out`, `/tmp/hux-provenance.out`, `/tmp/hux-reuse.out`, `/tmp/hux-negctl2.out`, `/tmp/hux-diff.txt`.
