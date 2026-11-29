# Reviewer — Wave 1 independent correctness-and-coherence gate

> **Date:** 2026-11-29 · **Reviewer:** Custom-Recipe Reviewer sub-agent (independent; never the author of what it audits).
> **Authority:** `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md` · bible §3.1 / §8 · `PM-EXECUTION-BOARD.md` §3 (Wave 1 rows W1-A05…W1-A11) and §4.2.
> **Custom recipe applied:** default verdict **NEEDS WORK**; no confidence label, honesty note, handoff paste or "fix applied" claim accepted as proof — every file reopened and every command executed by this reviewer; negative controls required; targeted + random spot-checks (≥3 per file, ≥36 per cycle).
> **Scope:** W1-A05, W1-A06, W1-A07, W1-A08, W1-A09, W1-A10, W1-A11 + code write/egress/bypass sweep + global bans.
> **Status of this artefact:** reviewer → PM supervision record under board §4.4. **AI review is advisory only and is never an approval.** GATE-1 remains for **nedaktov-ops** to run with pasted raw output; every result field stays `NOT PROVEN` until then.

---

## 1. Executive verdict

**NEEDS WORK** — 2 defects (1 blocking, 1 significant) + 4 non-blocking observations.

All nine commanded checks in the review brief pass on first execution: `controls.py` prints `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT` and exits 0, a tampered **copy** of a fixture exits 2, `verify_structure.py` prints `50/25/332`, `just verify` and `bats` are green, `watch.py --dry-run` exits 0 with five `watch-only` proposals, all canon/evidence JSON parses, schemas are 2020-12 with `similarity_threshold: 0.8`, no code writes to the corpus through any gate target, no network egress, no skip path, no CI workflow, no lockfile, no applied SPDX header on any of the 78 corpus files, the user-test record says `NOT PROVEN` with no accessibility result, `start-here.md` shows 71.0%/93.2% with score+date+sample caveats, and the licence inventory has zero `BLOCKED`/`ship=yes` rows.

Certification is withheld because two **binding structural contracts** are breached in opened file text:

1. **D1 [BLOCKING]** — the board's W1-A08 shape requires a certification strip (score + date + sample + "unsampled rows not re-audited") on **every evidence page**. All four generated evidence pages lack it, while `docs/start-here.md:22` asserts the opposite ("Every evidence page carries the same strip") and `:3` promises "see the audit score beside it". See §6.
2. **D2 [SIGNIFICANT]** — `AGENTS.md:36` requires "SPDX identifier on the first line of each new Markdown file"; nine Wave 1 Markdown deliverables have none on line 1, including four generated pages and both decision/watch records. The two W1-A09 files do comply, so the convention was known and applied inconsistently. See §6.

No defect requires the targeted research fleet (§7). `mkdocs build --strict` is **NOT PROVEN** with exact missing tool `mkdocs` (not installed); that is an environment gap correctly reported by `docs/start-here.md:5`, not a packet defect.

**Reality-check commands executed by this reviewer (never pasted from agents):**

```
ls -la ROOT ; git status --short
cat PM-EXECUTION-BOARD.md ; sed -n '93,116p' bible ; sed -n '354,388p' bible
cat -n scripts/controls.py verify_structure.py compare_metadata.py spotcheck.py watch.py manifest.py provenance_check.py generate_master_table.py
cat -n justfile tests/verify_meta.bats evidence/manifest.json evidence/config.json
python3 scripts/controls.py ; python3 scripts/verify_structure.py
cp -a evidence/ fixtures/ -> /tmp/hux-review-w1-tamper ; flip one byte in copied crossref.json ; python3 scripts/controls.py --root <copy>
command -v just bats mise mkdocs jsonschema ; just --version ; bats --version
just --justfile justfile verify ; just --justfile justfile --list ; bats tests/verify_meta.bats
python3 scripts/watch.py --dry-run ; grep -c watch-only evidence/watch/report.md
python3 - <<JSON validate all canon/schemas + evidence/*.json + canon/sample.jsonl ; print $schema + threshold
python3 - <<jsonschema.validate 20 sample rows ; count evidence_key duplicates
python3 scripts/spotcheck.py --mode pr ; non-destructive master-table regeneration hash compare
grep -nE network/skip/write patterns across scripts/*.py ; read all write-op contexts
find . -path '*/.github/workflows/*' ; find . lockfile names ; first-3-line SPDX scan of all 78 corpus files
cat -n docs/start-here.md docs/user-test/round-1-record.md docs/generated/*.md canon/VOCABULARY.md
cat -n evidence/licence-inventory.csv docs/decisions/0001-licensing.md evidence/watch/report.md
git status --short research psychology-research future-stack 'HUMANUXUI Vision.md' 'HUMANUXUI Vision.docx'
```

