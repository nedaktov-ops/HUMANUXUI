<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER-FINAL-BUILD — final build-session certification review

> **Date:** 2026-11-29 · **Reviewer:** Custom-Recipe Reviewer sub-agent (independent; never the author of what it audits).
> **Authority:** `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`; `PM-EXECUTION-BOARD.md` §4.2/§4.4; `DECISION-FREEZE.md` rows 16/20; `governance/next-steps/01-execution-plan.md` §GATE-1/§GATE-2; `REVIEWER-WAVE1.md` §6 (re-certification mandate).
> **Status of this artefact:** reviewer → PM advisory record. **AI review is advisory only and is never an approval.** Every gate result field remains `NOT PROVEN` until **nedaktov-ops** pastes raw output and a named, non-author human signs.

---

## 1. Executive verdict

# NEEDS WORK

**Scope of the verdict.** The two defects returned by the Wave-1 reviewer are **verified landed** for the files actually in scope:

| Defect | Verdict | Basis (reopened, not trusted) |
| --- | --- | --- |
| **D1** — certification strips on generated views | **VERIFIED LANDED** | `generate_cert_strips.py --check` → `clean=4 affected=0 total=4` (exit 0); four strips present; config holds policy only, every number extracted from the two certified reports; strip values match their source lines. |
| **D2** — line-1 SPDX headers | **VERIFIED LANDED for the 17 named files** | 17 files now carry valid `CC-BY-SA-4.0` + `SPDX-FileCopyrightText` on lines 1–2; header-aware scan of all files prints `[]` for applied invalid identifiers; corpus header-aware scan prints `[]`; 78-file manifest byte-identical. |

**The build session as a whole is NEEDS WORK**, not CERTIFIED:

1. **No gate is green.** GATE-1 has 10 pasted checks; only the strict build is independently provable here. GATE-2 has no artefacts at all. `REVIEWER-WAVE1.md` §6 explicitly forbids calling GATE-1 green on a "fix applied" claim.
2. **D2 scope is narrower than the researcher's recommendation.** `RESEARCH-D2.md` §5.1 recommended one programme-wide remediation (or an explicit dated follow-up) and an `AGENTS.md` §5 amendment. Neither was recorded. ADR-0000.md, docs/hugo-escape-hatch.md and several vault operational docs still have no header; the invalid spaced form still exists as **quoted strings** in two vault docs.
3. **No tool-verified REUSE/SPDX scan exists.** `reuse` is not installed and no `reuse lint-file` output is pasted anywhere, so GATE-1 #8 cannot be certified.
4. **Three untracked files** (`scripts/resolve_live.py`, `evidence/live-report.json`, `evidence/live-report.md`) mean a clean checkout cannot reproduce the live comparison; `resolve_live.py` is not referenced by the justfile or any document.
5. **No fabricated claim found** and **no banned claim found** — this part of the build is honest. See §5.

---

## 2. Raw command outputs (commands executed, not claims read)

### 2.1 Repository state

```
$ git log --oneline
b660630 proof(stage-1): mkdocs strict build 89 pages, zero corpus rewrite
854330d feat(stage-1): evidence gate, canon schema, docs skeleton, watch and licence inventory; baseline re-anchored
1f83d58 chore(stage-0): add deterministic master-table generator; regenerate table
5b415a2 chore(stage-0): normalise psychology filenames to P01-P25; update cross-references
01c1f8e chore(stage-0): bootstrap repo, governance and ADR-0000; 78 corpus files unchanged

$ git status --short
?? evidence/live-report.json
?? evidence/live-report.md
?? scripts/resolve_live.py

$ git remote -v
origin  https://github.com/nedaktov-ops/HUMANUXUI.git (fetch)
origin  https://github.com/nedaktov-ops/HUMANUXUI.git (push)
```

### 2.2 DCO sign-off on every commit

```
$ for c in $(git rev-list --all); do ... grep -qE '^Signed-off-by: ' ...; done
b660630 DCO=YES
854330d DCO=YES
1f83d58 DCO=YES
5b415a2 DCO=YES
01c1f8e DCO=YES
```

