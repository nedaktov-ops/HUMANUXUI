# C-2 — Completeness / coverage audit (future-stack analysis)

**Auditor:** C-2 completeness auditor (coverage verifier). **Method:** independent recomputation from disk — no analyst self-report was trusted. All figures below were counted by parsing the 26 source files and the JSON evidence directly.

## Reconciliation table

| Metric | Independently computed from disk | Evidence claim | Reconciles |
|---|---:|---:|---|
| `fs-*.md` files | 26 | (26 files expected) | YES |
| Recommendation rows (9-column header parse) | 457 | inventory `recommendation_count` = 457 | YES |
| Inventory `recommendations` records | 457 | 457 | YES |
| Unique URLs | 764 | inventory `unique_urls` = 764 | YES |
| Inventory `links` keys | 764 | 764 | YES |
| Total URL occurrences | 1,098 | inventory link occurrence refs = 1,098; slice occurrence sum = 1,098 | YES |
| Union of 6 link slices (unique URLs) | 764 | 764 | YES |
| URLs in >1 slice (double-assignment) | 0 | expected 0 | YES |
| URLs in no slice | 0 | expected 0 | YES |
| Per-file recommendation counts | 26/26 match inventory | inventory per-file counts | YES |
| Recommendation cell content (tool/version/source/confidence/decision) | 0 mismatches | inventory values | YES |
| Recommendation keys (file, row) | sets identical, 457 each | inventory keys | YES |
| All 6 required sections present | 26/26 files | expected 26/26 | YES |
| Inventory URLs found as substring in a source file | 764/764 | expected 764/764 | YES |
| Inventory occurrence refs pointing to real file:line containing the URL | 1,098/1,098 valid | expected 1,098 | YES |
| Per-URL occurrence lists identical between inventory and slices | 764/764 | expected 764/764 | YES |

Note on the raw-regex cross-check: a naive `https?://` regex that stops at `{`, `}`, `"`, `'`, `…` and `(` yields 757 unique URLs / 1,096 occurrences. The 7-unique-URL and 2-occurrence deltas are entirely extraction artifacts of that regex (e.g. `https://doi.org/{DOI}`, `https://github.com/a/b'`, `https://humanuxui.org/schemas/finding.schema.json"`). Every one of the inventory's 764 URLs was independently confirmed to appear as a literal substring in at least one of the 26 files, and all 1,098 occurrence references were confirmed to resolve to a real line. No real URL is missing.

## Per-file counts (independently parsed)

| File | Rec rows | URL occurrences | Unique URLs in file | Row range | Six sections |
|---|---:|---:|---:|---|---|
| fs-01.md | 18 | 35 | 25 | 1–18 | all 6 present |
| fs-02.md | 15 | 36 | 29 | 1–15 | all 6 present |
| fs-03.md | 16 | 56 | 46 | 1–16 | all 6 present |
| fs-04.md | 18 | 52 | 43 | 1–18 | all 6 present |
| fs-05.md | 20 | 47 | 42 | 1–20 | all 6 present |
| fs-06.md | 15 | 29 | 21 | 1–15 | all 6 present |
| fs-07.md | 18 | 39 | 30 | 1–18 | all 6 present |
| fs-08.md | 19 | 63 | 55 | 1–19 | all 6 present |
| fs-09.md | 23 | 36 | 29 | 1–23 | all 6 present |
| fs-10.md | 18 | 31 | 24 | 1–18 | all 6 present |
| fs-11.md | 17 | 40 | 30 | 1–17 | all 6 present |
| fs-12.md | 16 | 37 | 27 | 1–16 | all 6 present |
| fs-13.md | 15 | 49 | 36 | 1–15 | all 6 present |
| fs-14.md | 19 | 35 | 27 | 1–19 | all 6 present |
| fs-15.md | 20 | 24 | 24 | 1–20 | all 6 present |
| fs-16.md | 19 | 78 | 37 | 1–19 | all 6 present |
| fs-17.md | 17 | 44 | 29 | 1–17 | all 6 present |
| fs-18.md | 17 | 59 | 43 | 1–17 | all 6 present |
| fs-19.md | 17 | 45 | 39 | 1–17 | all 6 present |
| fs-20.md | 19 | 55 | 45 | 1–19 | all 6 present |
| fs-21.md | 20 | 39 | 25 | 1–20 | all 6 present |
| fs-22.md | 18 | 35 | 20 | 1–18 | all 6 present |
| fs-23.md | 21 | 57 | 44 | 1–21 | all 6 present |
| fs-24.md | 15 | 37 | 33 | 1–15 | all 6 present |
| fs-25.md | 14 | 19 | 15 | 1–14 | all 6 present |
| fs-26.md | 13 | 21 | 20 | 1–13 | all 6 present |
| **TOTAL** | **457** | **1098** | **764 (global)** | — | **26/26** |