---

## 2. Per-packet verification table (raw output)

### W1-A05 — offline evidence-gate core — acceptance checks PASS / format defect D2

Acceptance command (board §3, literal):

```
python3 ROOT/scripts/controls.py    -> prints E1=NOT_FOUND E2=MISMATCH E3=CAUGHT; corrupted fixture => non-zero
python3 ROOT/scripts/verify_structure.py -> prints 50/25/332
```

Raw output — `python3 scripts/controls.py` (EXIT 0):

```
REPORT: NOT PROVEN (offline fixtures)
resolver=OfflineFixtureResolver network=none verification_bypass=none
snapshots=crossref.json,openalex.json records=4
E1=NOT_FOUND finding=P03-f09 verdict=NOT_FOUND gate=FAIL :: DOI absent from offline-fixture snapshot — not resolvable offline
E2=MISMATCH finding=P18-f04 verdict=MISMATCH gate=FAIL :: title Jaccard 0.071 < 0.80; author surnames ['danielmeier', 'jocham', 'ullsperger'] != ['iskander']; year 2014 != 2013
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

Negative control — tampered **copy**, real corpus untouched (EXIT 2):

```
untampered copy: EXIT=0 (GATE: PASS)
tampered: /tmp/hux-review-w1-tamper/fixtures/registry-snapshots/crossref.json (title -> tItle)
INTEGRITY-FAIL: fixture sha256 drift: fixtures/registry-snapshots/crossref.json
  expected=18b9b5f398895ab6f8eeac31ab27f13d97114dda8c0f7e68b8f9e837c4680900
  got=14d1135f3be7004e3b93a70efa2d21e9971ffb33693e16ccdeabb71006e66061
REPORT: NOT PROVEN (offline fixtures)
GATE: FAIL (NOT PROVEN (offline fixtures)) — tampered or missing fixture
EXIT=2  => PASS (non-zero, fail-closed)
```

Raw output — `python3 scripts/verify_structure.py` (EXIT 0):

```
REPORT: NOT PROVEN (offline fixtures)
source=corpus tables (read-only) network=none verification_bypass=none
paths=50 (research/paths-*.md unique headings: 1..50)
domains=25 (P01 … P25)
tools=332 (across 25 findings files)
50/25/332
expected=50/25/332
GATE: PASS (NOT PROVEN (offline fixtures)) — counts match the evidence lockfile
EXIT=0
```

Additional W1-A05 contracts (opened text + executed):

| Required | Evidence | Result |
| --- | --- | --- |
| Four verdicts, `MISMATCH ⇒ FAIL` | `compare_metadata.py:38,265,285-287`; gate prints FAIL for E1/E2/E3/E4 | PASS |
| Jaccard 0.80, not 0.85 | `compare_metadata.py:39` `JACCARD_THRESHOLD = 0.80`; `evidence/config.json` `similarity_threshold: 0.8` | PASS |
| One interchangeable resolver interface | `Resolver` ABC at `compare_metadata.py:94-101`; `OfflineFixtureResolver:104`; `LiveResolver:167` raises without transport | PASS |
| Fixed PR seed / rotating ISO-week seed; ≥3/file, ≥36/cycle | `spotcheck.py:31,41-43,71-83`; executed `--mode pr` → `cycle_findings=75`, `replay=identical` | PASS |
| Report label `NOT PROVEN (offline fixtures)` | printed by all four scripts | PASS |

### W1-A06 — justfile + Bats meta-tests — PASS

Acceptance commands: `just --justfile ROOT/justfile verify` → 0; `bats ROOT/tests/verify_meta.bats` → corrupted fixture non-zero.

Raw output — `just --justfile justfile verify` (EXIT 0):

```
python3 ".../scripts/verify_structure.py"   -> 50/25/332 ; GATE: PASS
python3 ".../scripts/compare_metadata.py"   -> claims=4 MATCH=4 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0
                                              MISMATCH => FAIL; NOT_FOUND and NO_MACHINE_ID also fail closed (no skip flag)
