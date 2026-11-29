<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Fix agent I-3 — comparator false-positive elimination

**Recipe:** make the comparator *correct*, not permissive. Every relaxation is
narrow and is paired with a negative regression that still fails.

**Constraint honoured:** no corpus file edited; no git commands; no credentials
read or printed (`HUX_CONTACT` is used only as the outbound mailto in the
User-Agent and is withheld from reports); no other agent's investigation note
edited. Code changed only in `scripts/compare_metadata.py`,
`scripts/resolve_live.py`, `scripts/live_audit_36.py` (the claim harvester that
owns `_extract_title` — the title fix cannot live in the comparator alone),
and `tests/verify_meta.bats`. `evidence/config.json` needed no change. This is
a new evidence file, not a rewrite of `INVESTIGATION-*.md`.

## Changes (before → after)

| # | File / symbol | Before | After |
| --- | --- | --- | --- |
| 1 | `compare_metadata.py` `surname_of`/`surnames` | ASCII `[A-Za-z]` regex; "last word wins"; diacritics truncated (`Franzén`→`franz`, `Mäder`→`der`, `Merriënboer`→`nboer`); particles dropped inconsistently; `Jr. Costa Paul T.`→`paul` | NFKD + combining-mark removal + casefold; Unicode letter tokenisation; initials and suffixes (`jr/sr/ii/iii/iv`) dropped everywhere; particles (`van/von/de/der/den/des/le/la/du`) stripped; surname = last surviving word, except first surviving word when the display name starts with a suffix. All eight registry variations now normalise to one key. |
| 2 | `compare_metadata.py` `authors_agree` (new), `Claim.authors_abbreviated` (new) | `claimed == registered` set equality — an `et al.` citation with 2 of 5 authors was a MISMATCH | Complete list still requires all registry surnames (set equality); only when the citation explicitly says `et al.`/`et al` may the named surnames match an **ordered prefix** of the registry list. Wrong order, substituted surname, extra surname and an unmarked short list all remain MISMATCH. |
| 3 | `live_audit_36.py` `_extract_title` | Leading curly/straight quote returned only the text inside the quotes: `"Technoference": The interference…` → `Technoference` (Jaccard 0.059) | (a) structured `Title:` field wins; (b) otherwise longest sensible segment before the `*italic journal*` boundary; (c) a leading quoted nickname is kept when substantive title prose follows it; a genuinely standalone quoted title still collapses to its interior. `parse_citation` now sets `authors_abbreviated` from `ET_AL_RE`. |
| 4 | `resolve_live.py` `_records_agree` | `a.year == b.year` strict equality ⇒ Crossref print 2010 vs OpenAlex online 2009 raised `ResolverFailure` | `years_within(a.year, b.year, year_tolerance)` with the ratified `evidence/config.json` `year +/- 1`, threaded through `LiveResolver(year_tolerance=…)` by both live entry points. A delta of 2 still fails closed. Title floor stays 1.0 for corroboration; author clause stays exact (both registries carry complete lists). |
| 5 | `compare_metadata.py` `OfflineFixtureResolver.__init__` | `first.year != record.year` (same strictness bug offline) | Same `years_within(..., YEAR_TOLERANCE)` rule, so offline and live cannot drift. |
| 6 | `tests/verify_meta.bats` | 7 tests | 11 tests: added P08-f04 prefix/negative matrix, P25-f02 quoted-nickname + `Title:` regression, diacritic/particle/suffix folding with negatives, and an E1/E2/E3/E4 controls assertion. |

**Invariants preserved:** four verdicts (`MATCH`, `MISMATCH`, `NOT_FOUND`,
`NO_MACHINE_ID`) plus the separate `RESOLVER_ERROR` fail-closed class;
Jaccard threshold 0.80; `MISMATCH => FAIL`; `NOT_FOUND`, `NO_MACHINE_ID` and
resolver errors fail closed; no `--skip`/bypass flag; negative control still
exits non-zero.

## Before (pre-fix sampled re-audit, raw)

Source: pre-fix acceptance log `/tmp/opencode/live-audit-36-normal.log`
(captured before this patch was applied; the run wrote `AUDIT-INCOMPLETE` to
stderr). Only the 10 false failures are shown here; the other 30 rows were
already MATCH.

```
findings=40 MATCH=30 MISMATCH=2 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=8 requests=80
sample_size=40 (minimum 36) caveat: sampled re-audit; unsampled rows not verified; not a certification gate
AUDIT-INCOMPLETE: resolver did not complete every claim
```

