<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER-CONSTRUCTION — construction fleet review (2026-11-29)

> **Reviewer:** Custom-Recipe Reviewer (construction wave, C-01 … C-07). **Default verdict: NEEDS WORK.**
> **Method:** every result below was re-run and read on the HOST by this reviewer; no agent output, confidence label, "fix applied" note or handoff assertion was accepted as proof. Source of truth: `CONSTRUCTION-PLAN.md` §1–§4, `CONSTRUCTION-EXCEPTION.md` §1–§5, `GATE-STATUS.md` §12, `01-CUSTOM-RECIPE-REVIEWER.md`. AI review is advisory only and is never an approval.
> **ROOT:** `/home/nedaktov/Desktop/HUMANUXUI`. Raw outputs are pasted verbatim below. Status vocabulary: `PASS / PARTIAL / NOT PROVEN`.

---

## 0. Verdict

**NEEDS WORK.** The six delivered artefacts are individually correct, honestly labelled, and free of banned classes, corpus rewrite, fabricated measurement and gate overclaim. **Certification is blocked by missing mandated evidence**, not by artefact logic: the seven code-agent handoffs (`VAULT/30-EVIDENCE/reviews/handoffs/C-01…C-07-handoff.md`) and the supervisor value-check file (`VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md`) do not exist on disk, so the reviewer cannot cross-check raw acceptance output against a handoff, and the mandatory supervisor→reviewer sequence (including the C-07 scope ruling) is not evidenced. Per `CONSTRUCTION-PLAN.md` §4.3(i)/(iii), a gate/packet cannot close on reviewer inspection alone. The artefacts stay `UNVALIDATED PROTOTYPE — NOT A CLAIM` / `NOT PROVEN`; no gate was run or advanced.

- **Artefact correctness:** PASS (7/7 checks, deep interaction checks included).
- **Process/evidence completeness:** FAIL (D1, D2 below).
- **GATE-1:** NOT GREEN (0/5 sessions `NOT RUN`; axe `NOT PROVEN (smoke only)`). **GATE-2:** blocked (0/6). Unchanged.

---

## 1. Raw outputs (all re-run by this reviewer)

### 1.1 Syntax — `node --check` on each app.js
```
$ node --version
v24.22.3
$ for f in prototypes/calm-completion/app.js prototypes/honest-wait/app.js prototypes/consent-symmetry/app.js; do node --check "$f"; echo "EXIT=$?"; done
--- calm-completion/app.js ---   EXIT=0
--- honest-wait/app.js ---       EXIT=0
--- consent-symmetry/app.js ---  EXIT=0
```
PASS.

### 1.2 External URLs / analytics / claim strings in prototypes
```
$ grep -RniE 'https?://|analytics|telemetry|gtag|google-analytics|googletagmanager|cdn\.|unpkg|jsdelivr' prototypes/
# every hit is a negation or a source comment: "no analytics", "no tracking", "no network",
# "no external asset", or the literal acceptance-grep line in a README. No live URL.
$ grep -RniE 'wow|100×|100x|accessible|validated|conformance|achieved|certified' prototypes/
# every hit is "unvalidated", "not a claim", "no ... claim", "design floor only", or a
# negated gate statement. No affirmative claim.
$ grep -RniE 'by continuing you agree|pre-?checked|cookie wall' prototypes/
# consent-symmetry/app.js:192,197,208-209,215,218,231; styles.css:139; README.md:24,32
# — all inside the labelled ?arm=control arm or explicit negations. Default arm clean.
```
PASS.

