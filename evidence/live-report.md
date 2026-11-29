<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Live registry comparison report

- **checked_at:** 2026-11-29T02:36:53Z
- **label:** LIVE REGISTRY COMPARISON (not a certification gate)
- **registry chain:** Crossref -> OpenAlex -> Europe PMC
- **resolver:** live (Crossref -> OpenAlex -> Europe PMC)
- **threshold:** Jaccard 0.80; year +/-1
- **requests:** 8 (<= 4/s, 3 retries max)
- **proven:** True
- **gate:** PASS

HTTP 200 is not truth: a resolved record is still compared token-by-token against the in-file claim. 429/5xx are never cached as success. This is a registry comparison, not a certification or a bypass of human ratification.

## Summary

| Metric | Value |
| --- | ---: |
| claims | 4 |
| MATCH | 4 |
| MISMATCH | 0 |
| NOT_FOUND | 0 |
| NO_MACHINE_ID | 0 |
| RESOLVER_ERROR | 0 |
| gate | PASS |

## Per-claim verdicts

| finding_id | verdict | registry | jaccard | reason |
| --- | --- | --- | ---: | --- |
| P03-f09 | MATCH | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P18-f04 | MATCH | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P19-f10 | MATCH | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |
| P19-f11 | MATCH | Crossref+OpenAlex (corroborated) | 1.0 | title/author/year all agree |

## Notes

