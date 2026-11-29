# N03 — Evidence-gate implementation blueprint (`just verify`)

**Author:** NEXT-STEP AGENT N03 (evidence-gate implementer)
**Date:** 2026-11-29
**Status:** design blueprint — **nothing here has been executed**; there is no git repo, code or CI in the project yet.
**Authority:** `future-stack/reviews/RECONCILIATION-ADR.md` §D1 Stage 1 is the build order; `fs-*.md` files are evidence, not instructions. This document turns §D1 Stage 1's four bullets into runnable jobs. Where `fs-05`, `fs-20` and `fs-26` disagree, the ADR wins; every other choice below is recorded explicitly so it can be amended, not discovered later.

> **The one fact this design is built around:** two false DOIs and the "Fan & Chen" author error all passed the authors' self-verification. A DOI that returns HTTP 200 can point at the wrong paper (`fs-26` E1/E2), and a DOI that resolves correctly can still carry a wrong author string (`fs-26` E3). A gate that checks "does the identifier resolve?" would have certified the corpus at 154/154 and shipped the errors. **The gate compares registry metadata to the in-file claim, and it samples rows nobody was told to fix.**

---

## 0. Contract — what `just verify` must prove

`just verify` is *one command* (ADR §D1 Stage 1). It exits **0 only** when all of the following hold; otherwise it exits non-zero and emits `evidence/report.json` + `evidence/report.md`:

| # | Invariant | Source |
| ---: | --- | --- |
| 1 | Structure parses, counts match `evidence/manifest.json`, no placeholder/quarantined row counted as live | fs-20 §"test targets", A7 |
| 2 | Every citation-bearing row has a resolved metadata record whose **title, author surnames and year** match the in-file claim, or is explicitly quarantined | ADR §D1; fs-05 §3.3 |
| 3 | All negative controls produced their *expected* verdicts; a control that does not fail invalidates the run | fs-05 §3.1.3; fs-26 G3 |
| 4 | Relevance score `(PASS + 0.5×WEAK)/total ≥ 0.80`, recomputed from row labels, not copied from the report | ADR §D1; fs-26 G2.6 |
| 5 | The ≥3-per-file random spot-check selected and re-verified the committed selection with **zero** `MISMATCH` | ADR §D1; fs-05 §3.4 |
| 6 | A named independent re-auditor (not the author) signed the run; "correction applied" is not accepted as proof | ADR §D1; fs-26 G0/G3 |
| 7 | No check was skipped, cached into a false green, or failed open | fs-05 §3.1.1; fs-26 "do not use" |

**It cannot prove** that a registry's deposited metadata is true, that an unsampled row is correct, or that a human-first outcome was achieved. Published claims must always carry score + date + sample size + "unsampled rows not re-audited" (JOHARI §3, "certification badge outruns evidence").

---

## 1. Non-negotiable design rules

1. **Four verdicts, not two.** `MATCH`, `MISMATCH`, `NOT_FOUND`, `NO_MACHINE_ID`. The last two are **quarantine**, never pass. "A check that cannot run is not proven yet, never a pass" (`PSYCHOLOGY-FINAL-REPORT.md` §3).
2. **Metadata comparison, not existence.** Compare against the in-file citation string. Existence alone is the exact failure mode of E1/E2/E3.
3. **Independent controls in every run.** Known-bad and known-good fixtures; a run whose controls misbehave is `NOT PROVEN`, not green.
4. **Dated evidence, not a dated claim.** Every verdict records `checked_at`, registry, registry version and `source_cell_sha256`. CI never edits Markdown; a human applies the fix.
5. **Two sampling modes, never substituted.** Fixed seed on PRs (regression); rotating seed on schedule (drift discovery).
6. **Deterministic PR lane / live nightly lane.** Network flakiness (429, 403, timeout) must not make a PR gate untrustworthy; `INCONCLUSIVE` is never `PASS` (fs-20 A3/A8).
7. **Fail closed.** Resolver error, missing manifest, missing fixture, header drift, empty suite or skipped stage ⇒ non-zero exit. There is no `--skip-verification` switch.

---

## 2. Minimal first version that can ship before the full one

