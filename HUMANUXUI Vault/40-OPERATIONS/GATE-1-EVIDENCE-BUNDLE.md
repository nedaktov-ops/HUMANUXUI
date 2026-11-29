<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# GATE-1 evidence bundle — ten checks, recorded not asserted

> **Recorder:** RECORD AGENT L-3 (*gate bookkeeper* — every GATE-1 check points to a pasted raw artefact or is marked NOT PROVEN; no inference, no green by proximity). Ran no gate, performed no git write, read/handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer-report file, invented no person, made no green claim.
> **Date:** 2026-11-29
> **Check source:** `HUMANUXUI Vault/10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md` §8, "GATE-1 — 10 checks" (lines 366–376). Check wording below is that list, verbatim in substance.
> **Status source (authoritative):** `40-OPERATIONS/GATE-STATUS.md` §2 (3 PASS / 3 PARTIAL / 4 NOT PROVEN). Its §0 header says "4 PASS / 2 PARTIAL / 4 NOT PROVEN" while its own ten rows count 3/3/4 — a header/row mismatch flagged to PM (defect GATE-ID-1); this bundle takes the **row** count and does not silently "correct" the header.
> **Rule:** a check closes only on a pasted raw artefact. A pointer, a live PASS labelled "not a certification gate", a smoke-only scan, an offline-fixture run, or an AI supervisor/reviewer verdict is **not** gate evidence. Where no artefact exists, the cell says NONE and the status is not upgraded.
> **Update (2026-11-29, RECORD AGENT R-3 — gate bookkeeper):** `evidence/live-audit-36.md` and `evidence/live-audit-36.json` have now landed as persisted raw artefacts (`findings=40 MATCH=40 MISMATCH=0 RESOLVER_ERROR=0`, exit 0 per `evidence/comparator-fix.md` acceptance (a)). Check 6 is recorded **PASS for the sampled re-audit's stated scope** below; the artefact's own caveat `sampled re-audit; unsampled rows not verified; not a certification gate` is preserved and no corpus or certification claim follows from it. `evidence/comparator-fix.md` and the two investigation notes are added as one **supporting artefact row, not §8 checks**. Nothing else in this bundle is upgraded.

---

## Verdict first

**GATE-1 — NOT GREEN.** No check is claimed green by this bundle. **Wave 2 may NOT start.** Board order is `Wave 0 → GATE-0 → Wave 1 → GATE-1 → Wave 2 → GATE-2` (`DECISION-FREEZE.md:17`, `PM-EXECUTION-BOARD.md:17`); `invention/` and `tools/` stay absent. Gate truth copied verbatim from `GATE-STATUS.md` §6: GATE-0 **NOT GREEN**, GATE-1 **NOT GREEN**, GATE-2 **NOT GREEN — 0/6 / blocked**; Wave 2 closed.

**Update (2026-11-29, R-3):** check 6 is now **PASS (sampled re-audit scope)** on the landed 40/40 raw artefact. This does **not** change the gate verdict. **GATE-1 — NOT GREEN** still: the five volunteer sessions remain **NOT RUN** (`docs/user-test/round-1-record.md:17` — `Sessions run: 0 of 5. Raw logs pasted: 0 of 5.`; seats S1–S5 at lines 31–35 all `NOT RUN`), axe remains **SMOKE ONLY** (`evidence/axe-smoke.md:3` `Result: NOT PROVEN (smoke only)`, line 90 `result=SMOKE ONLY (not a certification result)` even at `violations=0`), and checks 1/4/5/9/10 remain PARTIAL / NOT PROVEN. The 40/40 result is explicitly `sampled re-audit; unsampled rows not verified; not a certification gate` (`evidence/live-audit-36.md:6`); it certifies neither the corpus nor GATE-1. **Wave 2 may NOT start.**

---

## §8 GATE-1 — ten checks (evidence index)

