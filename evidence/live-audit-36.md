<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Live audit 36 — sampled re-audit

**CAVEAT: sampled re-audit; unsampled rows not verified; not a certification gate**

- **checked_at:** 2026-11-29T03:40:03Z
- **registry:** Crossref -> OpenAlex -> Europe PMC
- **sample_size:** 40
- **resolver:** live (Crossref -> OpenAlex -> Europe PMC)
- **threshold:** Jaccard 0.80; year +/-1
- **requests:** 80 (<= 4/s, 3 retries max)
- **outcome:** AUDIT-COMPLETE

HTTP 200 is not truth: a resolved record is still compared token-by-token against the in-file claim. 429/5xx are never cached as success. Only the public DOI/PMID is egressed; no corpus prose is sent to a third party.

## Verdict counts

| Verdict | Count |
| --- | ---: |
| MATCH | 40 |
| MISMATCH | 0 |
| NOT_FOUND | 0 |
| NO_MACHINE_ID | 0 |
| RESOLVER_ERROR | 0 |
| TOTAL | 40 |

## Per-finding rows

| finding_id | doi/pmid | verdict | gate | registry | jaccard | reason |
| --- | --- | --- | --- | --- | ---: | --- |
| P01-f01 | 10.1037/h0043158 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P02-f01 | 10.2307/1914185 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P03-f01 | 10.1093/scan/nsw154 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P04-f01 | 10.1207/S15327965PLI1104_01 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P05-f01 | 10.1002/ejsp.674 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P06-f01 | 10.1037/h0093718 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P07-f02 | 10.1037/h0023552 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P08-f03 | 10.1080/17470218.2017.1322622 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P09-f02 | 10.1023/A:1022193728205 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P11-f01 | 10.1037/0022-3514.59.6.1216 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P12-f01 | 10.1177/1745691620959833 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P13-f01 | 10.1016/j.dr.2015.07.004 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P14-f01 | 10.1017/S0140525X0999152X | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P15-f01 | 10.1037/a0029333 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P18-f01 | 10.1136/bmj.320.7237.768 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P19-f02 | 10.3758/bf03209465 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P21-f02 | 10.1146/annurev.psych.52.1.397 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P23-f01 | 10.1207/S15327965PLI1104_01 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P25-f01 | 10.1177/0265407512453827 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P01-f02 | 10.1017/S0140525X01003922 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P02-f02 | 10.1086/261737 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P03-f02 | 10.1080/02699939208411068 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P04-f02 | 10.1037/0003-066X.55.1.68 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P05-f02 | 10.1080/23311908.2022.2041277 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P06-f02 | 10.1371/journal.pone.0294325 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P07-f03 | 10.1037/h0076284 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P08-f04 | 10.1145/3313831.3376878 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P09-f03 | 10.1007/s10648-019-09465-5 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P11-f02 | 10.1037/0003-066X.52.5.509 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P12-f02 | 10.1080/09687599.2012.710008 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P13-f02 | 10.1111/1467-8624.00304 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P14-f03 | 10.1177/0018726702551004 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P15-f02 | 10.1037/a0029334 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P18-f03 | 10.1037/0033-295X.88.1.1 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P19-f05 | 10.1016/0304-3959(96)02994-6 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P21-f03 | 10.1108/02683940710733115 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P23-f02 | 10.1037/a0019440 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P25-f02 | 10.1037/ppm0000065 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P01-f03 | 10.1038/36846 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P02-f03 | 10.1126/science.7455683 | MATCH | PASS | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |

## Notes