All five commit bodies carry `Signed-off-by: nedaktov-ops <nedaktov@gmail.com>` and the author matches. **DCO 1.1 self-sign-off PASS.** Note: this is *not* the independent non-author sign-off GATE-1 #4 requires.

### 2.3 `just --justfile justfile verify` — EXIT 0

```
python3 verify_structure.py
REPORT: NOT PROVEN (offline fixtures)
source=corpus tables (read-only) network=none verification_bypass=none
paths=50 ... domains=25 ... tools=332
50/25/332
expected=50/25/332
GATE: PASS (NOT PROVEN (offline fixtures)) — counts match the evidence lockfile
python3 compare_metadata.py
claims=4 MATCH=4 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0
GATE: PASS (NOT PROVEN (offline fixtures)) — 4 corrected rows verified offline
python3 controls.py
E1=NOT_FOUND ... E2=MISMATCH ... E3=CAUGHT ... E4=NO_MACHINE_ID
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
bats tests/verify_meta.bats
1..3
ok 1 entry point: exactly five fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
EXIT=0
```
Honest label retained (`NOT PROVEN (offline fixtures)`) — no false "certified" claim.

### 2.4 `python3 scripts/controls.py` — EXIT 0

```
E1=NOT_FOUND finding=P03-f09 verdict=NOT_FOUND gate=FAIL :: DOI absent from offline-fixture snapshot — not resolvable offline
E2=MISMATCH finding=P18-f04 verdict=MISMATCH gate=FAIL :: title Jaccard 0.071 < 0.80; author surnames [...] != ['iskander']; year 2014 != 2013
E3=CAUGHT finding=P19-f10/f11 verdict=MISMATCH gate=FAIL :: author surnames ['chen','fan'] != ['fan','guthrie','levinson']
E4=NO_MACHINE_ID finding=P99-no-id verdict=NO_MACHINE_ID gate=FAIL :: no DOI on the claim
CORRECTED P03-f09 MATCH ... P18-f04 MATCH ... P19-f10 MATCH ... P19-f11 MATCH
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures))
EXIT=0
```

### 2.5 `python3 scripts/resolve_live.py --limit 8` — EXIT 0

```
REPORT: LIVE REGISTRY COMPARISON (not a certification gate)
resolver=live (Crossref -> OpenAlex -> Europe PMC) network=live verification_bypass=none contact=evidence@humanuxui.org rate<=4.0/s retries=3 limit=8
claims=4 threshold=0.80 year_tolerance=+/-1
P03-f09 MATCH [PASS] ... P18-f04 MATCH [PASS] ... P19-f10 MATCH [PASS] ... P19-f11 MATCH [PASS]
claims=4 MATCH=4 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=0 requests=8
GATE: PASS (LIVE REGISTRY COMPARISON (not a certification gate))
wrote evidence/live-report.json
wrote evidence/live-report.md
EXIT=0
```
Correctly labelled **"not a certification gate"** — it does not substitute for GATE-1.

### 2.6 Manifest + provenance

```
$ python3 scripts/manifest.py --out /tmp/hux-final.sha256
manifest: lines=78 expect=78
EXIT=0
$ wc -l /tmp/hux-final.sha256
78 /tmp/hux-final.sha256

$ python3 scripts/provenance_check.py evidence/baseline-current.sha256 /tmp/hux-final.sha256
provenance_check: diff -u evidence/baseline-current.sha256 /tmp/hux-final.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
```
**Zero corpus rewrite: PASS.**

### 2.7 README authority sentence

```
$ grep -Fq 'sole build plan' README.md ; echo EXIT=$?
EXIT=0
$ grep -n 'sole build plan' README.md
29:**The ADR is the sole build plan and `fs-*.md` are evidence.**
31:... The sole authoritative build plan is `future-stack/reviews/RECONCILIATION-ADR.md` (v1.0). ... Put plainly: the ADR is the sole build plan; fs-*.md are evidence, not a to-do list. ...
```

### 2.8 Forbidden artefacts