| # | Check (bible §8) | Status | Exact existing evidence file (pasted raw artefact) | Raw command that produced it | Remaining blocker owner |
|---:|---|---|---|---|---|
| 1 | `just verify` green on a clean checkout | **PARTIAL** | NONE in `evidence/` — no `evidence/just-verify.md`. Raw output pasted in `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.3 (`EXIT=0`, labelled `GATE: PASS (NOT PROVEN (offline fixtures))`); indexed in `40-OPERATIONS/GATE-STATUS.md` §2 #1. | `just --justfile justfile verify` (section header §2.3) | `nedaktov-ops` — resolve UNTRACKED-1 (three untracked files break "clean checkout"); PM — record the disposition. |
| 2 | E1 false DOI → `NOT_FOUND`; E2 sepsis DOI → `MISMATCH` despite HTTP 200; E3 author error caught | **PASS** | `evidence/negative-controls.json` — itself labelled `"NOT PROVEN (offline fixtures)"`; `evidence/live-report.md` — `gate: PASS` but `label: LIVE REGISTRY COMPARISON (not a certification gate)`; raw blocks in `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.4/§2.5. | `python3 scripts/controls.py` → `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT E4=NO_MACHINE_ID`, `controls=4 corrected_match=4/4`, EXIT 0; `python3 scripts/resolve_live.py --limit 8` → `MATCH=4`, `RESOLVER_ERROR=0`, `requests=8`, EXIT 0 | — (check PASS; `nedaktov-ops` to paste to the PM board) |
| 3 | Negative controls fail as expected; no fail-open path | **PASS** | NONE in `evidence/` — raw output in `40-OPERATIONS/REVIEWER-WAVE1.md` §3 (tampered-copy fixture `EXIT 2`) and `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.3 (`1..3 ok ok ok`); indexed `GATE-STATUS.md` §2 #3. | tampered-copy fixture run (`REVIEWER-WAVE1.md` §3) + `bats tests/verify_meta.bats` (`ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)`) | — (no blocker) |
| 4 | `(PASS + 0.5×WEAK)/total ≥ 0.80` recomputed | **NOT PROVEN** | NONE — no recomputation artefact. `evidence/config.json` pins `similarity_threshold: 0.8` only; indexed `GATE-STATUS.md` §2 #4. Inherited 96.4% is dated/sampled, not a fresh gate computation. | none pasted (no artefact exists). Required: fresh `(PASS + 0.5×WEAK)/total` recomputation pasted by `nedaktov-ops`. | `nedaktov-ops` + EE `[NAMED HUMAN — to be confirmed]` — run and paste the recomputation. |
| 5 | Non-author re-auditor signed; "correction applied" rejected as proof | **NOT PROVEN** | `40-OPERATIONS/GATE-0-SIGNOFF.md` §1 scope limit and §4 — the IA acceptance quote **does not** supply 10 signed annotations or a named non-author sign-off; `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.2/§4 #4 (`BLOCKED`); no `REVIEWER-WAVE1-RECERT.md` exists. | `git config user.name` / `git config user.email` (read-only) → `nedaktov-ops` / `nedaktov@gmail.com` (DCO **self**-sign-off, not independent sign-off) — no signed-artefact command pasted. | IA `[NAMED HUMAN — to be confirmed]` (distinct from every author) + PM — supply named non-author sign-off and a dated re-certification. |
| 6 | ≥36-finding spot-check selection logged with zero `MISMATCH` | **PASS (sampled re-audit scope)** | `evidence/live-audit-36.md` + `evidence/live-audit-36.json` — **PRESENT**: `checked_at: 2026-11-29T03:22:11Z`, `sample_size: 40`, `outcome: AUDIT-COMPLETE`, verdict counts `MATCH=40 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=0 TOTAL=40`, all 40 per-finding rows `gate=PASS`. Label: `LIVE REGISTRY COMPARISON (not a certification gate) — sampled re-audit`; caveat: `sampled re-audit; unsampled rows not verified; not a certification gate`. `evidence/comparator-fix.md` acceptance (a) records `EXIT=0`. Historical raw output also in `40-OPERATIONS/REVIEWER-WAVE1.md` §2/§8 and `SUPERVISOR-FINAL-BUILD.md` §3 #6. | `python3 scripts/live_audit_36.py` (contact value withheld) → `findings=40 MATCH=40 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=0 requests=80`, EXIT 0; earlier `python3 scripts/spotcheck.py --mode pr` → `cycle_findings=75`, `replay=identical`, EXIT 0. | — (PASS for the logged sampled re-audit only). The independent human zero-MISMATCH sign-off is **not** supplied by this artefact and stays open under check 5 (IA `[NAMED HUMAN — to be confirmed]`). `GATE-STATUS.md` §2 #6 is not silently rewritten here; PM owns the authoritative row update, recorded as the dated `COMPARATOR FIX UPDATE` in that file §8. |
| 7 | `mkdocs build --strict` exits 0 with zero-rewrite diff | **PASS** | `evidence/build-strict.md` — `build_command: python3 -m mkdocs build --strict --site-dir /tmp/hux-site`, `date: 2026-11-29T03:39:23+02:00`, `exit: 0`, `built_pages: 89`, `manifest: lines=78 expect=78`, `PROVENANCE: PROVEN`; independent re-run in `REVIEWER-FINAL-BUILD.md` §2.10 `BUILD_EXIT=0`, `DIFF_EXIT=0`. | `python3 -m mkdocs build --strict --site-dir /tmp/hux-site` + `diff -u evidence/baseline-current.sha256 /tmp/hux-postbuild.sha256` (empty diff) | — (check PASS; defect COUNT-1: state the counting convention — owner `nedaktov-ops`) |
| 8 | Human-validity round 1 run, issues filed, no "accessible" claim | **NOT PROVEN** | `docs/user-test/round-1-record.md` — `RESULT: NOT PROVEN`, `Sessions run: 0 of 5`, `Raw logs pasted: 0 of 5`, all seats `NOT RUN`; `evidence/axe-smoke.md` — `Result: NOT PROVEN (smoke only)`. | none — five volunteer sessions **NOT RUN** (owner decision "recruit later, keep building", `PACE` D-024 / `OWNER-DECISIONS.md` §1 row 4). No session log command exists. | PM + UL/AT `[NAMED HUMAN — to be confirmed]` — commission and run five unpaid real-AT sessions (NVDA/Orca/VoiceOver) and paste raw logs. |
| 9 | SPDX/REUSE scan report + instrument licence table; zero `BLOCKED` shipped | **PARTIAL** | `evidence/reuse-compliance.md` (final `reuse lint` exit 0, 183/183, §6/§7) and `evidence/reuse-lint.md` (full-tree `reuse lint` exit 1, 17 invalid expressions, §2; in-scope `lint-file` exit 0, §3); `evidence/licence-inventory.csv` has zero `BLOCKED`+`ship=yes` rows. Authoritative `GATE-STATUS.md` §2 #9 holds **PARTIAL / pending F-3**; this bundle does **not** upgrade it. | `reuse --version` → `reuse, version 6.3.0`; `reuse lint` (cwd `/home/nedaktov/Desktop/HUMANUXUI`); `reuse lint-file AGENTS.md docs/decisions/ADR-0000.md docs/hugo-escape-hatch.md evidence/live-report.md evidence/reuse-lint.md` → EXIT 0 (in-scope five files only) | F-3 (REUSE scan) + `nedaktov-ops` after installing pinned `reuse==6.3.0`; LEG `[NAMED HUMAN — to be confirmed]` for the holder string; IA for sign-off. |
| 10 | Watch report + re-audit backlog cleared; premise check commissioned | **NOT PROVEN** | `evidence/watch/report.md` — `Status: TEMPLATE — rows below are pinned fixture state, not live checks`, `Result: NOT PROVEN until nedaktov-ops pastes raw --dry-run output here`; LINK-001 still has 2 consecutive silent misses; indexed `GATE-STATUS.md` §2 #10. | `python3 scripts/watch.py --dry-run` — command defined in the report header; raw output **not pasted** (§75–78 still say "paste here"). | `nedaktov-ops` — paste real `--dry-run` output and triage LINK-001; IA/EE `[NAMED HUMAN — to be confirmed]` — clear the 112 WEAK + 47 short-table backlog and commission the premise check. |

