# Supervisor — Wave 1 value / vision / integrity check (W1-A05…W1-A11)

> **Date:** 2026-11-29 · **Role:** 02-CUSTOM-RECIPE-SUPERVISOR (`HUMANUXUI Vault/20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md`; bible §3.2/§6/§8) · **Reports to:** PM.
> **Authority:** vision → `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 → Johari P0/P1/P2 → `PM-EXECUTION-BOARD.md` §3 (W1 rows), §4 (supervision chain), §6 (execution boundary).
> **Scope:** exact deliverables of W1-A05…W1-A11 under `ROOT=/home/nedaktov/Desktop/HUMANUXUI`, verified from the on-disk files and by re-running checks — **not** from agent handoff claims (no W1 handoff artefacts exist; finding I-6).
> **Stance:** default scepticism; "newest" is not automatically best; a packet is valuable only if it serves human-first / open-source / anti-surveillance, preserves provenance, and does not smuggle a premature tool. Self-reported honesty labels are treated as claims for the reviewer, never as proof.
> **Status of this artefact:** supervisor → PM advisory record under board §4.4. **AI review is advisory only and is never an approval.** GATE-1 itself remains for **nedaktov-ops** (board §6) with pasted raw output.

---

## 1. Executive verdict

**ON_TRACK — with named PM actions before GATE-1 is called green.** All seven Wave 1 packets exist, are shape-correct, actually run, preserve provenance and carry no off-vision or banned artefact. The corpus edits found in the tree are **exactly** the two logged nedaktov-ops commits for bible action 0.3 (filename normalisation + master-table generator); they are the expected, documented drift and **must be re-baselined, not treated as an incident**. No W1 packet wrote to the corpus.

| Axis | Confidence | Note |
| --- | --- | --- |
| Provenance preserved (no packet corpus edit) | **HIGH** | Working-tree corpus is clean; the only corpus changes are 2 logged, checksum-proven nedaktov-ops commits with R100 renames (content hashes unchanged) and cross-reference-only edits. |
| Vision alignment (V1–V9; human-first / open-source / anti-surveillance) | **HIGH** | No proprietary SaaS adoption, data collection, AI-training clause, closed format, lock-in, surveillance analytics or premature tool in any delivered file. |
| Four verdicts + fail-closed genuinely implemented | **HIGH** | Re-ran the gate: `MATCH` / `MISMATCH` / `NOT_FOUND` / `NO_MACHINE_ID` all produced; E1–E4 behave; corrupted fixture → non-zero twice; no skip flag anywhere. |
| Zero third-party egress | **HIGH** | No network primitive in any script (only `urllib.parse.unquote`, a pure parser); `watch.py --dry-run` reports `egress=NONE corpus_writes=NONE`; proposals never gate. |
| Banned-artefact absence | **HIGH** | 0 workflows, 0 lockfiles, 0 DB/analytics dirs, 0 shadow agent configs, 0 `REUSE.toml`, 0 applied SPDX headers on the 78 corpus files. |
| Shape/currency completeness of every packet | **MEDIUM** | Two coherence items to reopen (config "year ±1" vs exact-year comparator; stale `PP12-*` cross-refs); `mkdocs build --strict` is **NOT PROVEN** here (mkdocs not installed); handoff artefacts and W1 PACE entries are missing. None is an integrity breach. |
| GATE-1 readiness | **NOT PROVEN** | Build, live gate, non-author sign-off, ≥36 spot-check and SPDX scan are nedaktov-ops/governance items with no pasted evidence in these packets. |

**Value counts: HIGH 7 · MEDIUM 0 · LOW 0 · OFF-VISION 0** (two MEDIUM *coherence notes* are handed to the reviewer, not verdict downgrades).

---

## 2. Per-packet verdict table

| Packet | Deliverables verified (opened / run) | Value verdict | Integrity | Off-vision / banned | One-line reason |
| --- | --- | --- | --- | --- | --- |
| **W1-A05** | `verify_structure.py`, `compare_metadata.py`, `controls.py`, `spotcheck.py` — all executed | **HIGH** | PASS | None | 50/25/332 recounted from corpus; four verdicts produced; E1=`NOT_FOUND`, E2=`MISMATCH` at HTTP 200, E3=`CAUGHT`, E4=`NO_MACHINE_ID`; `MISMATCH ⇒ FAIL`; one `Resolver` interface with offline stub + disabled live placeholder; seeded PR / rotating ISO-week sampler, 3/file × 25 = 75/cycle; no network, no skip flag. |
| **W1-A06** | `justfile`, `tests/verify_meta.bats` — `just verify` and `bats` executed | **HIGH** | PASS | None | `just verify` exits 0 with all four sub-targets; 3/3 Bats tests pass, including corrupted fixture → non-zero **twice**; no `|| true` / skip / cached green; no `.github/workflows`. Colon→hyphen target mapping is documented against just 1.59 grammar. |
| **W1-A07** | `canon/schemas/{finding,repo-entry}.schema.json`, `evidence/config.json`, `canon/VOCABULARY.md`, `canon/sample.jsonl` — schema-validated | **HIGH** | PASS | None | Both schemas valid JSON Schema 2020-12; 20-sample validates with **0 errors**; `content_hash` distinct from `source_cell_sha256` with explicit input rules; frozen UUIDv5 namespace (RFC 9562); `MEDIUM-HIGH → MEDIUM` with original preserved; archive rows 627/1,566; closed V1–V9 + six-verb vocabulary; ~15 duplicate pairs indexed with `human_approval=false`; no canon rows generated beyond the sample (correct packet scope). |
| **W1-A08** | `mkdocs.yml`, `docs/start-here.md`, `docs/generated/*`, `llms.txt`, `docs/llms.md`, `robots.txt`, `atom.xml`, `sitemap.xml`, `docs/hugo-escape-hatch.md` | **HIGH** *(build NOT PROVEN here)* | PASS | None | Generated counts **50 / 25 / 332** (+24 folklore rows) counted from source bytes; score+date+sample+"unsampled not re-audited" strips and failed audits 71.0%/93.2% kept visible; `/llms.txt` labelled informal proposal v2.1; RFC 9309 robots with placeholder host; Atom 1.0 + sitemap; local lunr search only, no analytics/cookies/hosted SaaS; zero-rewrite manifest matches current tree; PP12 filename discrepancy disclosed rather than silently "fixed". `mkdocs build --strict` could not be run — mkdocs is not installed (finding I-7). |
| **W1-A09** | `docs/user-test/round-1-record.md`, `docs/user-test/protocol.md` | **HIGH** | PASS | None | 5 session blocks, 3 fixed tasks, NVDA/Orca/VoiceOver via Guidepup, keyboard + 200%/400% pipe-table reflow + `prefers-reduced-motion`, labelled 3-item calm scale, anchored confidence, two-reviewer field, five **paid** seats incl. paid neurodivergent co-researcher, `RESULT: NOT PROVEN`, no "accessible"/"publishable as a resource" claim, no analytics. |
| **W1-A10** | `scripts/watch.py`, `evidence/watch/report.md`, `evidence/watch/claims.json` — dry-run executed | **HIGH** | PASS | None | All five proposals (`llms.txt v2.1`, WebMCP, WCAG 3, APCA, DTCG) render `watch-only` + `gate=none (label only)` and never change exit 0; two consecutive misses raise a P1 alert event via ntfy→GitHub issue (render only); SLO-3 89%→≥95%→≥99% ratchet with "two clean windows" rule; DOI-mint blocked until archival copies; report has 6 `watch-only` occurrences (≥5); 8 claim-register rows; no egress. |
| **W1-A11** | `docs/decisions/0001-licensing.md`, `evidence/licence-inventory.csv` | **HIGH** | PASS | None | Status/Context/Decision/Consequences decision; three lanes (code Apache-2.0/MIT, prose CC BY-SA-4.0, data CC0-1.0), DCO 1.1 no CLA, SPDX 3.0.1 export; `NOASSERTION` Open WebUI control; `BLOCKED` for source-available/fauxpen; **zero `BLOCKED` rows with `ship=yes`**; PANAS/SUS/PERMA/CSAT permission seam; skeleton, not a claimed 1,566-row census; No SPDX header on corpus, no `REUSE.toml`, no starter kit released. |

---

## 3. Integrity findings (commands actually run, from `/home/nedaktov/Desktop/HUMANUXUI`)

**I-1 — Gate re-run by the supervisor, not accepted on assertion. PASS.**
- `python3 scripts/verify_structure.py` → `paths=50 domains=25 tools=332`, `expected=50/25/332`, `GATE: PASS`, exit 0.
- `python3 scripts/compare_metadata.py` → `claims=4 MATCH=4`, exit 0.
- `python3 scripts/controls.py` → literal line `E1=NOT_FOUND E2=MISMATCH E3=CAUGHT` plus `E4=NO_MACHINE_ID`, `corrected_match=4/4`, exit 0.
- `python3 scripts/spotcheck.py --mode pr` → 25 files × 3 = 75 findings/cycle, `replay=identical`, exit 0.
- `just --justfile justfile verify` → all four sub-targets green, 3/3 Bats tests ok, exit 0. `bats tests/verify_meta.bats` → `1..3 ok ok ok`, exit 0.
- `python3 scripts/watch.py --dry-run` → `egress=NONE corpus_writes=NONE`, `SUMMARY rows=16 proposals=5 watch_only_rows=5 alert_events=1 exit=0`.
- Every report carries `NOT PROVEN (offline fixtures)`; nothing was presented as a live gate result.

**I-2 — Corpus integrity and the expected baseline drift. PASS — re-baseline required, NOT an incident.**
- File counts unchanged: `research=15`, `psychology-research=30`, `future-stack=31` (+2 root vision files = 78). Working-tree `git status --short -- research psychology-research future-stack "HUMANUXUI Vision.md" "HUMANUXUI Vision.docx"` → **empty** (no uncommitted corpus edit).
- `git log` shows exactly three commits: `01c1f8e` bootstrap (78 files unchanged), `5b415a2` "normalise psychology filenames to P01-P25; update cross-references", `1f83d58` "add deterministic master-table generator; regenerate table". These correspond to bible §5 action 0.3 and board §6 (nedaktov-ops only) — **logged, authorised, expected**.
- Rename commits are `R100` (100% similarity): content hashes are identical across the rename — `psy-01.md → P01-cognitive-architecture.md = 0ad9df9…`, `12-neurodiversity.md → P12-neurodiversity.md = 2b49e4c…`, `p16-auditory-haptic-perception.md → P16-… = df5e24c…`. No evidence content changed.
- The six modified corpus files change **only** path references (`psy-01`→`P01-…`, etc.) or the generated header/trailing newline of `MASTER-RESEARCH-TABLE.md`. No audit number, verdict, DOI, author or claim cell was altered.
- `diff -u /tmp/hux-corpus-before.sha256 /tmp/hux-sup-current.sha256` → 12 lines differ, exactly the 3 renames + 6 modified files + ordering; this is **the expected drift**, caused by those two commits, not by any W1 packet. **PM action: re-baseline (§5 item 1).**

**I-3 — Baseline provenance. FOLLOW-UP (PM/nedaktov-ops).** The Wave 0 78-line baseline `/tmp/hux-corpus-before.sha256` no longer describes the tree. A current-tree manifest (`python3 scripts/manifest.py --out /tmp/hux-sup-current.sha256`, 78 lines) is identical to `/tmp/hux-docs-final.sha256`, i.e. a post-normalisation snapshot already exists but only in `/tmp` and is not authoritative. Persist **one** dated, post-normalisation/post-generator baseline in the repo/vault, retire the stale `/tmp` snapshots, and use that baseline for every GATE-1 zero-rewrite comparison.

**I-4 — Banned-artefact scan. PASS.** Whole-tree scan: `.github`/`workflows` = 0; lockfiles (`package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`, `poetry.lock`, `Cargo.lock`, `uv.lock`, `Pipfile.lock`) = 0; `*.db`/`*.sqlite*` = 0; analytics/tracking/backend dirs = 0; `node_modules`/`venv` = 0; shadow agent configs = 0; `REUSE.toml` = 0. First-3-line SPDX-header scan of all 78 corpus files → 0 applied tags.
- *Pre-empt a false alarm:* `scripts/generate_master_table.py` is a generator, but it is the explicitly authorised action 0.3 master-table generator, committed in `1f83d58`, and is not a "framework/site generator before its trigger". It is read-only over the 10 `paths-*.md` inputs and re-running it reproduces `research/MASTER-RESEARCH-TABLE.md` byte-identically (`sha256 54208a95b8e01af6…`).

**I-5 — Zero third-party egress. PASS.** `grep` for network primitives across all `scripts/*.py` → only `from urllib.parse import unquote` in `linkcheck.py` (pure parsing); no `requests`/`urllib.request`/`socket`/`http.client`/`curl`/`wget`/webhook/analytics token. No call-target URLs in scripts; the `https://` strings in evidence/docs are catalogue provenance citations or `example.invalid` placeholders, not egress. No credentials touched (`grep` for key/token/Bearer/webhook in scripts/evidence/canon/docs → none).

**I-6 — Handoff artefacts and PACE entries absent. FOLLOW-UP (PM-owned).** `VAULT/30-EVIDENCE/reviews/handoffs/` does not exist; no W1 handoff file exists. `PACE-DECISION-FRAMEWORK.md` contains only `D-001` and `D-002`; no W1 entries. I therefore verified files directly as instructed. Reversible bookkeeping gap — no file-integrity impact — but the board §4 chain currently lacks its required input artefact.

**I-7 — Environment / currency note. NOT PROVEN (tool absent), not a defect.** `mkdocs` is not installed on this machine (`python3 -m mkdocs` → `No module named mkdocs`), so `mkdocs build --strict --site-dir /tmp/hux-site` could not be run; W1-A08's build gate is **NOT PROVEN**, not failed. The interpreter here is Python 3.12.15, not the board's pinned 3.15.2; the delivered scripts are stdlib-only and ran correctly. nedaktov-ops must install pins (MkDocs NG 1.11.3 + NG Material 9.8.2), re-verify them and paste the strict-build log at GATE-1.

**I-8 — Stale cross-references from normalisation. LOW — mark for reviewer.** `PP12-neurodiversity.md` occurs 16 times across corpus (`PSYCHOLOGY-FINAL-REPORT.md`, `auditor-verification.md`, `supervisor-monitoring.md`), governance and the bible, but the file on disk is `P12-neurodiversity.md`. `linkcheck.py` reports `broken=0` because these are inline-code path mentions, not Markdown links. This is a documentation cross-reference inconsistency introduced in the normalisation commit, not a W1 packet defect and not evidence tampering; W1-A08 disclosed it honestly in `docs/generated/25-domain-finder.md:44`. Fix in a checksum-gated commit **before** re-baselining so the new baseline is final (§5 item 1).

**I-9 — Claim-handling coherence. MEDIUM — mark for reviewer.** `evidence/config.json` ratifies comparison method "title + all author surnames + year ± 1", while `compare_metadata.py::compare()` enforces exact year equality (`year_ok = claim.year == record.year`). The implementation is **stricter** (fail-closed direction — it cannot create a false pass), so it is not an integrity breach, but config and code disagree on a ratified rule. Reviewer to decide: ratify exact-year and amend config, or implement ±1 and amend the gate. No claim was found to pass incorrectly.

---

## 4. Off-vision / banned findings

**None found in delivered files.** Specifically opened and cleared:
- No proprietary SaaS adoption, hosted analytics, session replay, keypress logging, cookie wall, hosted-AI-as-primary, AI-training clause, closed format, CLA/copyright assignment, or `llms.txt`-as-standard. The catalogue rows naming `plausible/analytics`, `matomo`, `umami`, etc. are **inventory evidence** marked `REVIEW` / `ship=no`, not adopted tools; Open WebUI is correctly the `NOASSERTION` / `BLOCKED` control, superseded by local MIT Llama Chat.
- No premature tool smuggled: there is no `invention/` or `tools/` tree in Wave 1 (correctly Wave 2, after GATE-1). `watch.py` renders proposals as labels, never enables them as gates or dispatch.
- No "accessible", "wow", 100× or new certification claim. Every occurrence is a negation or a definition: `docs/start-here.md:49` ("WCAG 2.2 AA is a design floor, not a conformance claim"), `docs/llms.md:33`, `llms.txt:34`, `docs/hugo-escape-hatch.md:20`, `ADR-0000.md:73` ("wow remains unmet and unscheduled as a claim until GATE-2"), `VOCABULARY.md` V5/V7 as clause definitions. "Certified" appears only for the three inherited corpora, always with date + sample + "unsampled rows not re-audited" (`start-here.md:26–35`).
- **Gap-closure map:** A05 closes roadmap action 8 (offline evidence gate/verdicts/controls/sampling); A06 closes entry-point + GATE-1 #1/#3; A07 closes action 7 canon schema + config ratification; A08 closes actions 11–12 (docs skeleton + generated views + honest strips); A09 closes action 13 (round-1 record); A10 closes action 14 (watch signal); A11 closes action 10 (licensing architecture + inventory). Consistent with the board crosswalk §7.
- **Six-verb coverage:** unchanged by design at Stage 1 — no interaction patterns here. `VOCABULARY.md:47` records `interact` (~13/25) and `react` (~18/25) as the known thin verbs, to be filled by Wave 2 commissions, not by inventing a seventh verb. Not a W1 coverage defect.
- **Audit shortlist handed to the reviewer (claims for independent reopening):** (1) config "year ±1" vs exact-year comparator (I-9); (2) `PP12-*` stale cross-references (I-8); (3) verify no "accessible"/certification overclaim across generated pages (my finding: none); (4) `mkdocs build --strict` NOT PROVEN (I-7); (5) handoff/PACE bookkeeping (I-6).

---

## 5. Required PM actions

1. **Re-baseline the corpus — expected, not an incident.** Adopt **one** authoritative post-normalisation/post-generator 78-line sha256 manifest (the current tree; `python3 scripts/manifest.py --out evidence/<name>.sha256` reproduces it, matching `/tmp/hux-docs-final.sha256`). Record in the vault that it supersedes `/tmp/hux-corpus-before.sha256` and that the bridge is the two logged nedaktov-ops commits `5b415a2` (R100 renames + cross-refs) and `1f83d58` (generator). Apply the `PP12-*` cross-reference fix first (or explicitly accept it as a documented known issue) so the new baseline is final. Retire the stale `/tmp/hux-*.sha256` snapshots. **Do not open an incident for this drift.**
2. **Do not call GATE-1 green.** `mkdocs build --strict` is NOT PROVEN (I-7), and GATE-1 items 1/5/6/8/9/10 are nedaktov-ops/governance acts with no pasted evidence. Keep all result fields `NOT PROVEN` until raw output is pasted.
3. **Complete the supervision chain.** Create `VAULT/30-EVIDENCE/reviews/handoffs/W1-A{05,06,07,08,09,10,11}-handoff.md` (deliverables + raw acceptance output) and open PACE entries `D-006…D-011`, then route this report and the I-8/I-9 claims to the Custom-Recipe Reviewer. My status is advisory only and never an approval.
4. **Instruct nedaktov-ops for GATE-1:** install and re-verify pins (MkDocs NG 1.11.3 + NG Material 9.8.2; just 1.59.0; Python 3.15.2), paste the strict-build log and zero-rewrite diff against the **re-baselined** manifest, use the header-aware SPDX scan (naive full-text grep gives a false positive on `fs-23.md` prose, as recorded in `REVIEWER-WAVE0.md` §5), and generate both gate snapshots with `scripts/manifest.py`.
5. **Keep proposals on the leash.** Do not promote `llms.txt v2.1`, WebMCP, WCAG 3, APCA or DTCG from `watch-only` labels to CI gates; do not mint a corpus DOI before archival copies exist.

**Final: ON_TRACK · HIGH ×7 · OFF-VISION ×0 · no packet integrity breach · expected baseline drift from two logged commits (re-baseline, not an incident) · two reviewer claims (I-8, I-9) · GATE-1 NOT PROVEN pending PM actions above.**