**Ship this first (MVP, ~1–2 days, zero network).** It is genuinely useful and already catches all three historic errors, because it tests the *comparator* against committed registry snapshots captured during the 2026-11-29 audit:

```
just verify:structure     # parser + manifest counts + banned strings + table headers
just verify:compare       # offline comparator over fixtures/registry-snapshots/*.json
just verify:controls      # the 5 negative/positive controls, offline
just verify:meta          # Bats: corrupt a fixture → gate must exit non-zero
just verify               # = structure + compare + controls + meta
```

MVP properties:
- Toolchain: `just` 1.59.0, `mise` 2026.11.14 pins Python 3.15.2 + Bats 1.14.0; no packages needed beyond Pydantic 2 + markdown-it-py per ADR §D1 ETL. `just doctor` fails early on missing tools.
- `evidence/manifest.json` (counts), `evidence/corrected-rows.json`, `evidence/negative-controls.json`, `fixtures/registry-snapshots/{crossref,openalex,europepmc}/*.json` are **pure data**, committed in Stage 0 beside the unchanged corpora.
- The live resolver is a stub that reads the snapshot by `sha256(identifier)` — the real resolver is dropped in behind the same interface later; no test or verdict shape changes.
- CI: **report-only** pull-request job (issues/comment opened, check not yet required) plus `lefthook` pre-commit running `verify:structure`. This is the fs-05 adoption path Stage 2/3 minus network.

**Explicitly NOT in MVP:** live DOI/PMID resolution, link sweep, sharding, scheduled re-audit, CODEOWNERS enforcement, rotating seeds. The MVP is a *regression gate for known errors*, not a certification. Label its reports `NOT PROVEN (offline fixtures)` so no one mistakes a green MVP for the full certificate.

---

## 3. File and job layout

```
justfile                          # the only command surface; one truth
mise.toml + mise.lock             # exact tool versions (ADR §D1)
evidence/
  manifest.json                   # authoritative counts (fs-20 A5)
  corrected-rows.json             # audit's published fix list (spot-check exclusion)
  negative-controls.json          # §7 table
  citations.jsonl                 # generated by extract; committed for review
  report.json / report.md         # generated each run
fixtures/registry-snapshots/      # recorded 2026-11-29 metadata; MSW-equivalent offline lane
scripts/
  doctor.sh                       # tool availability, fail early
  extract_citations.py            # Markdown → JSONL + structural assertions
  resolve.py                      # Crossref → OpenAlex → Europe PMC; rate limits + cache
  compare.py                      # title/authors/year + verdict + score
  spotcheck.py                    # select / verify subcommands
  aggregate.py                    # controls + score + final verdict
  verify-project.sh               # runs every stage, propagates every exit code
tests/
  gates.bats                      # meta-tests: gate fails on corrupted inputs
  test_compare.py                 # unit tests incl. E1/E2/E3 regressions
  test_controls.py                # negative controls behave as expected
.github/workflows/evidence-gate.yml
.github/dependabot.yml
.github/CODEOWNERS
.github/pull_request_template.md
```

Job graph (all steps run through `scripts/verify-project.sh`, so CI and a laptop execute identical code):

```
extract → resolve-doi (8 shards) ─┐
        → spotcheck-36            ├→ aggregate (controls + score + verdict)
        → resolve-links           ─┘
```

---

## 4. `just verify` recipe tree

```just
doctor:
    ./scripts/doctor.sh

verify: verify:structure verify:compare verify:controls verify:meta

verify:structure:
    python3 scripts/extract_citations.py --out evidence/citations.jsonl --strict

verify:compare:
    python3 scripts/compare.py --input evidence/citations.jsonl \
      --snapshots fixtures/registry-snapshots --out evidence/verdicts.jsonl

verify:controls:
    python3 scripts/compare.py --control-mode \
      --controls evidence/negative-controls.json --fail-on-control-error

verify:spotcheck mode='fixed':
    python3 scripts/spotcheck.py select --seed {{seed_for(mode)}} --per-file 3 \
      --exclude-corrected evidence/corrected-rows.json \
      --out evidence/spotcheck-selection.json
    python3 scripts/spotcheck.py verify --selection evidence/spotcheck-selection.json \
      --check title,authors,year,confidence,required-labels --out evidence/spotcheck-verdicts.jsonl

verify:aggregate:
    python3 scripts/aggregate.py --controls evidence/negative-controls.json \
      --manifest evidence/manifest.json --out evidence/report.json

verify:meta:
    bats tests/gates.bats
```