---

### Supporting artefact row (recorded, not a bible §8 check — does not change the ten-check count)

| # | Supporting artefact | Status | Exact evidence file (pasted raw artefact) | Raw output recorded (re-run 2026-11-29, read-only) | Gate effect |
|---:|---|---|---|---|---|
| S1 | Comparator fix plus the two investigations into the 10 earlier failures | **PROVEN — verifier repair only; not a gate pass** | `evidence/comparator-fix.md` (six bounded repairs to the comparator / title harvest / resolver; 11 Bats tests; fabricated-DOI negative control exits 1); `40-OPERATIONS/INVESTIGATION-MISMATCH.md` (2 `MISMATCH` = comparator `et al.` author-set equality and quoted-title-harvest false positives; `CORPUS_ERROR` zero); `40-OPERATIONS/INVESTIGATION-RESOLVER-ERRORS.md` (8 `RESOLVER_ERROR` = `COMPARE_BUG` 8, `CORPUS_ERROR` 0, `zero corpus errors, zero network/rate-limit errors`). | `python3 scripts/controls.py` → `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT`, `controls=4 corrected_match=4/4`, `GATE: PASS (NOT PROVEN (offline fixtures))`, EXIT 0; `bats tests/verify_meta.bats` → `1..11`, `ok 1` … `ok 11`, EXIT 0. | **None.** Repairs the verifier; does not certify the corpus, does not satisfy checks 4/5/8, does not advance GATE-1. |