## Six required sections — check result

All 26 files contain all six required sections. Heading text varies (numbered `## 1. Scope paragraph` vs plain `## Scope`; `## Do not use / retire — deliberately avoided`; `## What would break this recommendation — assumptions and watch signals`; `## Adoption path (…)`; `## Honesty notes`), so matching allowed an optional numeric prefix and trailing qualifiers. Zero files failed.

## URL → link-slice assignment — check result

All 764 unique URLs are assigned to exactly one of the 6 slices. Slice sizes: 128 + 128 + 127 + 127 + 127 + 127 = 764 unique URLs; occurrence sums 186 + 178 + 183 + 187 + 182 + 182 = 1,098. No URL is outside all slices, no URL is in two slices, and every slice occurrence list is byte-identical to the inventory occurrence list. **URLs not in any slice: none.**

## Recommendation-row coverage by L-1..L-6 assignments

The expected assignment reports `evidence/future-stack-analysis/L-1.md` … `L-6.md` **do not exist** (a repository-wide search for any `L-*` file returned nothing). Therefore 0 of 457 recommendation rows are covered by an L-report; 457 are uncovered. Per the audit instruction, the exact uncovered list is enumerated here by file + row (all are contiguous ranges):

| File | Uncovered rows (file + row) | Count |
|---|---|---:|
| fs-01.md | rows 1–18 (each row 1, 2, …, 18 is uncovered) | 18 |
| fs-02.md | rows 1–15 (each row 1, 2, …, 15 is uncovered) | 15 |
| fs-03.md | rows 1–16 (each row 1, 2, …, 16 is uncovered) | 16 |
| fs-04.md | rows 1–18 (each row 1, 2, …, 18 is uncovered) | 18 |
| fs-05.md | rows 1–20 (each row 1, 2, …, 20 is uncovered) | 20 |
| fs-06.md | rows 1–15 (each row 1, 2, …, 15 is uncovered) | 15 |
| fs-07.md | rows 1–18 (each row 1, 2, …, 18 is uncovered) | 18 |
| fs-08.md | rows 1–19 (each row 1, 2, …, 19 is uncovered) | 19 |
| fs-09.md | rows 1–23 (each row 1, 2, …, 23 is uncovered) | 23 |
| fs-10.md | rows 1–18 (each row 1, 2, …, 18 is uncovered) | 18 |
| fs-11.md | rows 1–17 (each row 1, 2, …, 17 is uncovered) | 17 |
| fs-12.md | rows 1–16 (each row 1, 2, …, 16 is uncovered) | 16 |
| fs-13.md | rows 1–15 (each row 1, 2, …, 15 is uncovered) | 15 |
| fs-14.md | rows 1–19 (each row 1, 2, …, 19 is uncovered) | 19 |
| fs-15.md | rows 1–20 (each row 1, 2, …, 20 is uncovered) | 20 |
| fs-16.md | rows 1–19 (each row 1, 2, …, 19 is uncovered) | 19 |
| fs-17.md | rows 1–17 (each row 1, 2, …, 17 is uncovered) | 17 |
| fs-18.md | rows 1–17 (each row 1, 2, …, 17 is uncovered) | 17 |
| fs-19.md | rows 1–17 (each row 1, 2, …, 17 is uncovered) | 17 |
| fs-20.md | rows 1–19 (each row 1, 2, …, 19 is uncovered) | 19 |
| fs-21.md | rows 1–20 (each row 1, 2, …, 20 is uncovered) | 20 |
| fs-22.md | rows 1–18 (each row 1, 2, …, 18 is uncovered) | 18 |
| fs-23.md | rows 1–21 (each row 1, 2, …, 21 is uncovered) | 21 |
| fs-24.md | rows 1–15 (each row 1, 2, …, 15 is uncovered) | 15 |
| fs-25.md | rows 1–14 (each row 1, 2, …, 14 is uncovered) | 14 |
| fs-26.md | rows 1–13 (each row 1, 2, …, 13 is uncovered) | 13 |
| **TOTAL UNCOVERED** | | **457** |