`seed_for(fixed)=20261129`; `seed_for(rotating)=int(date.today().strftime('%G%V'))`. No recipe may use `|| true`, `continue-on-error` or a silent default that turns a failure into a pass.

---

## 5. Job `extract` — citations as data, structure as a gate

`scripts/extract_citations.py --strict` emits one JSONL row per citation-bearing Markdown row:

```json
{"corpus":"psychology","file":"P19-waiting-time-perception.md","finding":10,"line":23,
 "source_cell_sha256":"…",
 "ids":[{"type":"doi","value":"10.1016/j.tra.2016.04.012"},
        {"type":"pii","value":"S0965856416303494"}],
 "claimed_authors":["Fan, Y.","Chen, X."],"claimed_year":2016,
 "claimed_title":"Waiting time perceptions at transit stops and stations",
 "confidence":"HIGH","corrected_row":true,
 "relevance":"PASS","mechanism":"…","human_outcome":"…"}
```

Parsing rules (written against the *actual* 7-column psychology and 5-column research tables, not an imagined schema):
- DOI regex `10\.\d{4,9}/\S+`, strip trailing punctuation, normalise `10.1037//` → `10.1037/`.
- PMID from `pubmed.ncbi.nlm.nih.gov/(\d+)/` or `PMID \d+`; PII from `pii/(S\d+)`; GitHub URL from `github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`.
- **Find columns by header text; fail on header drift.** A PII/URL/book-only row becomes `NO_MACHINE_ID` unless an exact-title search finds a DOI — deliberately conservative: the first audit found 8 truncated SICI DOIs that were extraction artefacts, not file errors.
- Structural assertions fail the job: contiguous finding numbering `1..N`; expected headers; no literal `https://github.com/owner/repo` counted as real; no duplicate GitHub URL without a mechanism note; no empty confidence cell; required downgrade labels (`ETHICAL WARNING ONLY`, `BACKGROUND LENS — not UI design evidence`) present where the audit required them; banned strings still present where the audit required them.
- Count assertions recompute against `evidence/manifest.json` (25 domains / 627 findings / 332 tools / 625 unique DOIs / 154/154 sample; 50 paths / 150 practices / 1,566 entries / 96.4%). A legitimate change requires a reviewed two-file edit — "lockfile for evidence" (fs-20 A5).
- **Drift rule:** if `source_cell_sha256` changed for a finding and the PR has no evidence artifact for it, label `needs-reverify` and fail.

---

## 6. Resolver chain — `resolve.py`

Per citation, first identifier that yields a record wins; every attempt is logged:

1. **Crossref (primary).** `GET https://api.crossref.org/works/{doi}?mailto=<contact>` on Crossref REST v1. Polite pool is a *contact address*, not a secret: ≤8 lookups/s, concurrency ≤3 (official polite pool 10/s / 3). If 404 or a different registration agency → next step.
2. **OpenAlex (fallback + bulk + sampling).** `GET https://api.openalex.org/works/https://doi.org/{doi}?select=id,doi,title,authorships,publication_year`. For a batch of unresolved DOIs use `filter=doi:a|b|…` (≤100 per call); free key ≤30 req/s. `sample=N&seed=N` is the spot-check primitive. **Never call `/text`** (deprecated).
3. **Europe PMC / PubMed (third, for PMIDs and life-science cross-checks).** `GET https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json&tool=humanuxui&email=<contact>` (v0.3) and/or Europe PMC `search?query=DOI:…&resulttype=core&format=json`. Covers PMID-only rows (P24 f1, PMID 11079236 → Green MC / Brock TC, JPSP 79(5):701-721) that a DOI-only checker would silently skip.
4. **Legacy PII → DOI.** Crossref `alternative-id` maps `S0965856416303494` → `10.1016/j.tra.2016.04.012` (the E3 row). Resolve PII before comparing authors.
5. **On 429/503:** read `Retry-After`, exponential backoff with jitter, max 4 retries, serialise. Then verdict `NOT_FOUND` + quarantine. **Never cache a 429/5xx as a resolved record.**
6. **Cache:** key `sha256(identifier)`, value `{checked_at, registry, registry_version, result}` in `.cache/resolver`; CI cache key includes corpus hash + script hash + shard + **ISO week** (7-day max age; `restore-keys` reuse unchanged per-DOI records). Weekly scheduled run forces refresh.
7. **Sharding:** 8 DOI shards, stable order `sorted(identifiers)` modulo 8; 10 link shards by `paths-XX-YY.md`.