---

## Standing flags (bookkeeper notes, not gate upgrades)

- **Five volunteer sessions — NOT RUN.** `docs/user-test/round-1-record.md` lines 31–35 list S1 (Designer), S2 (Outsider developer), S3 (Daily AT user / volunteer co-researcher), S4 (Constrained-device user), S5 (Neurodivergent co-researcher / volunteer) — every one `NOT RUN`. Line 17: `Sessions run: 0 of 5. Raw logs pasted: 0 of 5. Issues confirmed by two reviewers: 0.` Owner decision D-024: "recruit later, keep building." No accessibility or conformance claim may be published.
- **Axe — SMOKE ONLY.** `evidence/axe-smoke.md`: `Result: NOT PROVEN (smoke only)`; `mode=local-static-fallback`; real axe-core rule engine not run against a live DOM; `result=SMOKE ONLY (not a certification result)` on the built site even at `violations=0`. A zero count is not a pass and not a statement that any page is accessible. WCAG 2.2 AA is a design floor only.
- **Live registry report is not a certification gate.** `evidence/live-report.md` `label: LIVE REGISTRY COMPARISON (not a certification gate)`; it does not recompute check 4 or substitute for human ratification (PACE D-022).
- **Offline fixtures are not a clean-checkout pass.** `just verify` and `controls.py` carry the literal label `NOT PROVEN (offline fixtures)` in their own raw output (`REVIEWER-FINAL-BUILD.md` §2.3/§2.4).
- **Comparator fix is a verifier repair, not a gate pass.** `evidence/comparator-fix.md` plus `INVESTIGATION-MISMATCH.md` (2) and `INVESTIGATION-RESOLVER-ERRORS.md` (8) establish that all **10** earlier failures were comparator defects and **zero** were corpus errors. Negative controls still fail closed (`E1=NOT_FOUND E2=MISMATCH E3=CAUGHT`, fabricated DOI EXIT 1; Bats `1..11` EXIT 0). Check 6's **PASS** is bounded to the logged sampled re-audit (`MATCH=40 MISMATCH=0 RESOLVER_ERROR=0`); no certification, no gate advance.
- **GATE-STATUS.md §2 #6 row stays as recorded (PARTIAL).** This bundle does not silently rewrite the authoritative checklist; the newly landed raw artefact is recorded here and in the dated `COMPARATOR FIX UPDATE` appended to `GATE-STATUS.md` §8. PM owns the authoritative row update; defect GATE-ID-1 (header/row mismatch) remains flagged.
- **REUSE conflict left unresolved, not adjudicated.** `evidence/reuse-compliance.md` §7 records full-project `reuse lint` exit 0 (183/183) at a later working-tree state; `evidence/reuse-lint.md` §2 records full-tree `reuse lint` exit 1 (17 invalid expressions, 28/165 covered) at an earlier state; `GATE-STATUS.md` §2 #9 still holds PARTIAL / pending F-3. This recorder does not rule between them and marks nothing PASS on that basis.

---

## Appendix A — pasted grep output (read-only, 2026-11-29)

