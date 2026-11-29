<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# REVIEWER-ZERO-BUDGET — custom-recipe reviewer verdict on the six-packet zero-budget fleet

> **Role:** Custom-Recipe Reviewer (zero-budget code fleet), advisory only. **Default verdict: NEEDS WORK.**
> **Date:** 2026-11-29 · **ROOT:** `/home/nedaktov/Desktop/HUMANUXUI` · **Authority:** `HUMANUXUI Vision.md` → `RECONCILIATION-ADR.md` v1.0 → Johari P0/P1/P2 → roadmap §2–§4 → `ZERO-BUDGET-PM-PLAN.md` (amendment, not ratified).
> **Method:** every command below was run and its raw stdout/stderr read; every cited file was opened. No file was fixed, no git command run, no credential touched, no spend, no gate claimed green. AI review never counts as a human approval.

---

## 1. Executive verdict

**VERDICT: NEEDS WORK — NOT CERTIFIED.**

No fabricated PASS was found in the six proof rows (all six correctly read `Result: NOT PROVEN`), and the core technical claims are genuinely implemented rather than stubbed. Certification is nonetheless blocked by two independent, reproducible defects plus one governance gap:

1. **`reuse lint` currently exits 1** — six new ZB deliverable files carry no SPDX/copyright information, regressing the compliance that `evidence/reuse-compliance.md` records as exit 0. The fleet's own "licence-clean substitute" claim (PM plan §2.2 / SUB-08) is therefore false at current HEAD. *(Blocking.)*
2. **The `fs-23.md` baseline-integrity contradiction remains `BLOCKED — PM disposition required`.** `evidence/reuse-lint.md:334` still says "zero certified corpus bytes were rewritten", but `evidence/baseline-current.sha256` was re-anchored from `d0d760c1…` to `27737071…` *after* a one-line edit to `fs-23.md`. Both statements cannot be true against the original certified hash. The ETL and proof record disclose this honestly, but no gate may be called green until PM records a written disposition. *(Blocking.)*
3. **14 ZB deliverable files are untracked and 6 tracked files modified** — none of the fleet's work is versioned or provable from a clean checkout. *(Governance / release blocker; expected under the no-git agent restriction, must be resolved by nedaktov-ops.)*

A minor factual staleness defect (`README.md:8`) is also recorded.

Nothing in this review advances GATE-0, GATE-1 or GATE-2; all remain **NOT GREEN**.

---

## 2. Raw command outputs (all observed, exit codes shown)

### 2.1 Canon ETL check
```
$ python3 scripts/canon_etl.py --root . --check
CHECK files=78 findings=627 repos=1566 uuid_collisions=0
sqlite_version=3.53.1
python_version_observed=3.12.15 (pinned target 3.15.2 not asserted)
sqlite_target_declared=3.54.1 (observed value above is authoritative)
findings_jsonl_sha256=f34c6294878705ee6174cf64020816f90b7fc791d07e6f51e1fb54473ba96f9e
repos_jsonl_sha256=dc714466362b63e1acc5f4cce553fd285be17bef4f41f2b71db952f022b27131
corpus_manifest_sha256=298153b3bd08b1f6a63b7f3fca9b2e047e058519666ae6931989c69684c86540
uuid_disambiguations: findings=60 repos=620 (deterministic '#id' suffix on repeated locators)
duplicate_aliases=20 (soft-delete only; archive rows retained)
fs23_baseline_conflict=BLOCKED — PM disposition required file=future-stack/research/fs-23.md original=d0d760c15730831c99de5cdbc4911ccd547884344792ad6ea165d62c325e02ef reanchored=true baseline=277370714de7a84e2e6a38959640e165d718d36dfe1e4bdedcb446f05411d92f current=277370714de7a84e2e6a38959640e165d718d36dfe1e4bdedcb446f05411d92f
fs23_note=baseline-current.sha256 was re-anchored AFTER the one-line fs-23.md correction. Zero rewrite holds only against that re-anchored baseline, not against the original certified hash.
offline_policy=link_status=UNVERIFIED audit_verdict=WEAK (no network; no PASS asserted)
RESULT=PASS (read-only; no file was written by --check)
EXIT=0
```