### 6.1 Comparison algorithm — `compare.py`

Normalise everything: lowercase, Unicode accent strip, punctuation → spaces, collapse whitespace, expand `et al.` conservatively. Then:

| Check | Rule | Catches |
| --- | --- | --- |
| Title | Jaccard token-set similarity **≥ 0.80** (design default from fs-26 G2.3; fs-05 §3.3 proposes a stricter 0.85 — **ratify one value in the ADR and record it in `evidence/config.json`**; tune with a labelled fixture set, never per-row) | E1, E2 |
| Author surname | **First-author surname must match.** When the in-file claim lists more than one author, every parseable surname must appear in the registry author array | **E3** |
| Year | Registry year within ±1 of claimed year | E1 (wrong-volume DOI) |
| Venue | Compare journal/venue when parseable; otherwise record "not checked", never "passed" | E2 |
| Confidence / labels | Explicit `HIGH|MEDIUM|LOW`; required downgrade labels present; banned strings absent on audited rows | E3 backstop |

Verdict: `MATCH` only if **every check that could run passed**; `MISMATCH` on any author/title/year contradiction; `NOT_FOUND` when no registry produced a record; `NO_MACHINE_ID` when the row has no resolvable identifier and no exact-title hit. `MISMATCH`/quarantine open one labelled issue with file + finding + expected vs resolved metadata + artifact link. **The Markdown is never auto-edited.**

### 6.2 Score — compute, never copy

Relevance labels are a *human judgement* (`PASS`/`WEAK`/`FAIL`) distinct from the machine verdict. `aggregate.py` recomputes:

```
score = (PASS + 0.5 × WEAK) / total        # floor 0.80, ADR §D1
```

and fails when: recomputed score < 0.80; the PR-stated score differs by > 0.01; any canonical row is `FAIL`; a table is padded to exactly 10 entries without the "quota intentionally not padded" note; a row lacks a mechanism/human-outcome tag; required labels are missing.

**Decision to ratify (do not let it happen silently):** a `MISMATCH` forces that row's relevance to `FAIL` regardless of its declared label; a quarantined row (`NOT_FOUND`/`NO_MACHINE_ID`) contributes **0** to the numerator — it is never silently counted as `PASS` or `WEAK` — and caps the overall verdict at `NEEDS WORK` until a human resolves it. An unresolved/quarantined row is not a green row.

---

## 7. Negative controls (`evidence/negative-controls.json`)

| Control | Expected verdict | Why |
| --- | --- | --- |
| `10.1037/0022-3514.79.1.146` (E1, wrong P03 f9 DOI) | `NOT_FOUND` / 404 | Historical false citation; proves the checker discriminates. Correct DOI `10.1037/0022-3514.81.1.146` → Lerner & Keltner, JPSP 81(1):146–159 |
| `10.1152/physrev.00037.2012` with expected author `Ullsperger` (E2) | `MISMATCH` | DOI resolves to the Iskander sepsis review — **existence is not truth**; correct DOI `10.1152/physrev.00041.2012` |
| `10.1016/j.tra.2016.04.012` with expected authors `Fan & Chen` (E3) | `MISMATCH` on author | OpenAlex/Crossref return Fan / Guthrie / Levinson; exact regression for the spot-check catch |
| `zzzznotarealrepo12345/nonexistent-project-xyz` | HTTP 404 in lychee | Repo-link negative control used in the real re-audit |
| `matomo-org/matomo` | HTTP 200 / documented redirect | Positive control for the link checker |