Command and output from this session, reproduced verbatim:

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI"; grep -nE '^\| (1|2|3|4|5|6|7|8|9|10) \|' "HUMANUXUI Vault/40-OPERATIONS/GATE-STATUS.md" | grep -E '^4[6-9]:|^5[0-5]:'
46:| 1 | `just verify` green on a clean checkout | **PARTIAL** | `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.3 `just verify` EXIT 0, but labelled `NOT PROVEN (offline fixtures)`; `SUPERVISOR-FINAL-BUILD.md` §3 #1 — three untracked files break "clean checkout"; §2.1. | `nedaktov-ops` — resolve UNTRACKED-1; PM — record the disposition. |
47:| 2 | Planted errors caught: E1 false DOI → `NOT_FOUND`, E2 sepsis DOI → `MISMATCH` despite HTTP 200, E3 author error caught | **PASS** | `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.4: `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT E4=NO_MACHINE_ID`, `corrected_match=4/4`, EXIT 0; `SUPERVISOR-FINAL-BUILD.md` §3 #2. Evidence must still be pasted to the PM board by nedaktov-ops. | — (check PASS; `nedaktov-ops` to paste to board) |
48:| 3 | Negative controls fail; no fail-open / no `--skip` | **PASS** | `40-OPERATIONS/REVIEWER-WAVE1.md` §3: tampered-copy fixture EXIT 2, Bats test 2 non-zero twice; `REVIEWER-FINAL-BUILD.md` §2.3 `1..3 ok ok ok`; `SUPERVISOR-FINAL-BUILD.md` §3 #3. | — (no blocker) |
49:| 4 | `(PASS + 0.5×WEAK)/total ≥ 0.80` recomputed in this session | **NOT PROVEN** | `40-OPERATIONS/SUPERVISOR-FINAL-BUILD.md` §3 #4: no recomputation artefact; `evidence/config.json` pins `similarity_threshold: 0.8` only; `REVIEWER-FINAL-BUILD.md` §4 #3. Inherited 96.4% is dated/sampled, not a fresh gate computation. | `nedaktov-ops` + EE `[NAMED HUMAN — to be confirmed]` — run and paste the recomputation. |
50:| 5 | Non-author re-auditor signed; "correction applied" rejected as proof | **NOT PROVEN** | `40-OPERATIONS/REVIEWER-FINAL-BUILD.md` §2.2 (all five commits DCO **self**-sign-off) and §4 #4: reviewers/supervisors are advisory AI; PM/IA/LEG placeholders; `DECISION-FREEZE.md` §3/§5. `REVIEWER-WAVE1.md` §8 forbids calling GATE-1 green on a "fix applied" claim; no `REVIEWER-WAVE1-RECERT.md` exists. | IA `[NAMED HUMAN — to be confirmed]` (distinct from every author) + PM — supply named non-author sign-off and a dated re-certification. |
51:| 6 | ≥36-finding spot-check logged with zero MISMATCH | **PARTIAL** | `40-OPERATIONS/SUPERVISOR-FINAL-BUILD.md` §3 #6: `spotcheck.py --mode pr` → `cycle_findings=75`, `replay=identical`, exit 0; no persisted log with independent zero-MISMATCH verdicts; `REVIEWER-WAVE1.md` §2 (`75/cycle`). | `nedaktov-ops` + IA `[NAMED HUMAN — to be confirmed]` — persist the log and paste the independent verdict. |
52:| 7 | `mkdocs build --strict` exits 0 with zero-rewrite diff | **PASS** | `evidence/build-strict.md`: `date 2026-11-29T03:39:23+02:00`, `exit: 0`, `built_pages: 89`, `PROVENANCE: PROVEN`; `REVIEWER-FINAL-BUILD.md` §2.10 independent re-run `BUILD_EXIT=0`, `DIFF_EXIT=0` (88 `index.html` + 1 `404.html`); `SUPERVISOR-FINAL-BUILD.md` §2 row 7. | — (check PASS; defect COUNT-1: state the counting convention — owner nedaktov-ops) |
53:| 8 | Human-validity round 1 run, issues filed, no "accessible" claim | **NOT PROVEN** | `docs/user-test/round-1-record.md:10,283` = `RESULT: NOT PROVEN`, sessions run 0/5, raw logs pasted 0/5; `REVIEWER-FINAL-BUILD.md` §4 #7; `REVIEWER-WAVE1.md` §2 W1-A09. **User test: NOT RUN.** No accessibility conformance claim is made. | PM + UL/AT `[NAMED HUMAN — to be confirmed]` — commission and run five **paid** real-AT sessions (NVDA/Orca/VoiceOver) and paste the raw logs. |
54:| 9 | SPDX/REUSE scan report + instrument licence table; zero BLOCKED shipped | **PARTIAL** | `evidence/licence-inventory.csv` has `NOASSERTION`/`BLOCKED` controls and zero `BLOCKED`+`ship=yes` rows (`REVIEWER-FINAL-BUILD.md` §2 raw output for the licence packet; `SUPERVISOR-FINAL-BUILD.md` §3 GATE-1 #9); **no `reuse lint-file` output artefact exists**: `python3 -m reuse version` → `No module named reuse` (`REVIEWER-FINAL-BUILD.md` §3 REUSE-1). `RESEARCH-D2.md` §1.6: "Do not call `reuse lint` clean yet". **REUSE scan status: pending F-3.** | F-3 (REUSE scan) + `nedaktov-ops` after installing pinned `reuse==6.3.0`; LEG `[NAMED HUMAN — to be confirmed]` for the holder string; IA for sign-off. |
55:| 10 | Watch report + re-audit backlog cleared; premise check commissioned | **NOT PROVEN** | `evidence/watch/report.md:8` = `Status: TEMPLATE — rows below are pinned fixture state, not live checks`; `:10` = `Result: NOT PROVEN until nedaktov-ops pastes raw --dry-run output here`; LINK-001 still has 2 consecutive misses; `SUPERVISOR-FINAL-BUILD.md` §3 #10; `REVIEWER-FINAL-BUILD.md` §4 #9/#10. | `nedaktov-ops` — paste real `--dry-run` output and triage LINK-001; IA/EE `[NAMED HUMAN — to be confirmed]` — clear the 112 WEAK + 47 short-table backlog and commission the premise check. |
```

```text
$ grep -nE 'Sessions run:|NOT PROVEN \(smoke only\)|SMOKE ONLY' docs/user-test/round-1-record.md evidence/axe-smoke.md
docs/user-test/round-1-record.md:17:**Sessions run:** 0 of 5. **Raw logs pasted:** 0 of 5. **Issues confirmed by two reviewers:** 0.
docs/user-test/round-1-record.md:31:| S1 | Designer |  |  |  |  | NOT RUN |
docs/user-test/round-1-record.md:32:| S2 | Outsider developer |  |  |  |  | NOT RUN |
docs/user-test/round-1-record.md:33:| S3 | Daily AT user (volunteer co-researcher) |  |  |  |  | NOT RUN |
docs/user-test/round-1-record.md:34:| S4 | Constrained-device user |  |  |  |  | NOT RUN |
docs/user-test/round-1-record.md:35:| S5 | Neurodivergent co-researcher (volunteer) |  |  |  |  | NOT RUN |
evidence/axe-smoke.md:3:Result: NOT PROVEN (smoke only)
evidence/axe-smoke.md:74:pages=89 violations=2160 serious=2160 result=SMOKE ONLY (not a certification result)
evidence/axe-smoke.md:90:pages=89 violations=0 serious=0 result=SMOKE ONLY (not a certification result)
```

```text
$ ls evidence/live-report.md evidence/build-strict.md evidence/reuse-compliance.md evidence/axe-smoke.md docs/user-test/round-1-record.md evidence/watch/report.md "HUMANUXUI Vault/40-OPERATIONS/GATE-0-SIGNOFF.md"
docs/user-test/round-1-record.md   evidence/axe-smoke.md   evidence/build-strict.md
evidence/live-report.md            evidence/reuse-compliance.md
evidence/watch/report.md           HUMANUXUI Vault/40-OPERATIONS/GATE-0-SIGNOFF.md

$ ls evidence/live-audit-36.md
ls: cannot access 'evidence/live-audit-36.md': No such file or directory
```

---

## Appendix B — comparator-fix and re-audit raw output (pasted 2026-11-29, read-only)

Commands and output from this recording session, reproduced verbatim:

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI"; python3 -c "import json,collections; d=json.load(open('evidence/live-audit-36.json')); r=d['results']; print('label:',d['label']); print('results:',len(r)); print('counts:',dict(collections.Counter(x['verdict'] for x in r))); print('all PASS gates:',all(x['gate']=='PASS' for x in r)); print('non-null errors:',sum(1 for x in r if x.get('error')))"
label: LIVE REGISTRY COMPARISON (not a certification gate) — sampled re-audit
results: 40
counts: {'MATCH': 40}
all PASS gates: True
non-null errors: 0
```

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/40-OPERATIONS"; grep -nE "^(#|\*\*)|zero corpus|corpus error|comparator|bug|false|10 |verdict" INVESTIGATION-MISMATCH.md | head -60
76:**Does the certified corpus need correction? No.** For both findings the primary records (Crossref and OpenAlex, mutually corroborating, HTTP 200) confirm the in-file citation's DOI, title and year, and the named authors; neither DOI points to a different work. There is no CORPUS_ERROR, so no documented citation correction and no corrected text is required — editing the corpus would introduce an error where none exists. The two MISMATCH verdicts are false positives of the sampled audit's claim-parsing/comparison layer (documented above), and the remedial action belongs in `scripts/live_audit_36.py` / `scripts/compare_metadata.py`.
```

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI/HUMANUXUI Vault/40-OPERATIONS"; grep -nE "^(#|\*\*)|zero corpus|corpus error|comparator|bug|false|10 |verdict|year" INVESTIGATION-RESOLVER-ERRORS.md | head -80
34:- **Conclusion:** **zero corpus errors, zero network/rate-limit errors.** The
239:| `COMPARE_BUG` | **8** | Corroboration rule rejects legitimate matches: 2 year-tolerance defects, 6 surname-normalisation defects (2 of those also compound-particle cases) |
242:| `CORPUS_ERROR` | 0 | All 8 claims have Jaccard 1.0 and year within ±1 against both registries |
```

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI"; python3 scripts/controls.py; echo "EXIT=$?"
E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
EXIT=0
```

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI"; bats tests/verify_meta.bats; echo "EXIT=$?"
1..11
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
EXIT=0
```

```text
$ cd "/home/nedaktov/Desktop/HUMANUXUI"; grep -nE "exit 0|11/11|11 tests|E1|E2|E3|negative" evidence/comparator-fix.md
61:## After (acceptance a) — raw stdout, exit 0
122:## Acceptance (b) — `python3 scripts/controls.py`, exit 0
132:E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
138:GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
142:## Acceptance (c) — `bats tests/verify_meta.bats`, exit 0
156:ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
162:## Acceptance (d) — negative control DOI still fails closed, exit 1
```

---

## Attestation

RECORD AGENT L-3 — gate bookkeeper. Every one of the ten checks above is tied to a named pasted raw artefact or explicitly marked NOT PROVEN / PARTIAL with NONE stated where no artefact exists. No gate was run; no git write; no credential; no corpus, bible, charter, role-card, PM-board, supervisor or reviewer-report edit; no invented evidence; no green claim. **GATE-1 NOT GREEN — Wave 2 may not start.**

**Update attestation (2026-11-29, RECORD AGENT R-3 — gate bookkeeper):** I read only the landed evidence and reports; I ran no GATE-0/1/2 gate and claimed no gate green (the only commands re-run were the read-only offline control and Bats checks pasted in Appendix B); I wrote no git object, handled no credential, edited no corpus/bible/charter/role-card/PM-board/supervisor/reviewer-report file, invented no person and made no gate-level green claim. Check 6 was stale (`evidence/live-audit-36.md` recorded `NOT PRESENT`) and is now updated to **PASS (sampled re-audit scope)** on the persisted 40/40 artefact; the comparator fix and the two investigation reports are recorded as one supporting row with **zero** corpus errors found. Negative controls and Bats 11/11 re-ran clean without touching the repository. The five volunteer sessions remain **NOT RUN**, axe remains **SMOKE ONLY**, and checks 1/4/5/9/10 are unchanged. **GATE-1 NOT GREEN — Wave 2 may not start.**

*End of record.*
