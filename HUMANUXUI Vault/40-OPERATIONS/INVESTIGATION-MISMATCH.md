<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Investigation I-1 — forensic resolution of the two LIVE-AUDIT-36 MISMATCH findings

**Role:** investigation agent I-1 (false-citation forensic analyst).
**Scope:** the 2 `MISMATCH` rows in `evidence/live-audit-36.md` / `evidence/live-audit-36.json` (sampled re-audit, checked_at 2026-11-29T03:12:45Z).
**Constraint honoured:** no corpus file was edited. This is an investigation note, **not** a certification, not a gate-state change. The source audit remains `AUDIT-INCOMPLETE` / `gate: FAIL` (2 MISMATCH + 8 RESOLVER_ERROR rows).
**Rule applied:** a MISMATCH is neither proof of error nor noise. Each was resolved against primary registry records and the side at fault identified explicitly.

## Method

For each finding: (1) the in-file citation was read from the corpus markdown; (2) the DOI was independently resolved against Crossref REST and OpenAlex, and checked against Europe PMC (PubMed proxy) where applicable; (3) exact title, author surnames and year were compared; (4) the audit's own claim parser (`scripts/live_audit_36.py`, `_extract_title` L98-118 / `parse_citation` L121-142) and the comparator (`scripts/compare_metadata.py`, `surnames` L216-229 / `compare` L252-265) were re-run locally on the exact corpus cell to identify the origin of the flag. Only public DOIs were egressed.

---

## Case 1 — P08-f04

| Field | Value |
| --- | --- |
| Corpus file / finding | `psychology-research/P08-hci-psychology.md`, line 14, table row 4 — finding id **P08-F04** (audit id `P08-f04`) |
| DOI | `10.1145/3313831.3376878` |
| In-file claim (verbatim citation cell) | "Liu, W., Gori, J., et al. (2020). How Relevant is Hick's Law for HCI? *Proceedings of CHI 2020*. DOI: 10.1145/3313831.3376878 — https://dl.acm.org/doi/10.1145/3313831.3376878" |
| Crossref record | Title: `How Relevant is Hick's Law for HCI?` · Authors: Liu, Wanyu; Gori, Julien; Rioul, Olivier; Beaudouin-Lafon, Michel; Guiard, Yves · Year: 2020 · type: proceedings-article · container: *Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems* · HTTP 200 |
| OpenAlex record | Title: `How Relevant is Hick's Law for HCI?` · Authors: Wanyu Liu; Julien Gori; Olivier Rioul; Michel Beaudouin-Lafon; Yves Guiard · Year: 2020 · type: conference-paper · venue: CHI Conference on Human Factors in Computing Systems · HTTP 200 |
| Europe PMC (PubMed proxy) | 0 hits — CHI proceedings are not PubMed-indexed; not applicable as a third source |
| Exact title | Corpus `How Relevant is Hick's Law for HCI?` = Crossref = OpenAlex (the audit measured Jaccard 1.0). **Agrees.** |
| Exact author surnames | Corpus names **Liu, Gori** then `et al.`; registry (both) names **Liu, Gori, Rioul, Beaudouin-Lafon, Guiard**. The two named authors are the true first two authors, in the correct order; `et al.` explicitly signals the remaining three. Not a false or invented author list. |
| Year | Corpus 2020 = Crossref 2020 = OpenAlex 2020. **Agrees.** |
| **Verdict** | **REGISTRY_VARIATION** — same work; the corpus uses a conventional abbreviated author list (`et al.`), the registries carry the complete five-author list. **Not** CORPUS_ERROR (the citation text is accurate), **not** WRONG_WORK (the DOI resolves to the cited paper). |
| Which side is wrong | Neither the corpus citation nor either registry is wrong. The flag is produced by the audit comparator: `parse_citation` harvests only the two explicit surnames `('Liu, W.', 'Gori, J.')` and `compare()` then demands exact author-set equality, so a legitimate `et al.` abbreviation is scored as a mismatch. |
| Recommended action | **No corpus correction required.** Fix the verifier, not the citation: treat `et al.`/`et al` in `AUTHOR_RE` parsing as "partial author list" and accept the named surnames as an ordered subset of the registry surnames (keep strict equality when no abbreviation marker is present). Optional hardening only, if the project wants every row machine-exact: `Liu, W., Gori, J., Rioul, O., Beaudouin-Lafon, M., & Guiard, Y. (2020). How Relevant is Hick's Law for HCI? In Proceedings of the 2020 CHI Conference on Human Factors in Computing Systems (CHI '20). DOI: 10.1145/3313831.3376878` — this is a style/verifiability enhancement, **not** a correction of an error. |

**URLs used**

- https://api.crossref.org/works/10.1145/3313831.3376878
- https://api.openalex.org/works/https://doi.org/10.1145/3313831.3376878
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1145%2F3313831.3376878%22&format=json
- https://dl.acm.org/doi/10.1145/3313831.3376878 (URL as printed in the corpus; landing page not used as the metadata authority)

---

## Case 2 — P25-f02