### 1.3 Dark-pattern lint on seeded fixtures
```
$ python3 tools/dark_pattern_lint.py --fixtures tools/fixtures/dark_pattern_seeded --json /tmp/hux-lint-reviewer.json
dark-pattern seeded self-check
python: 3.12.15
--- findings (18 total) ---   [12 rules across the five families; see JSON]
--- per-fixture expectation check ---
positive/disguised_ads.html  expected=['DP-AD-001','DP-AD-002'] found=same OK
positive/hustle.html         expected=['DP-HUSTLE-001','DP-HUSTLE-002','DP-HUSTLE-003'] found=same OK
positive/nagging.html        expected=['DP-NAG-001','DP-NAG-002'] found=same OK
positive/obstruction.html    expected=['DP-OBS-001','DP-OBS-002'] found=same OK
positive/sneaking.html       expected=['DP-SNEAK-001','DP-SNEAK-002','DP-SNEAK-003'] found=same OK
negative/clean_checkout.html expected=[] found=[] OK
negative/clean_consent.html  expected=[] found=[] OK
negative/clean_content.html  expected=[] found=[] OK
negative/clean_prompt.html   expected=[] found=[] OK
negative/clean_wait.html     expected=[] found=[] OK
summary: positives 5/5 matched, negatives 5/5 with zero findings
RESULT: SEEDED SELF-CHECK OK (all expectations met)
EXIT=0
```
JSON fields `rule_id`, `severity`, `file`, `line`, `snippet` all present in all 18 findings. `EXPECT:` declarations were verified to live **in the fixture files** (line 4 of each of the 10 fixtures), not hardcoded to the tool's own output:
```
positive/disguised_ads.html:4: EXPECT: DP-AD-001, DP-AD-002
positive/hustle.html:4:        EXPECT: DP-HUSTLE-001, DP-HUSTLE-002, DP-HUSTLE-003
positive/nagging.html:4:       EXPECT: DP-NAG-001, DP-NAG-002
positive/obstruction.html:4:   EXPECT: DP-OBS-001, DP-OBS-002
positive/sneaking.html:4:      EXPECT: DP-SNEAK-001, DP-SNEAK-002, DP-SNEAK-003
negative/*.html:4:             EXPECT: NONE   (5 files)
```
PASS: five families caught, zero false positives on negatives, and **no claim about any prototype** (`tools/dark_pattern_lint.README.md:12,98-104` explicitly disclaims product-surface scans, scores and results).

### 1.4 Calm instrument self-test
```
$ python3 tools/calm_instrument/calm_instrument.py --self-test
SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN
UNVALIDATED — NOT A CLAIM
calm_instrument 0.1.0 — self-test on embedded SYNTHETIC sentinels only
No file is read. No participant-derived value is produced.
S1-best-case: expected 75.7 | got 75.7 | PASS
S2-worst-case: expected 17.1 | got 17.1 | PASS
S3-mid-case:  expected 46.4 | got 46.4 | PASS
3/3 sentinel wiring checks passed.
These are arithmetic wiring checks, NOT validation of the instrument.
SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN
UNVALIDATED — NOT A CLAIM
EXIT=0

$ python3 tools/calm_instrument/calm_instrument.py --score
usage: calm_instrument.py [-h] [--score FILE] [--self-test]
calm_instrument.py: error: argument --score: expected one argument
EXIT=2
```
PASS. `find tools/calm_instrument -type f` = exactly `calm_instrument.py`, `LICENCE-NOTE.md`, `README.md` — no participant data file.

### 1.5 mkdocs.yml YAML + nav diff
```
$ python3 -c "import yaml; d=yaml.safe_load(open('mkdocs.yml')); print(list(d.keys()))"
['site_name','site_description','site_url','docs_dir','site_dir','use_directory_urls',
 'theme','plugins','markdown_extensions','exclude_docs','not_in_nav','validation','nav','extra']
EXIT=0        (PyYAML 6.0.3)

$ git diff mkdocs.yml
@@ -114,6 +114,8 @@ nav:
       - ADR-0000: docs/decisions/ADR-0000.md
       - User-test protocol: docs/user-test/protocol.md
+  - Unvalidated prototypes (construction exception):
+      - Prototypes and tools index: prototypes/index.md
```
PASS: exactly two added nav lines; `exclude_docs` untouched (`/tools/`, `/HUMANUXUI Vault/`, `/invention/` remain excluded).