### 2.2 Offline aggregate + Bats
```
$ just --justfile justfile verify
... verify_structure.py: paths=50 domains=25 tools=332 → GATE: PASS (NOT PROVEN (offline fixtures))
... compare_metadata.py: claims=4 MATCH=4 MISMATCH=0 → GATE: PASS (NOT PROVEN (offline fixtures))
... controls.py: E1=NOT_FOUND E2=MISMATCH E3=CAUGHT; controls=4 corrected_match=4/4 → GATE: PASS (NOT PROVEN (offline fixtures))
bats .../tests/verify_meta.bats → 1..7, ok 1..ok 7
HUX verify: all four checks passed (report label: NOT PROVEN - offline fixtures)
EXIT=0

$ bats tests/verify_meta.bats
1..7 (ok 1 … ok 7; zero skips in this run)
EXIT=0
```
The "GATE: PASS" strings are the gate's own contract-pass, explicitly qualified `NOT PROVEN (offline fixtures)`; they are not certification claims.

### 2.3 Fail-closed live guard
```
$ HUX_CONTACT='' just --justfile justfile verify-live
HUX-GATE-LIVE: HUX_CONTACT is empty; live resolution is fail-closed
error: recipe `_guard-live` failed with exit code 1
EXIT=1   (required non-zero — PASS)
```

### 2.4 Axe smoke
```
$ node scripts/axe_smoke.mjs --site-dir /tmp/hux-site --axe-version 4.14.1
axe-smoke: free local smoke alarm. NOT a certification result.
axe=4.14.1 axeBytes=653780 mode=local-static-fallback
site=/tmp/hux-site
pages=89 violations=0 serious=0 result=SMOKE ONLY (not a certification result)
caveat=a smoke alarm is not a certificate; no conformance claim is made here
caveat=WCAG 2.2 AA is a design floor only, not established by this scan
caveat=mode=local-static-fallback; no browser or paid service was used; nothing was installed at run time
EXIT=0
```
Verified independently: `/tmp/opencode/hux-axe/node_modules/axe-core/package.json` reports `name=axe-core version=4.14.1`; `axe.min.js` is `653780` bytes; runner Node is `v24.22.3` matching the evidence note.

### 2.5 Mirror preparation script
```
$ bash -n scripts/mirror_codeberg.sh          → EXIT=0
$ env -u CODEBERG_REMOTE bash scripts/mirror_codeberg.sh --dry-run
ERROR: CODEBERG_REMOTE is unset or empty.
Supply a credential-free remote URL in the owner session; no URL is printed here.
EXIT=3   (required — PASS)
```
With a dummy URL, `--dry-run` printed the paste-ready `git push --mirror "$CODEBERG_REMOTE"` line and contacted nothing; with a credential-like URL it printed `<REDACTED …>`. `grep -n 'git push' scripts/mirror_codeberg.sh` returns only lines 11, 24, 104 — all comments or printed strings, never an executed command.

### 2.6 Manifest and provenance
```
$ python3 scripts/manifest.py --out /tmp/hux-zb.sha256
manifest: lines=78 expect=78
EXIT=0
$ python3 scripts/provenance_check.py --before evidence/baseline-current.sha256 --after /tmp/hux-zb.sha256
provenance_check: before_lines=78 after_lines=78
PROVENANCE: PROVEN - before and after are byte-identical (empty diff).
EXIT=0
```
**Caveat:** byte-identical only to the *re-anchored* baseline (see DEF-02).

### 2.7 REUSE lint — FAILS
```
$ reuse lint
# MISSING COPYRIGHT AND LICENSING INFORMATION
The following files have no copyright and licensing information:
* canon/canon.sqlite
* canon/data/findings.jsonl
* canon/data/repos.jsonl
* evidence/axe-smoke.md
* evidence/canon_manifest.sha256
* scripts/axe_smoke.mjs
Bad licenses: 0 / Deprecated: 0 / Missing licenses: 0
Files with copyright information: 174 / 180
Files with license information: 174 / 180
Unfortunately, your project is not compliant with version 3.3 of the REUSE Specification :-(
EXIT=1   ← defect
```