```
$ find . -path ./.git -prune -o \( -type d -name '.github' -o -type f -name '*.lock' \
    -o -type f -name 'package-lock.json' -o -type f -name 'REUSE.toml' \) -print
(no output)
$ git ls-files | grep -Ei '(^|/)\.github/|lock|REUSE\.toml'
(no output)
```
No CI workflow, no lockfile, no `REUSE.toml`. PASS.

### 2.9 `evidence/build-strict.md` (as recorded)

```
build_command: python3 -m mkdocs build --strict --site-dir /tmp/hux-site
tool: python -m mkdocs, version 1.11.3 from ... mkdocs_ng (Python 3.12)
date: 2026-11-29T03:39:23+02:00
exit: 0
built_pages: 89
manifest: lines=78 expect=78
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
```

### 2.10 Independent re-run of the strict build (reviewer, not trusting the log)

```
$ rm -rf /tmp/hux-reviewer-site && python3 -m mkdocs build --strict --site-dir /tmp/hux-reviewer-site
[Material for MkDocs end-of-life warning — recorded, non-fatal]
INFO    -  Cleaning site directory
INFO    -  Building documentation to directory: /tmp/hux-reviewer-site
INFO    -  Documentation built in 5.75 seconds
BUILD_EXIT=0
$ find /tmp/hux-reviewer-site -name 'index.html' | wc -l
88
$ find /tmp/hux-reviewer-site -name '*.html' | wc -l
89
$ find /tmp/hux-reviewer-site -maxdepth 1 -name '*.html'
/tmp/hux-reviewer-site/404.html
$ python3 scripts/manifest.py --out /tmp/hux-reviewer-post.sha256 && \
  diff -u evidence/baseline-current.sha256 /tmp/hux-reviewer-post.sha256
manifest: lines=78 expect=78
DIFF_EXIT=0
```
**Reconciliation:** `built_pages: 89` = 88 `index.html` + 1 `404.html`. The recorded count is accurate under an "all HTML pages" convention; it is **not** 89 content `index.html`s. No fabrication, but the counting convention should be stated in `build-strict.md` to avoid ambiguity. Build exit 0 and zero rewrite independently confirmed.

### 2.11 D1 — certification strips derived by generator

```
$ python3 scripts/generate_cert_strips.py --check
OK       docs/generated/25-domain-finder.md
OK       docs/generated/332-tool-index.md
OK       docs/generated/50-path-finder.md
OK       docs/generated/folklore-register.md
cert-strip check: clean=4 affected=0 total=4 (numbers extracted from certified reports)
EXIT=0
```
Strips sit between `<!-- HUX:CERT-STRIP:BEGIN -->` and `<!-- HUX:CERT-STRIP:END -->`, e.g.:
```
!!! warning "Certification status"
    - **Score:** 154/154 (100%) re-verified at final certification
    - **Date:** 2026-11-28
    - **Sample size:** 118 findings, plus a 36-finding spot-check
    - **Caveat:** unsampled rows not re-audited.
    - **Failed historical gates (kept visible):** 71.0% / 93.2% — research first supervisor audit; psychology first independent evidence audit.
```
`evidence/config.json → audit_strips` contains paths, regexes, labels, joins, caveat and markers **only** — no score/date/sample number. Cross-check of extracted numbers against source:
- `154/154 (100%)` ← `PSYCHOLOGY-FINAL-REPORT.md:25` "FINAL CERTIFICATION: CERTIFIED, 154/154 (100%)"
- `96.4%` (50-path view) ← `research/FINAL-REPORT.md:31` "Independent re-audit (final): 96.4%"
- `118` / `36` ← `PSYCHOLOGY-FINAL-REPORT.md:241,264`
- `71.0%` ← `research/FINAL-REPORT.md:30`; `93.2%` ← `PSYCHOLOGY-FINAL-REPORT.md:23,32`
All match. **D1 PASS — derived, not hand-typed; failed historical gates kept visible.**

### 2.12 D2 — SPDX headers (first two lines reopened)