### 1.6 Banner literal (`UNVALIDATED PROTOTYPE — NOT A CLAIM`, em dash U+2014)
```
YES  prototypes/{calm-completion,honest-wait,consent-symmetry}/index.html   (first content in body)
YES  prototypes/{calm-completion,honest-wait,consent-symmetry}/README.md
YES  prototypes/index.md
YES  tools/calm_instrument/{README.md,LICENCE-NOTE.md}
no   prototypes/*/app.js, prototypes/*/styles.css     (source, not rendered DOM — not required)
no   tools/dark_pattern_lint.README.md                (see D4)
no   tools/real_at_protocol/{README,protocol,session-log-template,guidepup-runbook}.md (see D4)
```
PASS where the plan requires it (rendered DOM + prototype index/README files).

### 1.7 real-AT protocol — no filled session rows
```
$ grep -RniE 'NOT RUN|participant|session|transcript|validated with AT|WCAG AA achieved|5/5|human first|npm install|node_modules|package-lock' tools/real_at_protocol/
```
All five seats S1–S5 in `protocol.md:22-26`, all five in `session-log-template.md:16-20` and all per-task rows `:37-39,49-53,81-87,95,104` are `NOT RUN` or `[blank]`. Every "validated with AT"/"WCAG AA achieved"/"human first"/"npm install"/"node_modules" hit is inside an explicit prohibition (e.g. `guidepup-runbook.md:12,14,21`; `protocol.md:12,70,81`; `README.md:27-29,31`). No participant name, no transcript, no filled row. PASS.

### 1.8 prototypes/index.md item count
```
$ grep -cE '^[0-9]+\. ' prototypes/index.md
6
```
Items: 1 calm completion, 2 honest wait, 3 consent symmetry, 4 dark-pattern lint, 5 real-AT scaffold, 6 calm instrument — all `UNVALIDATED / NOT PROVEN`. PASS.

### 1.9 Manifest + provenance
```
$ python3 scripts/manifest.py --out /tmp/hux-c-reviewer.sha256
manifest: lines=78 expect=78
MANIFEST_EXIT=0
$ diff -u evidence/baseline-current.sha256 /tmp/hux-c-reviewer.sha256
DIFF_EXIT=0
baseline: 78 lines; generated: 78 lines
$ python3 scripts/provenance_check.py --before evidence/baseline-current.sha256 --after /tmp/hux-c-reviewer.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
```
PASS — no corpus rewrite.

### 1.10 REUSE
```
$ reuse lint
* Bad licenses: 0  * Deprecated licenses: 0  * Licenses without file extension: 0
* Missing licenses: 0  * Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT  * Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 239 / 239
* Files with license information: 239 / 239
Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
REUSE_EXIT=0
```
PASS.

### 1.11 Banned-class / fabrication / gate-claim scans
```
$ git status --porcelain
 M GATE-STATUS.md ; M OWNER-DECISIONS.md ; M PACE-DECISION-FRAMEWORK.md ; M mkdocs.yml
?? CONSTRUCTION-EXCEPTION.md ; ?? CONSTRUCTION-PLAN.md ; ?? PUBLISH-RECIPE.md ; ?? prototypes/ ; ?? tools/
$ find . -name package-lock.json -o -name yarn.lock -o -name pnpm-lock.yaml -o -name package.json -o -name node_modules -o -name '*.db' -o -name requirements\*.txt     # → none
$ find .github -type f        # → .github/workflows/mirror-codeberg.yml (pre-existing, commit 02e1bf2, sanctioned in GATE-STATUS §10 — NOT introduced by construction)
$ grep third-party imports in tools/*.py tools/calm_instrument/*.py
tools/calm_instrument/calm_instrument.py:20:from decimal import Decimal, ROUND_HALF_UP   # stdlib only
$ grep -RniE 'GATE-[12][^.]{0,30}(green|pass)|certif(y|ied)' <new+modified files>
# → only negations: "not green", "not a claim", "no ... claim", "blocked", "certified labels unchanged" (finding-map headers).
```
`GATE-STATUS.md` header still reads: **GATE-0 GREEN (caveated); GATE-1 NOT GREEN; GATE-2 blocked (0/6)**. No construction artefact claims otherwise. PASS.

---

