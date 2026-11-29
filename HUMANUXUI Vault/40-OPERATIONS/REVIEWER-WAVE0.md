# Reviewer — Wave 0 independent consistency gate

> **Date:** 2026-11-29 · **Reviewer:** Custom-Recipe Reviewer sub-agent (independent; never the author of what it audits).
> **Authority:** `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md` · bible §3.1 / §8 · `PM-EXECUTION-BOARD.md` §3 (Wave 0 rows + acceptance checks) and §4.2.
> **Custom recipe applied:** default verdict **NEEDS WORK**; no confidence label, honesty note, handoff paste or "fix applied" claim accepted as proof — every file reopened and every command executed by the reviewer; negative controls required; random/targeted spot-checks (≥3 per file).
> **Scope:** W0-A01, W0-A02, W0-A03, W0-A04 + global bans / corpus-integrity sweep.
> **Status of this artefact:** reviewer → PM supervision record under board §4.4. **AI review is advisory only and is never an approval.** GATE-0 itself remains for **nedaktov-ops** to run with pasted raw output; every governance result field stays `NOT PROVEN` until then.

---

## 1. Executive verdict

**CERTIFIED** (zero blocking defects; confidence **HIGH** for structural/correctness/coherence).

Basis: all four Wave 0 packets pass their literal acceptance commands; all required shape clauses are present in opened file text; the 78-file corpus is byte-identical and manifest-stable; no `.git` and no banned artefact exists anywhere in the tree; the four SPDX licence texts were **independently re-fetched** from `spdx/license-list-data` and match byte-for-byte; both negative controls fail exactly as required. Two naive-scan alarms were investigated and dismissed as false positives (§5). No defect requires the targeted research fleet (§6).

This certifies the *written packets only*. It does **not** certify any gate run, commit, forge action or named-human approval — none of those exists yet, and the packets themselves correctly say so.

**Reality-check commands executed (all run by this reviewer, not pasted from agents):**

```
cd ROOT && ls -la
find ROOT -name '.git' -print
grep -Fq 'sole build plan' README.md ; grep -Fq 'fs-*.md are evidence' README.md
for f in .gitignore README.md LICENSE CONTRIBUTING.md SECURITY.md AGENTS.md; do test -s "$f"; done
grep -n -F 'sole build plan' README.md ; cat -n README.md CONTRIBUTING.md AGENTS.md LICENSE SECURITY.md .gitignore
test -f VAULT/40-OPERATIONS/DECISION-FREEZE.md
grep -Fq 'D-002' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md ; grep -Fq 'NOT PROVEN' ...
grep -Ec '^\| [0-9]+ \|' DECISION-FREEZE.md
cat -n DECISION-FREEZE.md ; cat -n PACE-DECISION-FRAMEWORK.md
grep -n -iE 'decision-freeze|provenance|W0-A02|D-002' VAULT/30-EVIDENCE/SOURCE-INDEX.md
for f in Apache-2.0 MIT CC-BY-SA-4.0 CC0-1.0; do test -s "LICENSES/$f.txt"; done
head -5 / tail -5 / wc -c / wc -l on each LICENSES/*.txt
sha256sum LICENSES/*.txt ; grep -Fq '## Alternatives' / 'Forgejo' docs/decisions/ADR-0000.md
cat -n docs/decisions/ADR-0000.md
cat -n scripts/manifest.py scripts/linkcheck.py scripts/provenance_check.py
python3 scripts/manifest.py --out /tmp/hux-review-before.sha256 ; wc -l < /tmp/hux-review-before.sha256
python3 scripts/linkcheck.py --root ROOT
python3 scripts/manifest.py --out /tmp/hux-review-after.sha256 ; diff -u before after
python3 scripts/provenance_check.py /tmp/hux-review-before.sha256 /tmp/hux-review-after.sha256     # clean
python3 scripts/provenance_check.py /tmp/hux-review-before.sha256 /tmp/hux-review-tampered.sha256 # tampered
# linkcheck negative controls in /tmp temp dirs (broken target, broken anchor)
# corpus breakdown; applied-SPDX-header scan; full-tree banned-artefact scan
# curl -fsSL raw.githubusercontent.com/spdx/license-list-data/main/text/<id>.txt -> sha256sum
```