## C-1-sections.md coverage

`evidence/future-stack-analysis/C-1-sections.md` **does not exist** (no `*C-1*` file exists anywhere in the repository). As a report, it covers 0 of the 26 files. Independently, I confirmed 26/26 files pass the six-section check (section table above), but that is my own measurement, not the missing report's claim.

## Exact list of uncovered items

1. **Recommendation rows — 457 uncovered by L-1..L-6 assignments:** every row of every file. By file+row:

   - `fs-01.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18
   - `fs-02.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
   - `fs-03.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16
   - `fs-04.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18
   - `fs-05.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20
   - `fs-06.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
   - `fs-07.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18
   - `fs-08.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19
   - `fs-09.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23
   - `fs-10.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18
   - `fs-11.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
   - `fs-12.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16
   - `fs-13.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
   - `fs-14.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19
   - `fs-15.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20
   - `fs-16.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19
   - `fs-17.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
   - `fs-18.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
   - `fs-19.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17
   - `fs-20.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19
   - `fs-21.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20
   - `fs-22.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18
   - `fs-23.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21
   - `fs-24.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
   - `fs-25.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14
   - `fs-26.md`: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13

2. **Sections report — `C-1-sections.md` absent:** 0/26 files covered by that report (files: fs-01.md … fs-26.md, all 26). Independently verified all 26 pass, but the report itself is missing.

3. **URLs — none uncovered:** all 764 URLs are in exactly one slice; no URL is missing from every slice. No uncovered URL to list.

## Final verdict

**GAPS FOUND.**

All source-data reconciliation passes cleanly (26 files, 457 rows, 764 URLs, 1,098 occurrences, 26/26 six-section check, 764/764 URL slice assignment with zero orphans and zero duplicates). The gaps are in the *assignment/report layer*, not the source data: (a) the six L-1..L-6 recommendation-assignment reports are absent, leaving all 457 rows without their specified L-assignment coverage; (b) `C-1-sections.md` is absent, leaving all 26 files without the specified sections-report coverage. Both gaps are enumerated exactly above; no URL-level gap exists.

---

## FINAL COVERAGE RE-CHECK — 2026-11-29

Re-opened every file from disk; recomputed all figures independently. Analyst self-reports were not trusted.

| Check | Recomputed from disk | Result |
|---|---|---|
| All 8 analysis files exist and are non-empty | L-1 61,355 B; L-2 34,458 B; L-3 31,046 B; L-4 37,895 B; L-5 39,369 B; L-6 30,742 B; C-1-sections 65,279 B; C-2-coverage 10,518 B | PASS |
| Inventory rows / files | 457 recommendation rows across 26 files (fs-01…fs-26) | PASS |
| Slice counts | 128 / 128 / 127 / 127 / 127 / 127 (declared `count` = number of `links` keys in every slice) | PASS |
| Unique URLs | 764 inventory URLs = 764 slice URLs | PASS |
| Slice assignment | 764 URLs in exactly one slice; 0 orphans; 0 double-assigned | PASS |
| URL occurrences | 1,098; inventory occurrence lists byte-identical to slice occurrence lists | PASS |
| C-1-sections.md covers all 26 files | 26 distinct `**fs-NN**` per-file section-table rows; missing: none | PASS |
| No fabricated coverage numbers | L-1 claims 76 tabulated rows (sub-tables 24+13+10+9+20 = 76; recomputed 76 valid `fs-NN rN` refs); C-1 claims 26 files (26 rows); slice counts in L files match recomputed 128/128/127/127/127/127 | PASS |
| **Each L file tabulates every recommendation in its assigned slice** | **Union of all 6 L files references only 144 of 457 inventory rows (313 uncovered)** | **FAIL** |

Per-L-file recomputed inventory-row references (robust extraction covering `fs-NN rN`, the `file | row` ten-column table, and `fs-NN.md:LINE` mapped through the 457 line→row positions):

| L file | Distinct inventory rows referenced | Claimed sub-table rows |
|---|---:|---|
| L-1 | 76 | 76 (24+13+10+9+20) |
| L-2 | 5 | 31 tool rows (bespoke table) |
| L-3 | 18 | 16 recommendation rows |
| L-4 | 19 | 23 `file|row` rows |
| L-5 | 32 | 31 `file|row` rows |
| L-6 | 0 | 30 recommendation rows |

The L files are topical **neglected-capability hunter** analyses: L-2 and L-6 tabulate new capability/tool rows and contain only 5 and 0 identifiable inventory `file,row` references respectively. Under any reading of "one table row per recommendation in its assigned slice", the 457 recommendation rows are **not** covered by the six L reports; 313 rows have no table row in any L file.

### Exact residual list — 313 recommendation rows not referenced in any L file (file, row)

| File | Uncovered rows | Count |
|---|---|---:|
| fs-01.md | 2, 5, 6, 7, 8, 10, 12, 13, 14, 16, 17 | 11 |
| fs-02.md | 1, 4, 8, 9, 15 | 5 |
| fs-03.md | 2, 4, 5, 7, 9, 10, 12, 15, 16 | 9 |
| fs-04.md | 2, 3, 4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 15 |
| fs-05.md | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 14, 16, 17, 18, 20 | 16 |
| fs-06.md | 1, 2, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14 | 12 |
| fs-07.md | 1, 2, 3, 5, 7, 8, 10, 12, 13, 15, 16, 17, 18 | 13 |
| fs-08.md | 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 19 | 15 |
| fs-09.md | 1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 18, 20, 21, 22, 23 | 19 |
| fs-10.md | 1, 2, 3, 4, 5, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 16 |
| fs-11.md | 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 16, 17 | 14 |
| fs-12.md | 2, 4, 5, 7, 9, 10, 11, 13, 14 | 9 |
| fs-13.md | 2, 3, 4, 6, 7, 9, 11 | 7 |
| fs-14.md | 3, 9, 11, 12, 14, 15 | 6 |
| fs-15.md | 4, 5, 6, 8, 9, 10, 13, 14, 15, 17, 20 | 11 |
| fs-16.md | 2, 3, 5, 6, 9, 10, 11, 12, 13, 14, 17, 19 | 12 |
| fs-17.md | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | 17 |
| fs-18.md | 3, 5, 7, 9, 13, 15, 17 | 7 |
| fs-19.md | 4, 5, 7, 8, 9, 11, 12, 14, 16 | 9 |
| fs-20.md | 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 14, 15, 17, 18, 19 | 15 |
| fs-21.md | 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17 | 13 |
| fs-22.md | 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 17, 18 | 15 |
| fs-23.md | 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20, 21 | 18 |
| fs-24.md | 2, 4, 5, 7, 8, 9, 11, 12, 14, 15 | 10 |
| fs-25.md | 1, 2, 3, 5, 7, 10, 11, 13, 14 | 9 |
| fs-26.md | 2, 3, 4, 5, 7, 8, 9, 10, 11, 13 | 10 |
| **TOTAL** | | **313** |

### Verdict

**GAPS FOUND.**

All factual/count checks pass: the eight files exist and are non-empty; 26 files / 457 rows / 764 URLs / six slice counts 128/128/127/127/127/127 reconcile; every URL is in exactly one slice with zero orphans; C-1-sections.md has a section row for each of the 26 files; and no claimed coverage number is fabricated. The single residual gap is recommendation-row coverage by the L reports: only 144/457 rows are referenced across all six L files, leaving the 313 rows listed above without a table row in any L file. No URL-level gap remains.