## 2. Deep interaction verification (reopened source, not agent assertions)

| Packet | Named interaction | Verdict and evidence (file:line) |
|---|---|---|
| **C-01 calm completion** | Save verified before "done" | `app.js:35-42` `writeToStore`; `:44-50` `readFromStore`; `:54-59` `verifiedSave` = write **and** `readFromStore() === value`; `:96-101` done shown **only** after `verifiedSave(value)` returns true; `:80-84` empty note never saved. Focus to heading `:73`; single polite live region `index.html:33`; exactly 3 factual statements `index.html:38-42`; explicit user stop `:43` / `app.js:104-107`. Control arm `app.js:8,28-33,86-93` (early done + deferred write) reachable only via `?arm=control`, visibly labelled, never default. Reduced-motion `styles.css:146-152`, transitions 120 ms (`:104,129`). **PASS** |
| **C-02 honest wait** | Progress strings derived from state | `app.js:22-32` `STEP_LABELS`/`STATUS_LABELS` keyed by `step.id`/`step.status`; `:110-133` `render()` derives every visible string from state; `:125-129` progress = `totalCompleted()/TOTAL_UNITS` (real work items), never a timer; `:82-90` real deterministic checksum work; `:135-162` step advances only when `step.completed >= workUnits`; `:100-108` elapsed from `performance.now()`. Cancel `:179-192` clears timer, marks `cancelled`, zeroes counts/checksum, clean restart; keyboard Escape `:257-264`. The only `setInterval` is `:212` inside `startControl()`, wired only when `arm === 'control'` (`:251-253`, `:240-241`); default arm uses `setTimeout` solely as a yield, not as progress. Control fake bar `:194-232`, labelled, non-default. **PASS** |
| **C-03 consent symmetry** | Equal prominence/clicks, real withdrawal | `index.html:58-59` both buttons `class="decision-btn"`; one listener `app.js:156-169`; one click each, no confirm. Two separate checkboxes `index.html:48,52` with **no** `checked` attribute; consent hidden until value shown (`app.js:145`, `index.html:42`). Withdrawal `app.js:118-127,171-178` one click, same panel, immediate real effect (deletes `localStorage` key, hides extra figures via `:88-101`); `manage` `:180-188` reopens reflecting the user's own choices. Control arm `app.js:190-246` accept-heavy, pre-checked, "by continuing you agree"/cookie-wall, unequal prominence, built **only** if `isControl`; visibly labelled. `styles.css:98-112` only one `.decision-btn` rule (no accept/reject-specific rule). **PASS** |
| **C-04 lint** | Five families, no prototype claim | `README.md:51-64` rule table covers nagging/obstruction/sneaking/hustle/disguised-ads plus the named concrete checks; self-check re-run above; `README.md:12,98-104` disclaims product-surface scans/scores/results. **PASS** |
| **C-05 AT scaffold** | Scaffold, not run | Seats S1–S5 by role only, all `NOT RUN`; blank transcript; no install; dignity stop and negative control present; every claim-string hit is a prohibition. **PASS** |
| **C-06 calm instrument** | Proxy, not validated; sentinel only | `calm_instrument.py:4-6,27,29,252` stamps and proxy caveat; self-test re-run above; no data file; `--score` refuses missing file (EXIT 2). **PASS** |
| **C-07 integration** | Index + one nav entry + recipe | `prototypes/index.md` 6 items with banner and `NOT PROVEN`; nav diff two lines; `PUBLISH-RECIPE.md:45-89` contains both exact commands and the "recipe only / agent does not run" boundary (`:6-14,45`); `exclude_docs` unchanged; no build or git run by any agent (git status shows only untracked files/modified docs). Supervisor scope ruling **still absent** (see D2). **PARTIAL** |

---

## 3. Defect list (exact file/line and fix)