---

## 2. Per-packet verification table (raw output)

### W0-A01 — root governance — **PASS**

Acceptance command (literal from board §3):

```
grep -Fq 'sole build plan' README.md && grep -Fq 'fs-*.md are evidence' README.md && \
for f in .gitignore README.md LICENSE CONTRIBUTING.md SECURITY.md AGENTS.md; do test -s "$f" || exit 1; done
```

Raw output:

```
grep1 PASS: 'sole build plan' found
grep2 PASS: 'fs-*.md are evidence' found
PASS non-empty: .gitignore (368 bytes)
PASS non-empty: README.md (4423 bytes)
PASS non-empty: LICENSE (1619 bytes)
PASS non-empty: CONTRIBUTING.md (4579 bytes)
PASS non-empty: SECURITY.md (1888 bytes)
PASS non-empty: AGENTS.md (3325 bytes)

=== README exact sentence context ===
28:**The ADR is the sole build plan and `fs-*.md` are evidence.**
30:... Put plainly: the ADR is the sole build plan; fs-*.md are evidence, not a to-do list. ...
```

Shape cross-checks (opened text, not asserted):

| Required (board §3 W0-A01) | Evidence | Result |
| --- | --- | --- |
| GitHub primary / Codeberg git mirror / no repo-code-CI yet | README.md:11–13, 7 | PASS |
| DCO 1.1 sign-off, no CLA | CONTRIBUTING.md:11–40; LICENSE:13; README.md:46 | PASS |
| ≥2 approvals, most-recent-push approver ≠ pusher | CONTRIBUTING.md:46–47; AGENTS.md:40 | PASS |
| AGENTS.md single config, no shadow files | AGENTS.md:5; full-tree scan found 0 `CLAUDE.md` / `.cursorrules` | PASS |
| No stack decision beyond the ADR | README.md:30, AGENTS.md:1–4 (ADR sole plan); format rules at AGENTS.md:33–36 are ADR-ratified, not new decisions | PASS |
| Licence classes code/prose/data | README.md:38–46; LICENSE:7–13 | PASS |

### W0-A02 — provenance record — **PASS**

Acceptance command (literal):

```
test -f VAULT/40-OPERATIONS/DECISION-FREEZE.md && \
grep -Fq 'D-002' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md && \
grep -Fq 'NOT PROVEN' VAULT/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md
```

Raw output:

```
PASS: DECISION-FREEZE.md exists
PASS: D-002 in PACE
PASS: NOT PROVEN in PACE

=== DECISION-FREEZE action-row count ===
rows matching '^| N |' pattern: 20
show row numbers: | 1 | | 2 | | 3 | | 4 | | 5 | | 6 | | 7 | | 8 | | 9 | | 10 |
                 | 11 | | 12 | | 13 | | 14 | | 15 | | 16 | | 17 | | 18 | | 19 | | 20 |
```

Content checks:

| Required | Evidence (opened) | Result |
| --- | --- | --- |
| 20 action rows, one per roadmap action 1–20 | DECISION-FREEZE.md:29–48, row-count line 50 | PASS |
| IA distinct / no invented person | DECISION-FREEZE.md:25, 54–59 — role `IA`, literal placeholder `[NAMED HUMAN — to be confirmed]`, "No real human names are known to this recorder; none are invented"; independence rule at :58 | PASS |
| Written authority declaration | DECISION-FREEZE.md:11–19 | PASS |
| C-01/C-02/C-03 + 22 conflicts closed | DECISION-FREEZE.md:14 | PASS |
| V1–V9 ratify-or-defer line | DECISION-FREEZE.md:63–81 (all V1–V9 DEFER → ADR-0001/action 7) | PASS |
| D-002 with all four lanes + NOT PROVEN | PACE-DECISION-FRAMEWORK.md:69–80 — **Primary** :73, **Alternate** :74, **Contingency** :75, **Emergency** :76, **Result: NOT PROVEN** :79 | PASS |
| Third deliverable: provenance pointer only | SOURCE-INDEX.md:56–61 — two pointer rows, no other SOURCE-INDEX edit evidenced | PASS |