### 2.8 Grep / cleanliness checks
```
Authority sentence present: README.md:31 "The ADR is the sole build plan and `fs-*.md` are evidence."
Stale sentence "no git repository, no code and no CI": NO MATCH (good)
Proof rows matching /^\| \*\*ZB-A0[1-6]\*\*/: 6 ; "Result: NOT PROVEN": 6
Paid/remuneration strings under docs/user-test/: 16 hits, ALL explicit negations ("no payment", "not paid", "no voucher", …)
Lockfiles (package-lock/npm-shrinkwrap/yarn.lock/pnpm-lock/package.json) under ROOT: none
.github/workflows: none (.github dir absent)
git ls-files --others --exclude-standard | wc -l → 14
git diff --name-only | wc -l → 6
```

---

## 3. Deep-check findings (the specific questions put to this reviewer)

| Question | Finding | Evidence |
| --- | --- | --- |
| Does `canon_etl` really parse 627 findings / 1566 repos from tables (not a stub)? | **YES — genuine.** `iter_tables()` (lines 280–303) detects Markdown header+separator rows; `finding_tables()` matches 7-column `Key finding … Confidence … #` headers in `psychology-research/`; `repo_tables()` matches `Verified GitHub URL … Repo … Layman` in `research/paths-*`; `build_findings()`/`build_repos()` emit per-row `source_provenance.file/table_row/line_no`; every row is validated against `canon/schemas/*.json` by a stdlib validator; no reference to `sample.jsonl` exists. Counts are asserted, not printed blindly. | `canon_etl.py:280–360, 560–790, 828–895, 1101–1118`; `wc -l` on JSONL = 627 / 1566; first rows show real provenance. |
| Is the ETL deterministic / read-only check honest? | **YES.** Clean-room rebuild in `/tmp/hux-cleanroot` produced byte-identical JSONL (`findings f34c6294…`, `repos dc714466…`) and its own `--check` exited 0. `--check` re-derives in memory and byte-compares on-disk outputs. Python observed 3.12.15 vs pinned 3.15.2 and SQLite observed 3.53.1 vs declared 3.54.1 are explicitly labelled "not asserted" / "observed authoritative" — honest, not an overclaim. | §2.1 + clean-room run above. |
| Does `verify-live` fail closed and leave the aggregate offline? | **YES.** `_guard-live` (justfile 98–108) exits 1 on missing resolver or empty/unset `HUX_CONTACT`; `verify` (line 51) depends only on the four offline targets; Bats tests (i)–(iii) assert 6 verify recipes, no live target in the aggregate, stub resolver failure twice non-zero, and zero `skip` tokens in the justfile. `resolve_live.py` documents 429/5xx retry-then-fail and `never_cache_429_as_success`. | §2.2, §2.3; `justfile:26–32, 51, 69–70, 98–108`; `tests/verify_meta.bats:155–241`; `resolve_live.py:319–376, 725–836`. |
| Is axe smoke honest about the static fallback? | **YES.** `mode=local-static-fallback` is printed; the script verifies axe-core presence and pin but explicitly states the real rule engine was not run; `result=SMOKE ONLY (not a certification result)`; evidence doc says "The zero count is not a pass." No "accessible"/conformance claim survives; a seeded page yields 6 findings as a negative control. | §2.4; `axe_smoke.mjs:5–9, 73–99, 287–299, 334, 369–395`; `evidence/axe-smoke.md`. |
| Does the user-test protocol preserve all bible §6 action 1.8 controls? | **YES — full parity.** Five role seats, three fixed tasks (Plausible + P21 f17, title/author/year, DCO dry-run), capped time, anchored confidence, 3-item labelled calm scale, NVDA/Orca/VoiceOver via Guidepup, keyboard, 200%/400% zoom, `prefers-reduced-motion`, no analytics/cookies/tracking, two-reviewer confirmation, issues with regression checks, and the "no accessible / publishable as a resource" boundary all present. Only funding/recruitment changed (paid → volunteer), exactly as SUB-01 intends. | `protocol.md:45–194` vs `HUMANUXUI-STRATEGY-BIBLE.md:302–309`. |
| Is the mirror script incapable of pushing? | **YES.** No executed `git push` anywhere; `--dry-run` prints commands only; `--verify` runs only `git ls-remote`; exits 3 with no URL when `CODEBERG_REMOTE` unset; credential-like values are redacted. | §2.5; `mirror_codeberg.sh:5–17, 30–54, 91–115`. |
| Are all `Cost: 0` claims true? | **YES for current state.** No purchase, paid seat, paid participant, paid API, hosted service, lockfile or badge endpoint is created. Substitute costs are 0 as recorded; trade-offs (self-hosting maintenance, slower recruiting, rate limits, local-tool upkeep) are stated honestly. SUB-09 (`GNDA`) is provisionally 0 with an owner-decision gate rather than a guessed cost. One latent assumption: SUB-03 self-hosted GoatCounter would need infrastructure if a measurement need ever appears — currently conditional ("otherwise no analytics at all"), so present cost remains 0. | `ZERO-BUDGET-PM-PLAN.md:60–78`, proof table §2, user-test `Cost: 0` lines, `evidence/axe-smoke.md:7`. |
| Any untracked files / fabricated PASS? | **14 untracked files** (listed in §4.4). **No fabricated PASS**: all six proof rows are `Result: NOT PROVEN`; the proof record explicitly says raw output must be pasted by nedaktov-ops after human confirmation. The only "zero rewrite" overstatement is inherited (`evidence/reuse-lint.md:334`), not newly fabricated by the fleet, and the fleet flags it. | §2.8; `ZERO-BUDGET-PROOF.md:28–43`. |