### D1 — HIGH (certification blocker): code-agent handoffs absent
- **Evidence:** `find . -iname '*handoff*'` returns only `HANDOFF-ZERO-BUDGET.md` and `HANDOFF-BUILD.md` (pre-existing, `40-OPERATIONS/`). The mandated directory `VAULT/30-EVIDENCE/reviews/handoffs/` **does not exist**; `VAULT/30-EVIDENCE/` contains only `SOURCE-INDEX.md` (+ `.license`).
- **Why blocking:** `CONSTRUCTION-PLAN.md` §2 acceptance for C-01–C-07 each ends "handoff artefact pasted"; §3.6 requires `VAULT/30-EVIDENCE/reviews/handoffs/<AGENT-ID>-handoff.md`; §4.3(i) requires raw command output pasted into the vault. Two READMEs already promise these files: `prototypes/calm-completion/README.md:47` ("recorded in the handoff note for this packet") and `prototypes/honest-wait/README.md:113-115` ("raw output ... pasted into `.../C-02-handoff.md`"). Those references are dangling.
- **Fix:** create `VAULT/30-EVIDENCE/reviews/handoffs/` and write seven files `C-01-handoff.md` … `C-07-handoff.md`, each with SPDX header, `Cost: 0` line, deliverable list, and the **raw** acceptance command output (exit codes + pasted stdout) for that packet. No new claim, no gate advance. Then this reviewer reopens them and re-certifies.

### D2 — MEDIUM (certification blocker): supervisor sequence and C-07 scope ruling not evidenced
- **Evidence:** `VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md` does not exist; no dated per-packet supervisor sections exist anywhere. `PUBLISH-RECIPE.md:27-33` and `CONSTRUCTION-PLAN.md` §2/§3.2(vi) require an explicit supervisor scope ruling for C-07 before any publication; none is on disk.
- **Why blocking:** the chain is `code agent → supervisor → reviewer → PM release` (`CONSTRUCTION-PLAN.md` §3.1); §4.3(iii) requires supervisor `ON_TRACK` **and** reviewer `CERTIFIED`. This review cannot supply the supervisor's half. The absent ruling correctly keeps publication blocked, but the record must contain it.
- **Fix:** append dated per-packet supervisor sections to `VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md` (score table, off-vision list, gap-closure map, `ON_TRACK / NEEDS_WORK`) including the explicit **C-07 in-exception packaging vs. out-of-scope claim** ruling. If the ruling is "out", fall to PACE Alternate (`D-039`) and publish nothing.

### D3 — LOW: defect register not created at mandated path
- **Evidence:** `VAULT/30-EVIDENCE/reviews/reviewer-defect-register.md` absent (§3.6). This report may seed it; PM should copy D1–D4 into that register and mark RESOLVED/REJECTED with rationale once fixed.

### D4 — LOW (advisory): banner literal absent from two tool doc sets
- **Evidence:** `tools/dark_pattern_lint.README.md` and all four `tools/real_at_protocol/*.md` lack the literal `UNVALIDATED PROTOTYPE — NOT A CLAIM`; they carry alternative honest labels (`NO MEASUREMENT — NOT PROVEN`, "self-check only", `NOT RUN`). Per-packet acceptance checks for C-04/C-05 do **not** require the literal, so this is not a failure of those checks.
- **Fix (if strict reading of exception (a) is desired):** add the literal banner line near the top of those five files, above their existing honest labels. No gate claim changes.

### D5 — LOW (observation, not a defect): PACE entries not opened in the PACE framework file
- **Evidence:** `grep -E 'D-03[3-9]' PACE-DECISION-FRAMEWORK.md` → no matches; D-033…D-039 exist only in `CONSTRUCTION-PLAN.md` §4.2. Since no packet has been released, their `Result` remains `NOT PROVEN`, which is correct. PM should open them in `PACE-DECISION-FRAMEWORK.md` at release with pasted evidence.

### D6 — OUT OF SCOPE (noted for the record): stale GATE-1 #9
- `GATE-STATUS.md` §2 #9 still records `reuse lint` as `NOT PROVEN` ("no output artefact"). This reviewer's re-run is clean (`239/239`, exit 0), but that is not a construction defect and does **not** by itself turn GATE-1 green; PM/recorder owns that row.

---

## 4. Research questions