```
README.md, CONTRIBUTING.md, SECURITY.md, AGENTS.md, LICENSE,
canon/VOCABULARY.md, docs/start-here.md, docs/llms.md,
docs/generated/{25-domain-finder,332-tool-index,50-path-finder,folklore-register}.md,
docs/decisions/0001-licensing.md, docs/user-test/{protocol,round-1-record}.md,
evidence/live-report.md, evidence/watch/report.md:
  line 1: <!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
  line 2: <!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
```
```
$ python3 -c "... applied invalid SPDX headers in first 3 lines of all files ..."
[]                      # zero applied invalid identifiers
$ python3 -c "... files with valid 2-line header ..."
17                      # exactly the 9 missing + 8 invalid files from RESEARCH-D2.md §5
$ python3 -c "... corpus files with SPDX header in first 3 lines ..."
[]                      # zero corpus headers added
```
Note on the raw string search: `grep -rInF 'CC BY-SA-4.0'` returns many hits, but they are (a) prose licence descriptions ("prose CC BY-SA-4.0") in governance/corpus text and (b) quoted examples of the *defect* inside `RESEARCH-D2.md` and `REVIEWER-WAVE1.md`. A header-aware scan — the method the supervisor mandates in `SUPERVISOR-WAVE1.md` §95, because naive grep false-positives on `fs-23.md` prose — finds **zero applied invalid headers**. D2 substantive check PASS; see defect D2-R for the residual scope gap.

---

## 3. Remaining defect list (honest, with severity)

| ID | Severity | Defect | Evidence | Required fix |
| --- | --- | --- | --- | --- |
| **D2-R** | **MEDIUM** | D2 fixed only for the 17 named files. `docs/decisions/ADR-0000.md:1` and `docs/hugo-escape-hatch.md:1` still begin with `#`; several vault operational docs still lack a header. `RESEARCH-D2.md` §5.1 recommended one programme-wide remediation or an explicit dated follow-up — neither is recorded, and `AGENTS.md` §5 was **not** amended to require canonical IDs + both tags. `REVIEWER-WAVE1.md:300` allowed "or an explicit AGENTS.md amendment"; neither branch was taken. | §2.12; file reads | PM records a dated scope decision: either extend the header fix to all non-corpus Markdown (generators/templates first) or amend `AGENTS.md` §5 and log the remainder as an explicit `NOT FIXED` follow-up. Never call this "fixed" while two conventions coexist. |
| **D2-S** | LOW | The invalid spaced form still appears literally in `RESEARCH-D2.md` (as a "forms to reject" example) and `REVIEWER-WAVE1.md` (quoting the old proposed fix). Not applied headers, so header-aware scan is clean; a naive gate scan would still flag them. | §2.12 | Escape or label the strings as quoted examples (e.g. `CC BY\-SA-4.0`) in those two docs, or record that the gate uses the header-aware scan only. |
| **REUSE-1** | **HIGH (gate blocker)** | No tool-verified REUSE evidence. `python3 -m reuse version` → `No module named reuse`; no `reuse lint-file` output pasted in `evidence/` or the vault. `RESEARCH-D2.md` §1.6 says explicitly "Do not call `reuse lint` clean yet". | §2.12, tool probe | Install pinned `reuse==6.3.0`, run `reuse lint-file` on each of the 17 fixed files, paste raw output; keep full-project `reuse lint` marked NOT PROVEN while 78 corpus files are untagged. |
| **UNTRACKED-1** | **MEDIUM** | `scripts/resolve_live.py`, `evidence/live-report.json`, `evidence/live-report.md` are untracked and unreferenced by `justfile` or docs. A clean checkout cannot reproduce the live comparison; GATE-1 #1 ("green on a clean checkout") is therefore not literally met. | §2.1, §2.5, grep for `resolve_live` returns nothing | Commit all three with DCO sign-off and add a documented recipe/target, or delete them and revert to the offline-only gate. |
| **COUNT-1** | LOW | `built_pages: 89` does not state that the 89th page is `404.html` (88 content `index.html`). Accurate but ambiguous. | §2.9–2.10 | Add a counting-convention line to `evidence/build-strict.md`. |
| **GATE-ID-1** | LOW | Gate numbering is inconsistent across sources: `01-execution-plan.md` lists user test as GATE-1 #7, while `PM-EXECUTION-BOARD.md` crosswalk §7 maps W1-A08 (docs) to #7. This makes "blocked at #7" ambiguous. | `01-execution-plan.md:213` vs `PM-EXECUTION-BOARD.md:162` | PM issues one authoritative numbered gate checklist and updates the crosswalk. |