Gate rule: `controls.all_behaved_as_expected == true` is **mandatory**. A control that unexpectedly passes invalidates the whole run (verdict `NOT PROVEN`), because it means the detector is broken.

---

## 8. Spot-check — `spotcheck.py select|verify`

This automates the re-certification step that found E3: **3 findings × 12 corrected files = 36**.

- `select`: `random.Random(seed)`, files sorted lexicographically, `sample(sorted(eligible_ids), 3)`. Deterministic for a fixed seed and input order. Commit `evidence/spotcheck-selection.json` so a reviewer can reproduce the exact 36 rows without trusting the script.
- `exclude-corrected`: the mandatory list of rows the fix list touched (fs-05 §3.4 enumerates P03 f9; P18 f4/f22; P16 f16–18; P22 f28/f33/f34; P24 flagged refs; P19 f16; P25 f12; P10 f4; P21 f17; P23 f7–11; P05 f18; P07 f11). **Reconcile the exact P19 finding numbers against the audit's own published corrected-row list before freezing** — the point is to inspect what the fix list *missed*; sampling corrected rows defeats it.
- `verify`: re-resolve using a **different registry** than the primary (OpenAlex + Europe PMC), checking `title, authors, year, confidence, required-labels` and absence of banned strings (no `Fan & Chen` anywhere in P19).
- Pass condition: `36/36 MATCH` **and** controls behaved **and** zero quarantined rows silently green. One `MISMATCH` blocks merge and opens an issue — the behaviour that turned the historic 35/36 into a mandatory one-line fix.
- **Seeds:** PR = `20261129` (fixed regression); weekly cron = `int(ISO week)` (rotating discovery). Never substitute one for the other.

---

## 9. Independent-reviewer enforcement

Machine checks produce evidence; they do not approve. Enforcement is structural (fs-26 G0):

- `.github/CODEOWNERS`: `research/**` and `psychology-research/**` → `@HUMANUXUI/re-auditors`; `/.github/CODEOWNERS` and `/.github/workflows/**` → maintainers, so the gate cannot be edited by the author alone.
- Branch protection on `main`: **≥2 approvals**, review from code owners, **approval of the most recent reviewable push by someone other than the pusher**, dismiss stale approvals on new commits, **no admin bypass**. One ruleset repeats the 2-approval rule (rulesets aggregate most-restrictive-wins).
- **CODEOWNERS alone is insufficient** — GitHub accepts any one owner's approval; the "different from pusher" setting is what actually implements the independence rule. Verify by having an author try to approve their own PR and observing the rejection.
- The named re-auditor runs the ≥3-per-file spot-check with live lookups and commits raw metadata to `reviews/re-audit-<date>.md`. A "correction applied" note is never proof: reopen the file and re-resolve every new citation.
- AI review (if any) is a **self-hosted local model only** (ADR §D3): advisory, never an approver, never counts toward the 2 approvals. No paid/proprietary reviewer receives manuscript text.
- Rotate the re-auditor roster; "different from pusher" is the floor, not the whole policy. Gate health is itself checked (OpenSSF Scorecard: Code Review / Branch Protection checks).

---

## 10. CI wiring

`.github/workflows/evidence-gate.yml` (pinned action SHAs + workflow lockfile per ADR §D1):

```yaml
on:
  pull_request:
    paths: ['research/**/*.md','psychology-research/**/*.md','evidence/**','scripts/**','.github/workflows/**']
  push: { branches: [main] }
  schedule:
    - cron: '17 4 * * 1'    # weekly: DOI sweep + rotating-seed spot-check
    - cron: '23 5 1 * *'    # monthly: 1,566-link sweep, archived-flag warnings
  workflow_dispatch:        # on-demand; cron may be delayed, never minute-precise
permissions: { contents: read, issues: write, pull-requests: write }
concurrency: { group: evidence-${{ github.ref }}, cancel-in-progress: true }
```