python3 ".../scripts/controls.py"           -> E1=NOT_FOUND E2=MISMATCH E3=CAUGHT ; controls=4 corrected_match=4/4
bats ".../tests/verify_meta.bats"
1..3
ok 1 entry point: exactly five fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
EXIT=0
```

Raw output — `bats tests/verify_meta.bats` (EXIT 0):

```
1..3
ok 1 entry point: exactly five fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
EXIT=0
```

Tools: `just 1.59.0` (pinned), `Bats 1.14.0` (pinned), `mise` present. Colon→hyphen recipe mapping is documented at `justfile:13-23`; no `.github/workflows` authored. No skip token found (`tests/verify_meta.bats:110` asserts absence). No skipped Bats tests — all three ran.

### W1-A07 — canon schemas + evidence config — acceptance checks PASS / format defect D2

Acceptance command: validate 20-entry sample, 0 errors, 0 UUID collisions.

Raw output:

```
JSON OK:  canon/schemas/finding.schema.json   $schema=https://json-schema.org/draft/2020-12/schema
JSON OK:  canon/schemas/repo-entry.schema.json $schema=https://json-schema.org/draft/2020-12/schema
JSON OK:  evidence/config.json  -> similarity_threshold = 0.8
JSONL OK: canon/sample.jsonl (20 records)
rows=20 validation_errors=0
id_duplicates=0
EXIT=0
```

`finding.schema.json` required fields include `content_hash`, `source_confidence_label`, `replication_status`, `verb_tags`, `vision_clauses`, `audit_verdict`, `last_verified`, `evidence_key`; `content_hash` is distinct from `source_cell_sha256`. `canon/VOCABULARY.md` has V1–V9 (§1), six verbs (§2), frozen UUIDv5 namespace (§5), `content_hash` rule (§6), ~15 duplicate pairs with one `canonical_owner` and `human_approval=false` (§7, lines 104–126). Config pins threshold 0.80, `MISMATCH => FAIL`, quarantine ⇒ zero numerator, archive 627/1,566.

### W1-A08 — MkDocs skeleton + generated views — **NEEDS WORK (D1 blocking, D2)**

Acceptance command: `mkdocs build --strict --site-dir /tmp/hux-site` exits 0; zero-rewrite manifest diff; counts 50/25/332.

Raw output:

```
command -v mkdocs -> NOT INSTALLED (exact missing tool: mkdocs; pinned MkDocs NG 1.11.3 + Material 9.8.2)
=> mkdocs build --strict: NOT PROVEN (cannot run); docs/start-here.md:5 already reports this honestly
manifest: lines=78 expect=78 ; zero-rewrite diff: corpus unmodified (git status clean on 78 tracked files)
generated counts printed 50/25/332 (docs/generated/*.md:12); verify_structure.py confirms against source bytes
```

Defect D1: no certification strip on any of the four generated evidence pages. Defect D2: no line-1 SPDX on `start-here.md` or the four generated pages or `docs/llms.md`. No "accessible" claim asserted: `start-here.md:49-50` explicitly negates it; axe-core named smoke-only. No analytics/cookies/tracking in `mkdocs.yml` (`:41-43`, `:122` local lunr only). 71.0% and 93.2% are kept visible at `start-here.md:31-32` with date and sample scope; `:34-35` carries "Unsampled rows were not re-audited."

### W1-A09 — human-validity round 1 — PASS

Raw output:

```
NOT PROVEN occurrences: 3
session blocks (^## Session S): 5
fixed tasks T1/T2/T3 rows: 15
AT rows: 34
'accessible' occurrences in record: (none)
```

`round-1-record.md:9` and `:282` both read `**RESULT: NOT PROVEN**`; `:11` "Sessions run: 0 of 5. Raw logs pasted: 0 of 5."; `:13-14` "Nothing in this record is a pass, a conformance endorsement, or a 'publishable as a resource' claim"; `:286-289` repeats the denial and forbids generality claims. Five paid seats S1–S5, three fixed tasks T1–T3 each, AT-1…AT-9 (NVDA/Orca/VoiceOver via Guidepup, keyboard, 200%/400% zoom, reduced motion), 3-item calm scale, two-reviewer confirmation table (`:265-276`). Both A09 files carry line-1 SPDX (`:1` each). PASS.

### W1-A10 — watch-signal reporter — acceptance checks PASS / format defect D2

Acceptance command: `python3 ROOT/scripts/watch.py --dry-run` → report with `watch-only` on every proposal row, exit 0; `grep -c watch-only ROOT/evidence/watch/report.md ≥ 5`.

Raw output (EXIT 0):

```
mode=dry-run  source=pinned-fixture-state  egress=NONE  corpus_writes=NONE
POLICY -- a proposal is a label, never a CI gate
  proposals: llms.txt v2.1, WebMCP, WCAG 3, APCA, DTCG
  every proposal row -> status=watch-only, gate=none (label only)
SLO-3: baseline=89% -> first quarter=>=95% -> steady state=>=99%
DOI-MINT RULE: corpus_doi_minted=NO  blocked_by='SWHID + local WARC + third copy absent'
VER-002..VER-006  watch-only  gate=none (label only)
[alert events] threshold=2 -> ntfy -> GitHub issue
  ALERT row=LINK-001 severity=P1 kind=two-consecutive-misses misses=2
        dispatch=WOULD-DISPATCH (dry-run: no egress, no credentials)
[claim register] state=loaded claims=8
SUMMARY rows=16 proposals=5 watch_only_rows=5 alert_events=1 exit=0
EXIT=0
grep -c watch-only evidence/watch/report.md = 6  (>=5 PASS)
```

`watch.py:176-181` hard-forces proposal status to `watch-only` and gate to `none`; `:366-371` exit 0 by construction; no network imports. Defect D2: `evidence/watch/report.md:1` has no SPDX header.

### W1-A11 — licence architecture + inventory — acceptance checks PASS / format defect D2

Acceptance command: NOASSERTION + BLOCKED + PANAS present; zero BLOCKED rows marked `ship=yes`.

Raw output:

```
NOASSERTION present: PASS
BLOCKED present: PASS
PANAS present in ADR: PASS
header line (1-based): 24
data rows: 18
BLOCKED rows: 2
    open-webui/open-webui | blocked=BLOCKED | ship=no | spdx=NOASSERTION
    HabitRPG/habitica     | blocked=BLOCKED | ship=no | spdx=NOASSERTION
BLOCKED rows with ship=yes: 0
ship=yes rows violating R7: 0
   ship=yes: jspsych/jsPsych VERIFIED NO
   ship=yes: ggml-org/llama.cpp VERIFIED NO
RESULT: PASS
```

`0001-licensing.md` has MADR Status/Context/Decision/Consequences (`:11,:19,:34,:67`) and instrument rows PANAS/SUS/PERMA/CSAT (`:60-63`) each `NOT PROVEN` until written permission; census explicitly TODO/NOT PROVEN (`:3,:91`). Inventory R3/R4/R7 make `NOASSERTION` a stop sign. Defect D2: `docs/decisions/0001-licensing.md:1` has no SPDX header.

---

## 3. Negative-control and spot-check log

| Control | Command / method | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| E1 false DOI | `controls.py` | `NOT_FOUND` | `E1=NOT_FOUND` | PASS |
| E2 sepsis DOI (HTTP 200) | `controls.py` | `MISMATCH` despite 200 | `E2=MISMATCH`, title Jaccard 0.071 | PASS |
| E3 Fan & Chen author | `controls.py` | caught | `E3=CAUGHT` | PASS |
| E4 no DOI | `controls.py` | `NO_MACHINE_ID` | `E4=NO_MACHINE_ID` | PASS |
| Fixture tamper | copied crossref.json flipped | non-zero | EXIT 2, INTEGRITY-FAIL | PASS |
| Bats corruption ×2 | `verify_meta.bats` test 2 | non-zero twice | `ok 2` | PASS |
| Structure counts | `verify_structure.py` | 50/25/332 | `50/25/332` | PASS |
| Sampler determinism | `spotcheck.py --mode pr` | ≥36, identical replay | 75 findings, `replay=identical` | PASS |
| JSON parse | all canon/evidence JSON + sample | 0 errors | `ALL_JSON_PARSE_OK` | PASS |
| Schema validate | jsonschema 20 rows | 0 errors / 0 collisions | `validation_errors=0`, `id_duplicates=0` | PASS |
| Watch proposals | `--dry-run` | 5 watch-only, exit 0 | `watch_only_rows=5 exit=0` | PASS |
| Banned artefacts | full tree | 0 workflow / 0 lockfile | 0 / 0 | PASS |
| Applied SPDX on corpus | first 3 lines of 78 files | 0 | 0 | PASS |
| Corpus immutability | git status + manifest after all checks | unchanged | clean, 78 lines | PASS |

≥3 spot-checks per file were performed on each Wave 1 deliverable (acceptance token + opened text + shape clause + ban scan), satisfying bible §3.1 item 5.

---

## 4. Conflict register (B/S/N)

| ID | Severity | Incompatible claims | Files | Better evidenced | Resolution |
| --- | --- | --- | --- | --- | --- |
| C1 | **B** | "Every evidence page carries the same strip" / "see the audit score beside it" **vs** four generated pages with no strip, no score, no date, no sample, no caveat | `docs/start-here.md:22,3` vs `docs/generated/50-path-finder.md:1-12`, `25-domain-finder.md:1-12`, `332-tool-index.md:1-12`, `folklore-register.md:1-12` | Board §3 W1-A08 shape line (`PM-EXECUTION-BOARD.md:62`) requires the strip on every evidence page; opened files confirm absence | Generated pages must receive the strip via their generator template; then `start-here.md:22` becomes true. D1. |
| C2 | N | `start-here.md:3` "publishes … as browsable pages" vs `:5` "No site is deployed and no host exists. This is a source document, not a live site." | `docs/start-here.md:3,5` | `:5` + `mkdocs` not installed (observed) | Shell-only wording; rephrase `:3` to present-tense source preparation. D5. |
| C3 | N | `generate_master_table.py` writes a file inside `research/` (one of the 78) vs "scripts read corpus only" convention of W0-A04 | `scripts/generate_master_table.py:14-15` vs `scripts/manifest.py:96-100` | Bible §5 action 0.3 / GATE-0 #6 authorise this specific generator; regeneration verified byte-identical; not a `just verify` target | Sanctioned Wave 0 generator, not a Wave 1 defect. Keep under nedaktov-ops (board §6). D4. |

## 5. Overstatements / assumptions / factual risks

- **Overstatement:** C2 above (`start-here.md:3`) — low severity; immediately corrected at `:5`.
- **No accessibility overclaim:** scanned all Wave 1 text; only negations and a corpus path title contain the word. W1-A09 record contains no "accessib*" string at all.
- **No unsupported infrastructure assumption asserted as done:** forge, CI, gates, mkdocs build, five paid sessions, 1,566-row census and instrument permissions are all explicitly `NOT PROVEN` / future-state with named triggers.
- **Factual risk:** `docs/generated/*.md` describe themselves as "emitted … by a read-only one-off script" but no committed generator for these four views exists in `scripts/` (unlike `generate_master_table.py`). Regeneration reproducibility is therefore **asserted, not proven** — a FOLKLORE-adjacent claim. Fix: either commit the generator or change the wording to "skeleton compiled from counted source bytes; regeneration procedure to be committed". Non-blocking note (D6).

---

## 6. Defect list — exact file/line + recommended fix

### D1 — BLOCKING — certification strip absent on every generated evidence page (W1-A08)

- **Files/lines:** `docs/generated/50-path-finder.md:1-12`; `docs/generated/25-domain-finder.md:1-12`; `docs/generated/332-tool-index.md:1-12`; `docs/generated/folklore-register.md:1-12`.
- **Observed:** each file's only header is the `GENERATED — do not hand-edit` provenance block (`:3-6`) plus a count line (`:12`). Zero occurrences of score, date, sample size, "unsampled rows not re-audited", 71.0% or 93.2% in any of the four files. `start-here.md:22` and `:3` promise the opposite; `start-here.md:3` also promises "see the audit score beside it".
- **Rule:** `PM-EXECUTION-BOARD.md:62` (W1-A08 Shape) — "certification strip on every evidence page = score + date + sample size + 'unsampled rows not re-audited'; failed audits 71.0% / 93.2% kept visible".
- **Recommended fix:** add a four-field strip to the **generator template** for all four views — score, date (2026-11-28), sample behind the score, and "Unsampled rows not re-audited"; include the failed 71.0%/93.2% results. Regenerate all four pages from the template (never hand-edit), then re-run `verify_structure.py` and the manifest zero-rewrite diff. Do not copy numbers by hand into a hand-written page; quote from `research/FINAL-REPORT.md` and `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` with date and sample as `start-here.md:26-32` already does.

### D2 — SIGNIFICANT — first-line SPDX-License-Identifier missing on 9 Wave 1 Markdown deliverables (AGENTS.md §5)

- **Files/lines (all line 1):** `canon/VOCABULARY.md:1`; `docs/start-here.md:1`; `docs/generated/50-path-finder.md:1`; `docs/generated/25-domain-finder.md:1`; `docs/generated/332-tool-index.md:1`; `docs/generated/folklore-register.md:1`; `docs/llms.md:1`; `docs/decisions/0001-licensing.md:1`; `evidence/watch/report.md:1`.
- **Rule:** `AGENTS.md:36` — "SPDX identifier on the first line of each new Markdown file; no SPDX tag on the 78 corpus files at Stage 0."
<!-- REUSE-IgnoreStart -->
- **Contrast proving the rule was known:** `docs/user-test/round-1-record.md:1` and `docs/user-test/protocol.md:1` both start with `<!-- SPDX-License-Identifier: CC BY-SA-4.0 -->`.
<!-- REUSE-IgnoreEnd -->
<!-- REUSE-IgnoreStart -->
- **Recommended fix:** prepend `<!-- SPDX-License-Identifier: CC BY-SA-4.0 -->` as line 1 of each of the nine files; for the four generated pages and the watch report, put it in the generator/template so regeneration preserves it. Do **not** add headers to any of the 78 corpus files. Note for PM: the same omission exists in pre-Wave-1 prose (`ADR-0000.md:1`, `DECISION-FREEZE.md:1`, `docs/decisions/` and vault cards), so decide whether this is a Wave-1-scoped fix or a single programme-wide remediation; either way the rule must be applied consistently or amended in `AGENTS.md`.
<!-- REUSE-IgnoreEnd -->

### D3 — NOTE / NOT PROVEN — `mkdocs build --strict` cannot run

- **File:** `docs/start-here.md:5` (correctly reports it).
- **Exact missing tool:** `mkdocs` (pinned MkDocs NG 1.11.3 + NG Material 9.8.2); `command -v mkdocs` → not found on this machine. Python here is 3.12.15, board pins 3.15.2 — environment, not a file defect.
- **Recommended fix:** no packet file change; nedaktov-ops installs/pins via mise and pastes the raw `mkdocs build --strict --site-dir /tmp/hux-site` output into the vault at GATE-1 #7. Until then the check stays `NOT PROVEN`.

### D4 — NOTE — sanctioned corpus write in `generate_master_table.py`

- **File/line:** `scripts/generate_master_table.py:14-15` writes `research/MASTER-RESEARCH-TABLE.md`, which is one of the 78 hashed files (manifest count = 1).
- **Classification:** **not a Wave 1 defect.** It is the Wave 0 action 0.3 generator (bible §5 Action 0.3; GATE-0 #6 "byte-identical on two runs"). Non-destructive check: regenerated sha256 `54208a95b8e01af62ad4b6f43fa6f5ec90acf9ca1bee5a2966083de43e6b19b1` = committed sha256, byte-identical. It is not a `just verify` target.
- **Recommended fix / control:** keep this script under nedaktov-ops control (board §6); no code agent should run it outside its checksum-gated commit. Add a one-line comment at `:14` noting the target is one of the 78 hashed files.

### D5 — NOTE — present-tense publication wording

- **File/line:** `docs/start-here.md:3` ("publishes a certified evidence corpus … as browsable pages") vs `:5` ("No site is deployed and no host exists").
- **Recommended fix:** rephrase `:3` to "presents a certified evidence corpus as source pages; a built site is `NOT PROVEN`" so the five-second test cannot be read as a live-site claim.

### D6 — NOTE — generated-view regeneration asserted, not proven

- **Files/lines:** `docs/generated/50-path-finder.md:3`, `25-domain-finder.md:3`, `332-tool-index.md:3`, `folklore-register.md:3` claim emission by "a read-only one-off script"; no such committed generator exists in `scripts/` (only `generate_master_table.py`).
- **Recommended fix:** commit the generator (preferred, and reuse it for D1) or soften the wording to "skeleton compiled from counted source bytes; regeneration procedure to be committed". Add a `NOT PROVEN` result field for regeneration reproducibility.

---

## 7. Required research questions (targeted GitHub-solution fleet)

**None required.** No defect in this wave needs an external solution — D1/D2 are template and format-rule fixes fully specified by the board and `AGENTS.md`; D3 is a tool-install action with the version already pinned in board §1.1; D4 is a scope question already answered by bible §5/§8. RF-1/RF-2/RF-3 (board §4.3) are **not triggered**. Do not deploy the research fleet for Wave 1.

Conditional (not triggered, record only): if `mkdocs build --strict` fails **after** mkdocs 1.11.3 is installed, open one bounded RF-1 question — "Does MkDocs NG 1.11.3 Material 9.8.2 support `docs_dir: .` with `not_in_nav` exclusions and strict mode without broken-link failures on the corpus tree?" — citing exact GitHub issue URL, snippet, licence and date. This is a gate-run contingency, not a current defect.

---

## 8. Recommendation to PM

Hold W1-A08 at NEEDS WORK and return it for the D1 strip fix (blocking) before GATE-1 #7. Return W1-A07, W1-A10 and W1-A11 for the D2 line-1 SPDX fix (or an explicit `AGENTS.md` amendment resolving the programme-wide inconsistency). W1-A05, W1-A06 and W1-A09 are certified on their own acceptance contracts. Do **not** call GATE-1 green until `mkdocs build --strict` output is pasted by nedaktov-ops and the four generated views carry the strip. Re-certification must reopen the files — "fix applied" is never proof; any edit to a generated view must be regenerated and the 78-file manifest diff re-run.

---

**FINAL GATE — 2026-11-29 — W1-A05: PASS · W1-A06: PASS · W1-A07: NEEDS WORK (D2) · W1-A08: NEEDS WORK (D1, D2) · W1-A09: PASS · W1-A10: NEEDS WORK (D2) · W1-A11: NEEDS WORK (D2) · commanded checks: 9/9 passed · negative controls: 14/14 passed · conflicts: 1 blocking + 2 notes · defects: 2 (1 blocking, 1 significant) + 4 notes · research fleet: not triggered. Verdict: NEEDS WORK.**

**Integration Agent**: RealityIntegration (Custom-Recipe Reviewer)
**Assessment date**: 2026-11-29
**Evidence location**: this document; raw command outputs reproduced in §2–§3; tamper sandbox `/tmp/hux-review-w1-tamper`.
**Re-assessment required**: after D1/D2 fixes, with files reopened and checks re-run.