---

## 4. Defect register (exact file/line + required fix)

### DEF-01 — BLOCKING — REUSE compliance regressed by the new deliverables
- **Evidence:** `reuse lint` exit 1; six files lack copyright/licensing (§2.7). `scripts/axe_smoke.mjs:1–12` has a `Cost: 0` doc comment but no SPDX tag; `evidence/axe-smoke.md:1` starts with `# Free local axe-core smoke` with no SPDX header. `evidence/reuse-compliance.md:7,136` still claims exit 0 / compliant — now stale.
- **Why it matters:** PM plan §2.2 and SUB-08 promise a licence-clean, `reuse lint`-verified substitute; ZB-1/ZB-8 require licence-clean deliverables. The claim is currently false.
- **Fix (do not touch the 78 certified corpus files):** add `SPDX-License-Identifier: Apache-2.0 OR MIT` + `SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors` to `scripts/axe_smoke.mjs` (JS block comment after the shebang) and `evidence/axe-smoke.md` (HTML comment); add `.license` sidecars or `REUSE.toml [[annotations]]` entries for `canon/canon.sqlite`, `canon/data/findings.jsonl`, `canon/data/repos.jsonl`, `evidence/canon_manifest.sha256`; then re-run `reuse lint` to exit 0 and paste raw output into `evidence/reuse-lint.md` / `evidence/reuse-compliance.md` with a new date. Note commit `4cedb0b` deliberately excludes `.license` sidecars from the 78-file corpus manifest, so this does not disturb `baseline-current.sha256`.

### DEF-02 — BLOCKING — `fs-23.md` baseline contradiction unresolved
- **Evidence:** `canon_etl --check` prints `fs23_baseline_conflict=BLOCKED`; `evidence/canon_manifest.sha256:2–3` and `ZERO-BUDGET-PM-PLAN.md:29` record the conflict; `evidence/reuse-lint.md:334` still asserts "zero certified corpus bytes were rewritten"; git commit `526ff39` shows the one-line `CC BY-SA-4.0` → `CC-BY-SA-4.0` edit; original `d0d760c1…`, current/re-anchored `27737071…`.
- **Why it matters:** a byte-protection claim cannot be sustained against the original certified hash. The ETL's honest disclosure prevents fabrication, but a gate must not be claimed green on this basis.
- **Fix:** PM records a written, dated disposition under ZB-2 — either a checksum-gated reviewed commit that formally accepts the re-anchored baseline, or an owner decision explicitly accepting the correction. Then reword `evidence/reuse-lint.md:334` to "zero rewrite **against re-anchored `baseline-current.sha256` dated 2026-11-29**; one-line fs-23.md SPDX correction `d0d760c1…→27737071…` recorded under disposition <ref>". Until then, keep the `BLOCKED` flag in all outputs.