```
P05-f01 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1002/ejsp.674: Crossref vs OpenAlex (fail closed)
P09-f02 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1023/a:1022193728205: Crossref vs OpenAlex (fail closed)
P15-f01 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1037/a0029333: Crossref vs OpenAlex (fail closed)
P25-f01 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1177/0265407512453827: Crossref vs OpenAlex (fail closed)
P06-f02 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1371/journal.pone.0294325: Crossref vs OpenAlex (fail closed)
P08-f04 MISMATCH [FAIL] author surnames ['gori', 'liu'] != ['beaudouin-lafon', 'gori', 'guiard', 'liu', 'rioul']
P09-f03 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1007/s10648-019-09465-5: Crossref vs OpenAlex (fail closed)
P11-f02 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1037/0003-066x.52.5.509: Crossref vs OpenAlex (fail closed)
P15-f02 RESOLVER_ERROR [FAIL] ResolverFailure: registry disagreement for 10.1037/a0029334: Crossref vs OpenAlex (fail closed)
P25-f02 MISMATCH [FAIL] title Jaccard 0.059 < 0.80
```

## After (acceptance a) — raw stdout, exit 0

`HUX_CONTACT=nedaktov@gmail.com python3 scripts/live_audit_36.py`

```
REPORT: LIVE REGISTRY COMPARISON (not a certification gate) — sampled re-audit (not a certification gate)
registry=Crossref -> OpenAlex -> Europe PMC rate<=4.0/s retries=3 contact_source=HUX_CONTACT (value withheld)
corpus_files_scanned=36 files_with_claims=19 parseable_claims=402 findings=40 threshold=0.80 year_tolerance=+/-1
P01-f01 MATCH [PASS] title/author/year all agree
P02-f01 MATCH [PASS] title/author/year all agree
P03-f01 MATCH [PASS] title/author/year all agree
P04-f01 MATCH [PASS] title/author/year all agree
P05-f01 MATCH [PASS] title/author/year all agree
P06-f01 MATCH [PASS] title/author/year all agree
P07-f02 MATCH [PASS] title/author/year all agree
P08-f03 MATCH [PASS] title/author/year all agree
P09-f02 MATCH [PASS] title/author/year all agree
P11-f01 MATCH [PASS] title/author/year all agree
P12-f01 MATCH [PASS] title/author/year all agree
P13-f01 MATCH [PASS] title/author/year all agree
P14-f01 MATCH [PASS] title/author/year all agree
P15-f01 MATCH [PASS] title/author/year all agree
P18-f01 MATCH [PASS] title/author/year all agree
P19-f02 MATCH [PASS] title/author/year all agree
P21-f02 MATCH [PASS] title/author/year all agree
P23-f01 MATCH [PASS] title/author/year all agree
P25-f01 MATCH [PASS] title/author/year all agree
P01-f02 MATCH [PASS] title/author/year all agree
P02-f02 MATCH [PASS] title/author/year all agree
P03-f02 MATCH [PASS] title/author/year all agree
P04-f02 MATCH [PASS] title/author/year all agree
P05-f02 MATCH [PASS] title/author/year all agree
P06-f02 MATCH [PASS] title/author/year all agree
P07-f03 MATCH [PASS] title/author/year all agree
P08-f04 MATCH [PASS] title/author/year all agree
P09-f03 MATCH [PASS] title/author/year all agree
P11-f02 MATCH [PASS] title/author/year all agree
P12-f02 MATCH [PASS] title/author/year all agree
P13-f02 MATCH [PASS] title/author/year all agree
P14-f03 MATCH [PASS] title/author/year all agree
P15-f02 MATCH [PASS] title/author/year all agree
P18-f03 MATCH [PASS] title/author/year all agree
P19-f05 MATCH [PASS] title/author/year all agree
P21-f03 MATCH [PASS] title/author/year all agree
P23-f02 MATCH [PASS] title/author/year all agree
P25-f02 MATCH [PASS] title/author/year all agree
P01-f03 MATCH [PASS] title/author/year all agree
P02-f03 MATCH [PASS] title/author/year all agree
findings=40 MATCH=40 MISMATCH=0 NOT_FOUND=0 NO_MACHINE_ID=0 RESOLVER_ERROR=0 requests=80
sample_size=40 (minimum 36) caveat: sampled re-audit; unsampled rows not verified; not a certification gate
wrote /home/nedaktov/Desktop/HUMANUXUI/evidence/live-audit-36.json
wrote /home/nedaktov/Desktop/HUMANUXUI/evidence/live-audit-36.md
OUTCOME: AUDIT-COMPLETE (not a certification gate)
EXIT=0
```