- Jobs: `extract` → `resolve-doi` (8 shards, `fail-fast: false`) / `spotcheck-36` / `resolve-links` (changed files only on PRs) → `aggregate` (`if: always()`).
- Actions pinned to verified versions at adoption: checkout 7.0.1, cache 6.1.0, upload-artifact 7.0.2, download-artifact 8.0.2, `actions/checkout` fork-PR refusal default — **use `pull_request`, never `pull_request_target`**, and never add `allow-unsafe-pr-checkout`.
- Only send **identifiers and titles** to external registries (DOI/PMID), never manuscript text; `OPENALEX_KEY` is an optional free key secret, `mailto` is a contact address, not a credential.
- `aggregate` posts one PR comment (per-row verdict matrix) and opens one labelled issue per `MISMATCH`/quarantined row; **never auto-merges, never auto-edits research text**. `release-please` is gated behind `needs: aggregate`.
- **Rollout:** two weeks report-only (tune publisher 403s and truncated SICI quarantine), then convert to the uniquely named required check `evidence-gate / aggregate` and add the branch-protection ruleset. Dependabot (default; never both it and Renovate) keeps pins fresh; PR lane is offline/deterministic, live lane is nightly and cached (fs-20 A8).
- Portability: all logic lives in `scripts/` + `justfile`; if the forge moves to Codeberg/Forgejo, only the enforcement wiring changes. `act` ≥ v0.2.97 is an optional local rehearsal, never the required check.

---

## 11. Exact tests that would have caught E1, E2 and E3

These are concrete regression cases. Each is a committed fixture + assertion; they run in the **offline MVP lane** using recorded 2026-11-29 registry metadata, then unchanged against live registries in the nightly lane.

```python
# tests/test_compare.py — pytest-style, also callable as plain assertions

def test_E1_false_doi_p03_f9_is_not_found():
    # as written: 10.1037/0022-3514.79.1.146 (claimed: Lerner & Keltner,
    # "Fear, anger, and risk", JPSP, 1998)
    row = fixture("psychology/P03.md", finding=9)
    verdict = compare(row, snapshot="10.1037/0022-3514.79.1.146")
    assert verdict.status == "NOT_FOUND"          # 404 → quarantine, never pass
    assert verdict.contributes_to_score is False  # cannot silently count PASS
    assert verdict.issue_label == "evidence-gate"
    # positive counterpart: correct DOI resolves and matches
    assert compare(row, snapshot="10.1037/0022-3514.81.1.146").status == "MATCH"

def test_E2_sepsis_doi_is_title_author_mismatch_despite_http_200():
    # as written: 10.1152/physrev.00037.2012 (claimed: Ullsperger et al.)
    row = fixture("psychology/P18.md", finding=4)
    verdict = compare(row, snapshot="10.1152/physrev.00037.2012")
    assert verdict.http_status == 200             # the old check passed here
    assert verdict.status == "MISMATCH"           # ...but title/author contradict
    assert "Iskander" in verdict.resolved_authors
    assert "Ullsperger" not in verdict.resolved_authors
    assert compare(row, snapshot="10.1152/physrev.00041.2012").status == "MATCH"

def test_E3_fan_chen_author_error_caught_two_ways():
    # P19 f10/f11: "Fan, Y., & Chen, X. (2016)", PII S0965856416303494, no DOI
    row = fixture("psychology/P19.md", finding=10)
    # (a) completeness: PII-only row must add a DOI or carry LOW + "DOI not available"
    assert compare(row).status in {"MISMATCH", "NO_MACHINE_ID"}
    # (b) after PII→DOI via alternative-id, the author-list check fires
    row_with_doi = with_doi(row, "10.1016/j.tra.2016.04.012")
    verdict = compare(row_with_doi)
    assert verdict.status == "MISMATCH"
    assert verdict.failed_check == "author_surname"
    assert "Chen" in verdict.claimed_surnames
    assert "Chen" not in verdict.resolved_surnames
    assert set(verdict.resolved_surnames) == {"Fan", "Guthrie", "Levinson"}
    # (c) regression guard: banned string found by Vale House rule is a failure
    assert vale_rule("NoRepeatAttribution").matches("Fan, Y., & Chen, X.")
```