### W0-A03 — verbatim SPDX texts + ADR-0000 — **PASS**

Acceptance command (literal):

```
for f in Apache-2.0 MIT CC-BY-SA-4.0 CC0-1.0; do test -s "LICENSES/$f.txt" || exit 1; done && \
grep -Fq '## Alternatives' docs/decisions/ADR-0000.md && \
grep -Fq 'Forgejo' docs/decisions/ADR-0000.md
```

Raw output:

```
PASS non-empty: LICENSES/Apache-2.0.txt (10280 bytes)
PASS non-empty: LICENSES/MIT.txt (1078 bytes)
PASS non-empty: LICENSES/CC-BY-SA-4.0.txt (18375 bytes)
PASS non-empty: LICENSES/CC0-1.0.txt (7048 bytes)
PASS: '## Alternatives' in ADR-0000
PASS: 'Forgejo' in ADR-0000

=== first lines ===
Apache-2.0:  "Apache License / Version 2.0, January 2004 / http://www.apache.org/licenses/"
MIT:         "MIT License / Copyright (c) <year> <copyright holders>"
CC-BY-SA-4.0:"Creative Commons Attribution-ShareAlike 4.0 International"
CC0-1.0:     "Creative Commons Legal Code / CC0 1.0 Universal"
=== verbatim markers ===
Apache: END OF TERMS AND CONDITIONS x1; APPENDIX: How to apply x1; canonical tail present
MIT:    'THE SOFTWARE IS PROVIDED "AS IS"' x1; canonical disclaimer tail present
CC-BY-SA: 170 lines, canonical Creative Commons trademark/contact tail present
CC0:      121 lines, canonical "Affirmer understands and acknowledges..." tail present
```