**No fabricated claim found.** Every strip number resolves to a source line; the 89-page count resolves to 88 + 404; the live resolver is labelled "not a certification gate"; all gate results that cannot run say `NOT PROVEN`.

**No banned claim found.** All occurrences of "wow", "accessible", "validated", "certified" in root/docs are negations, inherited-certified descriptions with date+sample+caveat, or definitions of a floor (e.g. `docs/start-here.md:52`, `docs/llms.md:36`, `ADR-0000.md:73`, `README.md:37`). No new certification badge, no hosted REUSE badge, no "HTTP 200 means true" claim. PASS.

### External research questions (only if PM deploys an RF fleet under board §4.3)

None of the above **requires** web research to fix — they are tool-install, scope-decision and commit-hygiene actions. If PM nonetheless wants fresh external confirmation, the bounded questions are:

- **RQ-1 (SPDX list currency):** As of 2026-11-29, is `CC-BY-SA-4.0` still a current (non-deprecated) short identifier on the SPDX License List, and is the programme's cited v3.29.0 (2026-09-16) still the latest release? — *Answer needed only to satisfy the quarterly re-check in `0001-licensing.md` §D-1.3; `RESEARCH-D2.md` §3.2 already tool-verified the identifier.*
- **RQ-2 (REUSE behaviour):** Does `reuse lint-file` 6.3.0 exit 0 on a single-file Markdown probe with the exact two-line header used here, and does full-project `reuse lint` necessarily fail while untagged corpus files exist? — *Already answered in `RESEARCH-D2.md` §4 cases C/F and §1.6; this is a local install action, not fleet work.*
- **RQ-3 (copyright holder):** What exact `SPDX-FileCopyrightText` holder string has been ratified by LEG/PM? — *Internal human ratification (`RESEARCH-D2.md` §3.5 flags it as a gap); not answerable by web research, and no person or legal entity may be invented.*

Research fleet RF-1/RF-2/RF-3 is **not triggered**: no defect needs an external implementation or a scope/false-positive adjudication.

---

## 4. Exactly what blocks GATE-1 and GATE-2

### GATE-1 — 10 checks, all raw outputs pasted to board, no "accessible"/"validated"/new badge

Source: `governance/next-steps/01-execution-plan.md:213`. **Status: NOT GREEN. 1 of 10 fully provable here.**

| # | Check | Status | Blocker |
| --- | --- | --- | --- |
| 1 | `just verify` green on clean checkout | **PARTIAL** | Exit 0 confirmed (§2.3) but labelled `NOT PROVEN (offline fixtures)` by design, and clean-checkout condition fails because of three untracked files (§2.1). |
| 2 | planted errors caught + negative controls failing | **EVIDENCE PRESENT** | `controls.py` E1–E4 fail as specified, 4/4 corrected match (§2.4). Needs pasting to board by nedaktov-ops. |
| 3 | ≥80% floor computed and printed | **NOT PROVEN** | Inherited reports print 96.4% and "all ten files clear 80%" (`research/FINAL-REPORT.md:31,225`), but no fresh ≥80% computation was run or printed in this build session. |
| 4 | independent non-author sign-off | **BLOCKED** | All reviewers/supervisors are AI sub-agents; named PM/IA/LEG holders are `[NAMED HUMAN — to be confirmed]`; only DCO self-sign-off exists (§2.2). AI review is advisory only. |
| 5 | random spot-check ≥36 logged | **NOT PROVEN** | Inherited 36-finding spot-check is in `PSYCHOLOGY-FINAL-REPORT.md:264`; no fresh gate artefact/log was produced in this session. |
| 6 | MkDocs build with zero corpus rewrite | **PASS (independently re-run)** | Exit 0, 89 HTML pages (88 + 404), manifest diff empty (§2.10). |
| 7 | user test completed with fixes | **BLOCKED** | `docs/user-test/round-1-record.md:10,283` = `RESULT: NOT PROVEN`; all five sessions `NOT RUN`. Protocol exists; test does not. |
| 8 | SPDX/REUSE scan clean incl. instrument licences | **BLOCKED** | No `reuse` installed, no `lint-file` output, no clean scan (§2.12, defect REUSE-1). Header-aware scan is a partial substitute, not the gate. |
| 9 | watch cron first report | **BLOCKED** | `evidence/watch/report.md:8` = `Status: TEMPLATE — rows below are pinned fixture state, not live checks`; `:10` = `Result: NOT PROVEN until nedaktov-ops pastes raw --dry-run output here`. |
| 10 | backlog cleared | **BLOCKED** | No gate artefact showing research §8 backlog (112 WEAK + 47 short tables) cleared; board rows remain `ASSIGNED / NOT STARTED`. |