### DEF-03 — MINOR — stale/incorrect numeric claim in public README
- **Evidence:** `README.md:8` says "A public repository exists at `github.com/nedaktov-ops/HUMANUXUI` with **five** DCO-signed commits". Local `git rev-list --count HEAD` = **8**, all with `Signed-off-by: nedaktov-ops`. The "five" figure appears copied from `ZERO-BUDGET-PM-PLAN.md`'s ZB-A06 recipe ("while five commits exist is an anti-evidence artefact") without re-checking — a FOLKLORE/RELEVANCE-STRETCH failure mode. Public/pushed state cannot be verified offline.
- **Fix:** replace "five DCO-signed commits" with the verified local count at edit time, or remove the number ("DCO-signed commits") and point to `git log` as the evidence. Re-run the ZB-A06 acceptance greps afterward.

### DEF-04 — GOVERNANCE — fleet work is unversioned
- **Evidence:** 14 untracked files: `canon/canon.sqlite`, `canon/data/findings.jsonl`, `canon/data/repos.jsonl`, `docs/user-test/{consent,reciprocity,volunteer-call}.md`, `evidence/{axe-smoke.md,canon_manifest.sha256,codeberg-mirror-template.md}`, `scripts/{axe_smoke.mjs,canon_etl.py,mirror_codeberg.sh}`, `HUMANUXUI Vault/40-OPERATIONS/{ZERO-BUDGET-PM-PLAN.md,ZERO-BUDGET-PROOF.md}`; 6 tracked files modified. Agent restrictions forbid git, so this is expected — but nothing is provable from a clean checkout.
- **Fix:** after human confirmation, nedaktov-ops commits the deliverables with DCO sign-off and pastes the commit hash + raw `git status` into the six handoff files under `VAULT/30-EVIDENCE/reviews/handoffs/` (that directory does not yet exist — the proof table's raw-output locations are currently aspirational).

### Non-defects explicitly cleared
No fabricated PASS; no skip flag / hidden workflow; no lockfile; no paid layer; no invented human name; no credential read/printed; user-test protocol parity complete; mirror cannot push; axe smoke honest; ETL deterministic and genuine. Handoff files absent is consistent with `Result: NOT PROVEN`, not a false green.

---

## 5. Bounded research questions (only where external research is genuinely needed)

All four defects above are fixable locally except the exact REUSE annotation mechanism for binary/generated files (DEF-01). Bounded questions for a targeted research fleet — each must return exact URL + quoted snippet + licence + date + "does not touch any packet file" + `Cost: 0`:

1. **RQ-1 (REUSE binary/data annotations).** In the `fsfe/reuse-tool` GitHub repository and the REUSE 3.3 spec, what is the exact `REUSE.toml [[annotations]]` syntax to attach `SPDX-FileCopyrightText` and `SPDX-License-Identifier` to an uncommentable binary (`.sqlite`) and to generated `.jsonl` / `.sha256` data files, and does `reuse lint` (CLI 6.3.0) accept path globs for these? Need a version-specific quoted example and the minimum version that supports it.
2. **RQ-2 (sidecar vs annotation precedence).** Does a `<file>.license` sidecar satisfy `reuse lint` for a binary file in REUSE 3.3, and can sidecars coexist with the repo's existing policy of excluding `*.license` from the 78-file corpus manifest (commit `4cedb0b`) without changing `evidence/baseline-current.sha256`? Quote the spec section on sidecar files and `REUSE.toml` precedence.

These are the only research items. The stale commit count, the fs-23 disposition and the untracked files require owner/PM action, not external study.

---

## 6. Re-assessment criteria

Reviewer reopens the files and re-certifies only when all of the following are shown with pasted raw output: (a) `reuse lint` exit 0 with the six files covered; (b) PM's dated fs-23 disposition and corrected `reuse-lint.md:334` wording; (c) corrected README commit claim; (d) handoff files present with raw outputs and a named non-author human sign-off; (e) nedaktov-ops commit hashes for the 14 new / 6 modified files. AI review remains advisory; no gate is green until the full five-condition gate-proof rule (PM plan §5.3) is met.

**Reviewer:** Custom-Recipe Reviewer (zero-budget fleet) · **Verdict:** **NEEDS WORK** · **Evidence location:** this file plus raw outputs quoted in §2 · **Re-assessment:** required after fixes.
