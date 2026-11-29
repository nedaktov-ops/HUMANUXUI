# HUMANUXUI licence census — DERIVED DATA

**This is derived data. The certified corpus `canon/data/repos.jsonl` is untouched.**
Neither this summary nor `canon/data/licence-census.jsonl` is a corpus edit,
a licence decision, a ship approval or legal advice. UNKNOWN means *not verified*:
it is never filled in by inference, precedent or the corpus `licence` field.

- Started: 2026-11-29T16:30:46Z
- Finished: 2026-11-29T16:33:26Z
- Corpus (read-only): `/home/nedaktov/Desktop/HUMANUXUI/canon/data/repos.jsonl`
- Derived overlay: `/home/nedaktov/Desktop/HUMANUXUI/canon/data/licence-census.jsonl`
- Method: `gh api repos/<owner>/<repo>/license --jq '.license.spdx_id'`
- Concurrency: 4 workers; max 3 attempts per URL; /tmp cache `/tmp/opencode/humanuxui-licence-census-cache`
- Batch cap (--max-requests): none (all unique URLs)

## Counts

- Rows processed: **1566**
- Unique canonical GitHub URLs: **953**
- Live API queries this run: **946**
- Cache hits (previous runs): **7**
- Resolved SPDX identifiers (rows): **1250**
- UNKNOWN (rows): **316**

## Top licences (resolved rows)

| SPDX identifier | Rows |
| --- | ---: |
| MIT | 765 |
| Apache-2.0 | 235 |
| AGPL-3.0 | 87 |
| GPL-3.0 | 35 |
| MPL-2.0 | 30 |
| BSD-3-Clause | 26 |
| ISC | 17 |
| OFL-1.1 | 11 |
| LGPL-2.1 | 10 |
| CC-BY-4.0 | 8 |
| LGPL-3.0 | 7 |
| BSD-2-Clause | 6 |
| GPL-2.0 | 4 |
| CC0-1.0 | 4 |
| ODbL-1.0 | 2 |

## UNKNOWN reasons (rows)

| Reason | Rows |
| --- | ---: |
| no_licence_or_noassertion | 238 |
| http_404 | 78 |

## Corpus integrity proof

- SHA-256 before: `dc714466362b63e1acc5f4cce553fd285be17bef4f41f2b71db952f022b27131`
- SHA-256 after:  `dc714466362b63e1acc5f4cce553fd285be17bef4f41f2b71db952f022b27131`
- Unchanged: **YES**

Every 404/403/NOASSERTION/no-licence result is recorded as UNKNOWN, not guessed.
Per-row reason codes live in the /tmp cache; the overlay schema is fixed to
`evidence_key, repo, url, spdx_id, status, checked_at, source_api`.