| Field | Value |
| --- | --- |
| Corpus file / finding | `psychology-research/P25-anthropology-practice.md`, line 14, table row 2 — finding id **P25-F02** (audit id `P25-f02`) |
| DOI | `10.1037/ppm0000065` |
| In-file claim (verbatim citation cell) | "McDaniel, B. T., & Coyne, S. M. (2016). "Technoference": The interference of technology in couple relationships and implications for women's personal and relational well-being. *Psychology of Popular Media Culture*, 5(1), 85–98. DOI: 10.1037/ppm0000065 — https://doi.org/10.1037/ppm0000065" |
| Crossref record | Title: `"Technoference": The interference of technology in couple relationships and implications for women's personal and relational well-being.` · Authors: McDaniel, Brandon T.; Coyne, Sarah M. · Year: 2016 · type: journal-article · container: *Psychology of Popular Media Culture* · HTTP 200 |
| OpenAlex record | Title: `"Technoference": The interference of technology in couple relationships and implications for women's personal and relational well-being.` · Authors: Brandon T. McDaniel; Sarah Marie Coyne · Year: 2016 · type: article · venue: Psychology of Popular Media Culture · HTTP 200 |
| Europe PMC (PubMed proxy) | 0 hits — journal is not PubMed-indexed; no third-source record exists |
| Exact title | Corpus citation title is the full `“Technoference”: The interference of technology in couple relationships and implications for women's personal and relational well-being`, i.e. **the same title** as Crossref and OpenAlex (only terminal punctuation differs). **Agrees.** The audit's reported Jaccard 0.059 is not a corpus/registry disagreement — see "Which side is wrong". |
| Exact author surnames | Corpus **McDaniel, Coyne** = Crossref **McDaniel, Coyne** = OpenAlex **McDaniel, Coyne**. **Agrees.** |
| Year | Corpus 2016 = Crossref 2016 = OpenAlex 2016. **Agrees.** |
| **Verdict** | **REGISTRY_VARIATION** — same work; the corpus citation and both registries agree on title, both authors and year. The scanned difference is between the *harvested short label* and the full registry title, not between the corpus text and the registry. **Not** CORPUS_ERROR (the citation is verbatim-correct), **not** WRONG_WORK. |
| Which side is wrong | The corpus text is correct and the registries are correct. The flag is a **harvester artifact**: `_extract_title` (L106-109) sees the leading curly quote in `"Technoference": The interference ...` and returns only the text inside the quotes — `Technoference` (13 chars) — as the whole claimed title. Local re-run of `parse_citation` on the exact cell returns `title='Technoference', authors=('McDaniel, B. T.', 'Coyne, S. M.'), year=2016`. Jaccard(`Technoference`, full registry title) = 1/17 = 0.0588, exactly the audit value. The quoted nickname is part of a legitimate title, not an alternate/translated title. |
| Recommended action | **No corpus correction required.** Fix the parser: when a quoted leading phrase is followed by `:` and more text before the journal italic boundary, take the text up to the `[.,?!] *` boundary as the title (or at minimum require the extracted title to share the registry token set before flagging). Do not edit the faithful citation. |

**URLs used**

- https://api.crossref.org/works/10.1037/ppm0000065
- https://api.openalex.org/works/https://doi.org/10.1037/ppm0000065
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1037%2Fppm0000065%22&format=json
- https://doi.org/10.1037/ppm0000065 (URL as printed in the corpus)

---

## Summary

| Finding | DOI | Verdict | Corpus text wrong? | Registry wrong? | Source of MISMATCH |
| --- | --- | --- | --- | --- | --- |
| P08-f04 | 10.1145/3313831.3376878 | REGISTRY_VARIATION | No | No | `et al.` abbreviation vs. full 5-author registry list; strict author-set equality in comparator |
| P25-f02 | 10.1037/ppm0000065 | REGISTRY_VARIATION | No | No | `_extract_title` captured only the quoted nickname `Technoference`; full title matches registry |

**Does the certified corpus need correction? No.** For both findings the primary records (Crossref and OpenAlex, mutually corroborating, HTTP 200) confirm the in-file citation's DOI, title and year, and the named authors; neither DOI points to a different work. There is no CORPUS_ERROR, so no documented citation correction and no corrected text is required — editing the corpus would introduce an error where none exists. The two MISMATCH verdicts are false positives of the sampled audit's claim-parsing/comparison layer (documented above), and the remedial action belongs in `scripts/live_audit_36.py` / `scripts/compare_metadata.py`.

**Certification statement:** this note does not claim, imply or restore certification. It resolves two mismatch findings only. The sampled audit remains non-proving (`AUDIT-INCOMPLETE`, 8 unresolved RESOLVER_ERROR rows, unsampled rows not verified); a fresh full audit after verifier fixes is required before any readiness claim.

Evidence consulted: `evidence/live-audit-36.md` (L59, L70), `evidence/live-audit-36.json` (P08-f04 L1307-1338, P25-f02 L1598-1626), `scripts/resolve_live.py`, `scripts/compare_metadata.py`, `scripts/live_audit_36.py`, `canonical/data/findings.jsonl` (P08-F04 L179, P25-F02 L606), and the two corpus files cited above.