**None needed.** Every defect is a local, file-level process/documentation gap with a concrete fix stated above. No external solution, licence check, upstream bug search or bounded research question is required. Do **not** deploy the targeted research fleet (§3.4) for these defects.

---

## 5. Re-assessment contract

Fix D1 and D2, record D3/D4 (and open D5 at release), then this reviewer reopens the handoffs and supervisor file and re-runs §1 in full. "Fix applied" is never proof; the re-certification must re-read the raw output. Until then: **NEEDS WORK**; all six artefacts remain `UNVALIDATED PROTOTYPE — NOT A CLAIM` / `NOT PROVEN`; **GATE-1 NOT GREEN, GATE-2 blocked (0/6), Wave 2 closed**. No gate was run, no git command was issued, no credential was touched, no corpus file was edited by this review.

**Reviewer:** Custom-Recipe Reviewer (construction fleet)
**Date:** 2026-11-29
**Evidence locations:** `/tmp/hux-lint-reviewer.json`, `/tmp/hux-c-reviewer.sha256`, and the verbatim outputs in §1 above.

---

# 6. FINAL RE-REVIEW — dated 2026-11-29 (supersedes §0 for this re-review only)

> **Rule applied:** file existence and content verified on disk by reopening every file; no handoff, supervisor, register or PACE assertion accepted as proof. Raw outputs re-run read-only below. AI review remains advisory and is never an approval.

## 6.1 The eight re-review checks — all re-verified

| # | Check required | Verified on disk / re-run (this session) | Result |
|---|---|---|---|
| 1 | Seven handoffs `C-01…C-07-handoff.md` with raw output, no fabricated PASS | `find` shows all 7 files in `VAULT/30-EVIDENCE/reviews/handoffs/` (sizes 4238–13937 B). Each has SPDX header, agent ID, date, deliverables, acceptance commands and a verbatim output block with `EXIT=` codes. Provenance is honest: "raw commands were **re-run read-only on the host** … not a claim that the original code agent ran them". C-06 explicitly disclaims its `PASS` tokens as synthetic arithmetic wiring checks; C-04/C-05 disclaim any product-surface result. No handoff claims a gate pass or validity. | **PASS** |
| 2 | `SUPERVISOR-CONSTRUCTION.md` §8 dated per-packet sections + verbatim C-07 scope ruling | §8 header at line 119, seven dated sections at lines 123/129/135/141/147/153/159 (C-01…C-07, each with verdict, off-vision, gap closure and `PROVEN — implementation only` / gate-truth line). §8 lines 165–178 reproduce the §5 C-07 ruling verbatim: **"IN-EXCEPTION PACKAGING — ALLOWED"**, with conditions and "advisory, not an approval". Recorder states it is a transcription of §3 verdicts, not a new supervisor signature. | **PASS** |
| 3 | `DEFECT-REGISTER-CONSTRUCTION.md` D1–D6, D4 honestly OPEN | Lines 14/21/28/34/40/46 carry D1–D6. D4 at line 34 reads **OPEN**, with "Fix location (not applied)" at line 37 and no gate-claim change. D1/D2/D3/D5/D6 are recorded CLOSED **as evidence-record fixes only** ("No packet is certified by this closure", line 19). | **PASS** |
| 4 | PACE `D-033…D-039` present with four lanes | `PACE-DECISION-FRAMEWORK.md` §16 (line 428), seven entries at lines 433/446/459/472/485/498/511, each with **Primary / Alternate / Contingency / Emergency**, chosen lane, evidence-to-close and `Result: PROVEN — implementation only; not a gate pass`. §16 closing line 526 restates GATE-1 NOT GREEN / GATE-2 blocked, Wave 2 closed. | **PASS** |
| 5 | `GATE-STATUS.md` #9 reuse row current | Row #9 (line 55) now pastes the current read-only `reuse lint` output, states count moved 241→249, and explicitly limits itself: "does NOT close check #9, does NOT supply the separately required `reuse lint-file` artefact or LEG holder string, and does NOT turn GATE-1 green". Status stays **PARTIAL**. | **PASS** |
| 6 | `reuse lint` exit 0 | Re-run: `Bad licenses: 0`, `Missing licenses: 0`, `Files with copyright information: 249 / 249`, `Congratulations! … compliant with version 3.3`, `REUSE_EXIT=0`. | **PASS** |
| 7 | Manifest 78 / corpus diff clean | `python3 scripts/manifest.py --out /tmp/hux-final-rereview.sha256` → `lines=78 expect=78`, EXIT 0; `diff -u evidence/baseline-current.sha256 /tmp/hux-final-rereview.sha256` → empty, `DIFF_EXIT=0`; `provenance_check.py` → `PROVENANCE: PROVEN … byte-identical`, EXIT 0. | **PASS** |
| 8 | No green/validity claim anywhere in new records | Case-insensitive overclaim grep across all 7 handoffs, §8 supervisor, defect register, PACE §16, both construction plans, PUBLISH-RECIPE and this report: every `green`/`validated`/`accessible`/`wow`/`5/5`/`certif` hit is a negation, a banner literal, a design-floor disclaimer, or an explicitly disclaimed fixture/wiring count. No affirmative gate pass, validity, conformance or ship claim. | **PASS** |