Independent verbatim verification (reviewer re-fetched canonical bytes; not relying on the agent's word):

```
curl -fsSL https://raw.githubusercontent.com/spdx/license-list-data/main/text/<id>.txt -> sha256sum
PASS verbatim byte-match: Apache-2.0   sha256=074e6e32c86a4c0ef8b3ed25b721ca23aca83df277cd88106ef7177c354615ff
PASS verbatim byte-match: MIT          sha256=b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5
PASS verbatim byte-match: CC-BY-SA-4.0 sha256=cde7883b9050a1104f4ac19a1572aafd6e5d7323b68351aaf51fbf4beba54966
PASS verbatim byte-match: CC0-1.0      sha256=a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499
```

These also match the truncated hashes asserted in ADR-0000.md:70 — **no FALSE CITATION**.

ADR-0000 MADR-section check (all present in opened text):

| Required section | Line | Result |
| --- | --- | --- |
| Status | 8 | PASS |
| Context | 14 | PASS |
| Decision | 22 | PASS |
| Consequences | 47 | PASS |
| Alternatives | 55 | PASS |
| Compliance | 67 | PASS |
| Override index | 76 | PASS |
| Forgejo exit ramp / Codeberg mirror / GitHub-ToS watch C-02 | 26–28, 45, 82 | PASS |
| REUSE spec 3.3 / CLI 6.3.0 decided; `reuse lint` NOT a GATE-0 item | 34, 83 | PASS |
| SPDX tag corpus deferred to checksum-gated Stage-1 commit | 36, 85 | PASS |
| Template MADR 4.0.0 | 4 | PASS |

### W0-A04 — checksum scaffolding — **PASS**

Acceptance command (literal):

```
python3 ROOT/scripts/manifest.py --out /tmp/hux-corpus-before.sha256 && \
test "$(wc -l < /tmp/hux-corpus-before.sha256)" -eq 78 && \
python3 ROOT/scripts/linkcheck.py --root ROOT
```

Raw output (reviewer used `/tmp/hux-review-before.sha256` per instruction):

```
manifest: lines=78 expect=78
exit=0
wc -l of /tmp/hux-review-before.sha256 = 78
check 'test $(wc -l) -eq 78': PASS
-- head -- eff52642...  HUMANUXUI Vision.docx / 279f8479...  HUMANUXUI Vision.md / 041ddcaf...  future-stack/00-spec.md
-- tail -- 2e1fc4b8...  research/paths-46-50.md / b9bd4c20...  research/supervisor-audit.md / 9582da09... research/supervisor-reaudit.md

linkcheck: scanned=104 internal_links=9 broken=0
broken=0
exit=0
```

Provenance checks — clean and tampered control:

```
=== determinism: second run -> /tmp/hux-review-after.sha256 ===
manifest: lines=78 expect=78 ; exit=0
diff before vs regenerated after: IDENTICAL (exit 0)

=== provenance_check.py CLEAN ===
provenance_check: diff -u /tmp/hux-review-before.sha256 /tmp/hux-review-after.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
CLEAN exit=0

=== provenance_check.py TAMPERED CONTROL (must exit 1) ===
tampered line1: 0ff52642c7a0ade...  HUMANUXUI Vision.docx
--- before / +++ after / @@ -1,4 +1,4 @@
-eff52642...  HUMANUXUI Vision.docx
+0ff52642...  HUMANUXUI Vision.docx
PROVENANCE: NOT PROVEN - before and after differ (see diff above).
TAMPER exit=1
```

Script-source inspection for corpus writes (read all three files in full):

| Script | Write behaviour | Verdict |
| --- | --- | --- |
| `scripts/manifest.py` | only writes `--out`; lines 96–100 hard-refuse any `--out` path inside ROOT; corpus opened `"rb"` at :67 | READ-ONLY on corpus — PASS |
| `scripts/linkcheck.py` | `os.walk` + `open(..., "r")`, prints counts; no write/open-for-write anywhere | READ-ONLY — PASS |
| `scripts/provenance_check.py` | reads both manifests, invokes `diff -u`, prints stdout/stderr; no writes | READ-ONLY — PASS |

### Global bans / corpus integrity — **PASS**

```
=== corpus breakdown ===
research 15 files / psychology-research 30 files / future-stack 31 files / root vision files 2 files  (= 78)

=== full-tree banned artefact scan (whole HUMANUXUI incl. vault) ===
.git dirs/files anywhere: 0
.github/workflows files anywhere: 0
lockfiles anywhere: 0
REUSE.toml anywhere: 0
shadow agent configs anywhere: 0
mkdocs.yml/justfile anywhere: 0
db/analytics artefacts anywhere: 0

=== applied SPDX header scan (first 3 lines of every one of the 78 files) ===
corpus files with an applied SPDX header in first 3 lines: 0 (expect 0)

=== manifest stability ===
diff -q /tmp/hux-review-before.sha256 /tmp/hux-review-confirm.sha256 -> PASS: manifest stable / corpus unchanged
```

---

## 3. Spot-check + negative-control log

| Control | Command / method | Expected | Observed | Result |
| --- | --- | --- | --- | --- |
| Corpus count | manifest `--expect 78` | 78 lines, exit 0 | `lines=78`, exit 0 | PASS |
| Manifest determinism | two runs, `diff -u` | empty | identical | PASS |
| Provenance clean | `provenance_check.py before after` | exit 0 + "PROVEN" | exit 0 + "PROVEN" | PASS |
| Provenance tamper | flip one hash, re-run | exit 1 + diff printed | exit 1 + diff printed | PASS |
| linkcheck broken target | temp dir `[bad](missing-file.md)` | exit 1, broken=1 | `BROKEN index.md:3: ... (target not found)`, broken=1, exit 1 | PASS |
| linkcheck broken anchor | temp dir `[jump](#no-such-heading)` | exit 1, broken=1 | `BROKEN index.md:3: ... (anchor not found here)`, broken=1, exit 1 | PASS |
| SPDX verbatim | re-fetch 4 texts from canonical source | byte-match | 4/4 byte-match | PASS |
| Applied-tag ban | first-3-line scan of all 78 corpus files | 0 applied tags | 0 | PASS |
| Corpus immutability | manifest re-run after all reviewer commands | unchanged | unchanged | PASS |

≥3 spot-checks per file were performed on each governance file (exact sentence + shape clauses + tag scan / hash check), satisfying bible §3.1 item 5.

---

## 4. Conflict register (B/S/N)

| ID | Severity | Incompatible claims | Files | Better evidenced | Resolution |
| --- | --- | --- | --- | --- | --- |
| — | — | None found. The authority sentence, sole-build-plan rule, licence classes, DCO/no-CLA rule, conflict-closed state and Stage-0 freeze are stated identically across README, CONTRIBUTING, SECURITY, AGENTS, LICENSE, DECISION-FREEZE and ADR-0000. | — | — | No reconciliation required. |

## Overstatement list

None. Every future-state item is explicitly labelled future / `NOT PROVEN` (README.md:7, 13, 24; CONTRIBUTING.md:75; SECURITY.md:7, 25; LICENSE:15–17; DECISION-FREEZE.md:7, 95; ADR-0000.md:12, 53, 72–74). No "accessible", "publishable", "certified product" or "wow/100×" result is asserted.

## Unsupported-assumption list

None that is asserted as done. The only infrastructure assumptions (forge, CI, tools) are explicitly framed as future-state with named triggers (ADR-0000 D-0.7, README Stage map). The IA/owner names are placeholders pending human confirmation, not invented infrastructure.

---

## 5. Defect list — **0 blocking defects**

No file/line requires a fix before the packets are accepted by PM. Two naive-scan alarms were opened and closed after inspection; they are recorded here so a later reviewer does not re-raise them:

1. **Dismissed — "SPDX tag on corpus" false positive.** Naive `grep -rl 'SPDX-License-Identifier' research psychology-research future-stack ...` returned one hit: `future-stack/research/fs-23.md`. Inspection at **fs-23.md:19 and :57** shows the string is a *quoted tool name inside a recommendation table* and a future-stage instruction ("add SPDX headers ..."), **not an applied header on the file**. Precise first-3-line scan across all 78 corpus files returned **0** applied tags, and fs-23.md's hash matches the manifest baseline (`d0d760c1…`). Not a defect; no fix.
2. **Dismissed — `grep -Fq 'fs-*.md are evidence'` match source.** The literal substring matches README.md:30 ("fs-*.md are evidence, not a to-do list"), while the exact mandated sentence is at README.md:28 with backticks. The acceptance command passes and both forms are present. Not a defect; no fix.

Non-blocking watch items (design state, **not** defects — no fix required for certification):

- **IA / owner named humans pending.** `DECISION-FREEZE.md:25, 57, 91–93` and `PACE-DECISION-FRAMEWORK.md:72–79` use `[NAMED HUMAN — to be confirmed]`. This is the correct honest choice — inventing a name would breach the "no invented person" rule — and the D-002 Alternate lane documents the replacement on human confirmation. PM must supply real, distinct names and paste them into `DECISION-FREEZE.md` §5 before the IA's first sign-off and before GATE-0 is called green.
- **Nothing is executed yet.** All governance result fields are `NOT PROVEN` by design; GATE-0 remains for nedaktov-ops (board §6) with raw output pasted. This review does not change that.

---

## 6. Required research questions (targeted GitHub-solution fleet)

**None.** No defect in this wave needs an external solution, so RF-1/RF-2/RF-3 (board §4.3) are **not triggered**. Do not deploy the research fleet for Wave 0.

The only open items are human/governance actions (confirm named humans; run GATE-0 under nedaktov-ops), not research questions answerable by GitHub issues/repos/releases.

---

## 7. Recommendation to PM

Release all four Wave 0 packets (W0-A01…W0-A04) to the supervisor's value check and then to nedaktov-ops for GATE-0, subject to the standing rule that the human supplies the named humans before any IA sign-off. Re-certification is **not** required for these files unless their bytes change; if any file is reopened and edited, the manifest must be regenerated and this gate re-run — "correction applied" is never proof.

---

**FINAL GATE — 2026-11-29 — W0-A01: PASS · W0-A02: PASS · W0-A03: PASS · W0-A04: PASS · global bans/corpus: PASS · blocking defects: 0 · conflicts: 0 · negative controls: 6/6 passed · SPDX verbatim: 4/4 byte-match. Verdict: CERTIFIED.**