**Hard blocker recap for GATE-1:** #4 (non-author human sign-off), #7 (user test), #8 (REUSE scan), #9 (watch report), #10 (backlog), plus #1/#3/#5 proving gaps. `REVIEWER-WAVE1.md:336` also requires the D1 strip fix and D2 fix to be re-certified by reopening files — done here for D1/D2 scope, but D2-R (scope/AGENTS.md amendment) is still open. **GATE-1 stays NOT PROVEN.**

### GATE-2 — 6 checks, programme exit

Source: `governance/next-steps/01-execution-plan.md` §GATE-2. **Status: NOT GREEN. All 6 blocked.** No Wave 2 tree exists (`invention/`, `tools/`, `patterns/` absent; no IA certificate, no quarterly review found). GATE-1 is not green, so Wave 2 **may not start** (`DECISION-FREEZE.md:17`, `PM-EXECUTION-BOARD.md:17`).

| # | Check | Status | Blocker |
| --- | --- | --- | --- |
| 1 | four HIGH domains each IA-certified | **BLOCKED** | No G1–G4 domain documents, no IA certificates. |
| 2 | three patterns measured with published data | **BLOCKED** | No calm-completion / honest-wait / consent-symmetry specs or measurements. |
| 3 | three original tools shipped with passing tests | **BLOCKED** | No dark-pattern lint, real-AT protocol run, or calm instrument artefact. |
| 4 | quarterly review completed | **BLOCKED** | No signed quarterly review. |
| 5 | certification gate green on every phase | **BLOCKED** | GATE-1 not green (above). |
| 6 | no banned-class tool adopted | **UNPROVEN** | Cannot be certified until Wave 2 tool inventory exists; no banned tool is present today. |

The "wow"/generative claim may **not** be made until GATE-2 with measurement attached (`DECISION-FREEZE.md:48`, `ADR-0000.md:73`). No such claim is present, which is correct.

---

## 5. Recommended order of work (minimum to change the verdict)

1. Close **REUSE-1**: install pinned `reuse==6.3.0`, paste `reuse lint-file` output for the 17 files, keep full-project lint honestly `NOT PROVEN`.
2. Close **GATE-1 #4/#7/#9/#10** with named non-author sign-off, an executed user-test record, a real watch `--dry-run` paste, and a backlog diff. These are human/nedaktov-ops acts; no agent may self-approve them.
3. Close **D2-R** with one dated PM scope decision (extend headers programme-wide *or* amend `AGENTS.md` §5 and log the remainder as `NOT FIXED`).
4. Close **UNTRACKED-1**: commit the three files with DCO sign-off and wire a justfile target, or remove them from the working tree.
5. Then re-run `just verify`, the strict build, the manifest diff and the header-aware scan, and paste all raw output. **Re-assessment required after these fixes — "fix applied" is never proof.**

---

**Integration reviewer:** Custom-Recipe Reviewer (independent, advisory)
**Assessment date:** 2026-11-29
**Evidence location:** `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-FINAL-BUILD.md`; raw outputs reproduced in §2
**Executive verdict:** **NEEDS WORK** — D1 and scoped D2 verified landed; GATE-1 NOT PROVEN (1/10); GATE-2 blocked (0/6)
**Re-assessment required:** YES — after the five remediations above