## 6.2 Disposition of the earlier defects

- **D1 — CLOSED (verified by reopen, not by assertion).** Seven handoffs exist at the mandated `VAULT/30-EVIDENCE/reviews/handoffs/` path with re-run raw output and honest provenance.
- **D2 — CLOSED (verified with a path caveat, below).** §8 per-packet sections and the verbatim C-07 ruling are on disk. The source remains `SUPERVISOR-CONSTRUCTION.md`, not the §3.6-named `supervisor-vision-check.md`.
- **D3 — CLOSED with caveat.** Register exists but at `DEFECT-REGISTER-CONSTRUCTION.md`, not the §3.6-named `reviewer-defect-register.md`.
- **D4 — STILL OPEN (advisory).** Literal banner absent from `tools/dark_pattern_lint.README.md` and the four `tools/real_at_protocol/*.md`. Register correctly keeps it OPEN. Not an acceptance failure of C-04/C-05, but it is an outstanding recorded item.
- **D5 — CLOSED.** PACE §16 entries opened with four lanes.
- **D6 — CLOSED, correctly scoped.** Row #9 output refreshed; gate not advanced.

## 6.3 Verdict — FINAL RE-REVIEW: **NEEDS WORK**

All eight re-review checks PASS and the two former certification blockers (D1, D2) are genuinely closed on disk. This is **not** upgraded to CERTIFIED, for three evidence-backed reasons:

1. **D4 remains OPEN** (`DEFECT-REGISTER-CONSTRUCTION.md:34-38`) — an outstanding advisory banner-literal gap in five tool-doc files. Fix is trivial and does not touch any artefact logic, but "fix applied" would still need a re-read; it is not applied here.
2. **Two §3.6 path mismatches remain** — `VAULT/30-EVIDENCE/reviews/supervisor-vision-check.md` and `reviewer-defect-register.md` are still absent; their content lives in `SUPERVISOR-CONSTRUCTION.md` and `DEFECT-REGISTER-CONSTRUCTION.md` (both registers state this). PM may mirror them; until then strict §3.6 path compliance is not proven.
3. **Certification is structurally unavailable under this exception** — plan §4.3 requires a named non-author human sign-off and formal gate execution; GATE-1 is **NOT GREEN** (0/5 sessions `NOT RUN`, axe smoke only) and GATE-2 **blocked (0/6)**. No AI review, handoff or transcription can supply that sign-off.

**Remaining defects:** D4 (OPEN, advisory) + the two §3.6 path mismatches (#2). No artefact-level defect was found on this re-review. All six artefacts stay `UNVALIDATED PROTOTYPE — NOT A CLAIM` / `NOT PROVEN`; no gate was run or advanced; no git command, credential, corpus edit or measurement was performed by this re-review.

**Reviewer:** Custom-Recipe Reviewer (construction fleet) · **Date:** 2026-11-29 · **Report path:** `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-CONSTRUCTION.md` §6.