Supporting assertions that must be present:
- **Negative controls:** `pytest tests/test_controls.py` asserts all five controls in §7 return their expected verdicts — including a control that *resolves to the wrong work* and one that *resolves correctly but with the wrong author*. If any control's actual verdict equals a pass when a failure was expected, `controls.all_behaved_as_expected = false` → run invalid.
- **Spot-check reproduction:** `pytest` asserts `spotcheck select --seed 20261129 --per-file 3 --files <12 files>` reproduces the committed 36-row selection **byte-for-byte**, and that none of the 36 is in `corrected-rows.json`.
- **Score recomputation:** fixture with 8 PASS + 2 WEAK → `(8+1)/10 = 0.90` passes; 7 PASS + 2 WEAK + 1 FAIL → `0.80` but **fails** because a canonical row is `FAIL`; a quarantined row counted as PASS → assertion fails (no silent green).
- **Gate self-test (Bats):** corrupt `manifest.json` (`1566` → `1500`), break a DOI fixture, and delete a control fixture; each must make `scripts/verify-project.sh` exit non-zero. "A gate that has never been observed failing is not evidence" (fs-20 Stage 4).

---

## 12. Definition of done / acceptance sequence

1. **Stage 0 prerequisite:** git repo exists, corpora committed unchanged, `manifest.json` / `corrected-rows.json` / `negative-controls.json` committed. Nothing in this blueprint runs before that.
2. **MVP green:** `just verify` from a clean laptop with no network; E1/E2/E3 tests pass; Bats meta-tests prove the gate fails on corrupted input. Report labelled `NOT PROVEN (offline fixtures)`.
3. **Parser/sidecar:** `extract` produces 625 unique DOIs and 1,566 GitHub URLs from the current tree; counts deep-equal the manifest.
4. **Live resolver CI (report-only):** 8 shards + spot-check + link lane; two weeks of tuning; no 429 cached as success.
5. **Enforce:** required check `evidence-gate / aggregate`, CODEOWNERS + branch protection + ruleset, release gated; author self-approval rejected in a live drill.
6. **Scheduled re-audit:** weekly rotating-seed DOI spot-check, monthly link sweep, `report.json` published back into the repo next to the 96.4% / 154/154 claims.
7. **Certify a batch:** named independent re-auditor runs the 36-finding check with live lookups, commits `reviews/re-audit-<date>.md`, and only then is the batch published as doctrine.

---

## 13. Honesty notes

- **This is a design, not a passing check.** No code has been written, no resolver called by this blueprint, no score recomputed. The 96.4% / 154/154 / 625 / 1,566 figures are quoted from the certified reports, not independently re-measured here.
- Source facts traced to: ADR §D1 Stage 1 (four bullets), `JOHARI-ANALYSIS.md` §§1–3 and P1 item 4, fs-05 §§3.1–3.8 and §4, fs-20 §"test targets"/A3/A5/A7/A8, fs-26 §"three errors"/G0–G4. Registry facts (Fan/Guthrie/Levinson, PII `S0965856416303494`, PMID 11079236 → Green & Brock) were verified live in those research sessions; this document did not re-open the registries.
- Two numeric thresholds conflict in the sources: title similarity **≥0.85** (fs-05 §3.3) vs Jaccard **≥0.80** (fs-26 G2.3). This blueprint uses 0.80 as a design default and requires ratification + a labelled fixture set; the value must live in `evidence/config.json`, not in code.
- The relevance-label → machine-verdict coupling in §6.2 (MISMATCH ⇒ FAIL; quarantine ⇒ zero, caps verdict) is **new policy derived from the "never fail open" rule**, not a verbatim ADR sentence — ratify it explicitly.
- Version numbers (just 1.59.0, Python 3.15.2, Bats 1.14.0, checkout 7.0.1, mise 2026.11.14, lychee 0.24.2) are 2026-11-29 snapshots and must be pinned/verified at adoption; Dependabot exists because pins age.
- GitHub Actions remains the one recommendation in tension with "open source at every layer" (proprietary platform, portable workflow YAML). All evidence is plain text and exportable; the `just verify` core runs anywhere.