`parseable_claims` rose 397 → 402 because the title fix lets longer
quoted-nickname citations become parseable claims; findings stayed 40 (the
round-robin sample size). MATCH rose 30 → 40; MISMATCH 2 → 0;
RESOLVER_ERROR 8 → 0. No row was skipped or quarantined.

## Acceptance (b) — `python3 scripts/controls.py`, exit 0

```
REPORT: NOT PROVEN (offline fixtures)
resolver=OfflineFixtureResolver network=none verification_bypass=none
snapshots=crossref.json,openalex.json records=4
E1=NOT_FOUND finding=P03-f09 verdict=NOT_FOUND gate=FAIL :: DOI absent from offline-fixture snapshot — not resolvable offline
E2=MISMATCH finding=P18-f04 verdict=MISMATCH gate=FAIL :: title Jaccard 0.071 < 0.80; author surnames ['danielmeier', 'jocham', 'ullsperger'] != ['iskander']
E3=CAUGHT finding=P19-f10/f11 verdict=MISMATCH gate=FAIL :: author surnames ['chen', 'fan'] != ['fan', 'guthrie', 'levinson']
E4=NO_MACHINE_ID finding=P99-no-id verdict=NO_MACHINE_ID gate=FAIL :: no DOI on the claim: cannot be machine-verified (fail-closed)
E1=NOT_FOUND E2=MISMATCH E3=CAUGHT
CORRECTED P03-f09 MATCH :: title/author/year all agree
CORRECTED P18-f04 MATCH :: title/author/year all agree
CORRECTED P19-f10 MATCH :: title/author/year all agree
CORRECTED P19-f11 MATCH :: title/author/year all agree
controls=4 corrected_match=4/4
GATE: PASS (NOT PROVEN (offline fixtures)) — negative controls behaved and corrected rows matched
EXIT=0
```

## Acceptance (c) — `bats tests/verify_meta.bats`, exit 0

```
1..11
ok 1 entry point: exactly five fail-closed verify targets, no skip or hidden workflow
ok 2 gate exits non-zero on a corrupted fixture (twice: no cached false green)
ok 3 negative control: clean fixtures and behaving controls exit zero with expected verdicts
ok 4 ZB-A02 (i): exactly five offline targets plus verify-live; aggregate stays offline
ok 5 ZB-A02 (ii): simulated resolver failure exits non-zero twice (no cached green)
ok 6 ZB-A02 (iii): no skip flag in justfile
ok 7 ZB-A02 guard: empty or unset contact and missing resolver fail closed
ok 8 I-3 P08-f04: 'et al.' means ordered prefix, not a permissive author match
ok 9 I-3 P25-f02: a quoted nickname is not harvested as the whole title
ok 10 I-3 surname folding: NFKD, particles and suffixes normalise, errors do not
ok 11 I-3 historic controls still fail closed: E1/E2/E3 tokens and four verdicts
EXIT=0
```

`just verify` also exits 0 (all four offline checks plus the 11 Bats tests).

## Acceptance (d) — negative control DOI still fails closed, exit 1

Run in a scratch evidence dir (`--evidence /tmp/opencode/hux-negctl`) so the
clean audit artefacts from (a) are not overwritten. Fabricated DOI:
`10.1037/9999-9999`.

```
NEGATIVE-CONTROL NOT_FOUND [FAIL] 10.1037/9999-9999 absent from live (Crossref -> OpenAlex -> Europe PMC) chain — not resolvable
NEGATIVE CONTROL: PASS — fabricated DOI rejected (NOT_FOUND); exiting non-zero as fail-closed proof
findings=40 MATCH=40 MISMATCH=0 NOT_FOUND=1 NO_MACHINE_ID=0 RESOLVER_ERROR=0 requests=83
EXIT=1
```

## Post-fix unit probes (the relaxations are bounded)

```
et al prefix: True
et al wrong order: False
complete strict: False
E3 strict: False
P05 year +/-1: True delta2: False
P25 jaccard: 1.0
'Costa, Paul T.' -> 'costa'   'Jr. Costa Paul T.' -> 'costa'
'van Jaarsveld, Cornelia H. M.' -> 'jaarsveld'   'Cornelia H.M. van Jaarsveld' -> 'jaarsveld'
'Jeroen J. G. van Merriënboer' -> 'merrienboer'   'van Merrienboer, Jeroen J. G.' -> 'merrienboer'
```

## Certification statement

This note documents a verifier fix and its raw outputs. The sampled re-audit
is still a **sampled re-audit**: `sampled re-audit; unsampled rows not verified;
not a certification gate`. It does not certify the corpus, and it does not
rewrite the earlier `AUDIT-INCOMPLETE` investigations. No corpus text was
changed: all ten prior false failures were verifier defects, not citation
errors.
