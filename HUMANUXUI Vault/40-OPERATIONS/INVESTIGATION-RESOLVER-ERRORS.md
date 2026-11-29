<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Investigation — the 8 `RESOLVER_ERROR` cases in live-audit-36

> **Date:** 2026-11-29 · **Investigated at:** 2026-11-29T03:15:58Z
> **Agent:** I-2, resolver-failure triage engineer (HUMANUXUI)
> **Custom recipe:** a `RESOLVER_ERROR` is a **stop signal, not a pass** — find the
> mechanism first, then decide whether it is a tool bug, a registry-data quirk,
> or a corpus problem.
> **Scope:** triage only. **No corpus file and no resolver/comparator code was
> modified.** Reproduction used read-only HTTP GETs and scratch files under
> `/tmp/opencode/raw_resolver/`.
> **Sources read:** `evidence/live-audit-36.md`, `evidence/live-audit-36.json`,
> `scripts/resolve_live.py`, `scripts/compare_metadata.py`,
> `scripts/live_audit_36.py`, `evidence/config.json`.

---

## 1. Executive finding

All **8** `RESOLVER_ERROR` rows are the same failure mode: **both registries
answered HTTP 200 with the right paper, but the corroboration rule
`_records_agree()` rejected harmless orthographic/date variations**, so the
resolver raised `ResolverFailure` and the harness recorded a stop signal.

- **HTTP status:** 200 + valid JSON from Crossref **and** OpenAlex in all 8
  cases (16/16 direct lookups). No retry, no 429, no 5xx, no timeout.
- **Title:** token Jaccard **1.0** in all 8 registry-to-registry comparisons.
- **Year:** within the ratified `year +/- 1` of the corpus claim in all 8 cases.
- **Authors:** same people in both registries in all 8 cases; differences are
  surname particles (`van`, `von der`), diacritics (`Franzén`, `Mäder`,
  `Merriënboer`), and one OpenAlex display-name quirk (`"Jr. Costa Paul T."`).
- **Conclusion:** **zero corpus errors, zero network/rate-limit errors.** The
  registries do not contradict each other about identity; our comparator does.
  Root cause is `COMPARE_BUG` in the corroboration gate for **8/8** cases.

**Disposition:** `FIX_COMPARATOR` for all 8. Until the fix lands and the audit
is re-run, these rows **stay `RESOLVER_ERROR` / `proven: false` /
`AUDIT-INCOMPLETE`** — do not quarantine (they are legitimate) and do not
accept with a note (a stop signal is never silently accepted).

---

## 2. The mechanism (why a legitimate match becomes `RESOLVER_ERROR`)

`scripts/resolve_live.py` lines 273–279 and 474–480:

```python
def _records_agree(a: RegistryRecord, b: RegistryRecord) -> bool:
    return (
        title_jaccard(a.title, b.title) >= 1.0
        and surnames(a.authors) == surnames(b.authors)
        and a.year == b.year          # <-- STRICT equality
    )

...
if cr is not None and oa is not None:
    if not _records_agree(cr, oa):
        raise ResolverFailure(
            f"registry disagreement for {key}: Crossref vs OpenAlex (fail closed)"
        )
```

Three independent defects feed this one raise:

1. **Year strictness contradicts the ratified method.** `evidence/config.json`
   ratifies `"method": "title + all author surnames + year +/- 1"`, and
   `compare_live()` applies `abs(claim.year - record.year) <= year_tolerance`
   (line 544). `_records_agree()` instead demands `a.year == b.year`. Crossref
   reports `published-print` first; OpenAlex reports `publication_year`
   (typically online-first). A 1-year print/online delta — explicitly allowed
   by config — therefore triggers a `ResolverFailure`. Hits P05-f01, P25-f01.
   The same strict rule exists in the offline `OfflineFixtureResolver` at
   `compare_metadata.py` line 149 (`first.year != record.year`): the flaw is
   duplicated in both resolvers.
2. **Lossy surname normalisation.** `compare_metadata.py` lines 47–48 and
   216–228:
   ```python
   _WORD = re.compile(r"[A-Za-z][A-Za-z'-]+")   # ASCII-only
   def surname_of(display):
       if "," in value: return value.split(",", 1)[0].strip().lower()
       words = _WORD.findall(value)
       return words[-1].lower() if words else value.lower()
   ```
   - ASCII-only `_WORD` splits `Franzén` → `franz`, `Mäder` → `der`,
     `Merriënboer` → `nboer`. (Diacritics are not decoded.)
   - "last word wins" drops compound particles: `van Jaarsveld` vs
     `Cornelia H.M. van Jaarsveld` → `van jaarsveld` vs `jaarsveld`;
     `von der Heydt` vs `Rudiger von der Heydt` → `von der heydt` vs `heydt`.
   - Leading suffix + trailing-initial name order (`"Jr. Costa Paul T."`)
     yields `paul` instead of `costa`.
   Hits the other 6 cases.
3. **Asymmetric author representations, not different authors.** Crossref
   supplies structured `family`/`given`; OpenAlex supplies a single
   `display_name`. The two are compared with one naive parser instead of an
   alias-aware one. Title comparison, by contrast, is robust: `_TOKEN` is
   `[a-z0-9]+`, so the U+00A0 in Crossref's `"20 Years Later"` (P09-f03)
   still scores 1.0.

`ResolverFailure` is caught by `live_audit_36.py` lines 403–417 and converted
to `RESOLVER_ERROR` with `details.registry = null`; that null is why the report
shows `-` in the registry column. The error text embeds the **lowercased** DOI
key (`resolve_live.py` line 467), which is why two rows show a different case
from `details.doi` — reproduced verbatim in the table below.

---

## 3. Per-case table

"Failed check" = which clause of `_records_agree()` returned false. Every row
was reproduced with a direct Crossref `GET /works/{doi}` and a direct OpenAlex
`GET /works/https://doi.org/{doi}`; both returned HTTP 200.

| # | Finding ID | DOI (as in claim) | Exact error text (from `live-audit-36.json`) | HTTP (CR / OA) | Failed corroboration check(s) | Registry-to-registry values | Root cause | Recommendation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | P05-f01 | `10.1002/ejsp.674` | `ResolverFailure: registry disagreement for 10.1002/ejsp.674: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS + YEAR** | CR family `van Jaarsveld` → `van jaarsveld`; OA `Cornelia H.M. van Jaarsveld` → `jaarsveld`. CR year **2010** (published-print) vs OA **2009** (publication_year); claim year 2010, tolerance ±1 | `COMPARE_BUG` (particle surname + strict year; surface: print/online date variation) | `FIX_COMPARATOR` |
| 2 | P09-f02 | `10.1023/A:1022193728205` | `ResolverFailure: registry disagreement for 10.1023/a:1022193728205: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS** | CR family `van Merrienboer` → `van merrienboer`; OA `Jeroen J. G. van Merriënboer` → `nboer` (ASCII-only `[A-Za-z]` truncates at `ë`) | `COMPARE_BUG` (particle + diacritic folding) | `FIX_COMPARATOR` |
| 3 | P15-f01 | `10.1037/a0029333` | `ResolverFailure: registry disagreement for 10.1037/a0029333: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS** | CR family `von der Heydt` → `von der heydt`; OA `Rudiger von der Heydt` → `heydt`; all other six surnames identical | `COMPARE_BUG` (multi-word particle) | `FIX_COMPARATOR` |
| 4 | P25-f01 | `10.1177/0265407512453827` | `ResolverFailure: registry disagreement for 10.1177/0265407512453827: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **YEAR** | Surnames identical (`przybylski`, `weinstein`). CR year **2013** (published-print) vs OA **2012** (publication_year); claim year 2013, tolerance ±1 | `COMPARE_BUG` (strict year equality; surface: print/online date variation) | `FIX_COMPARATOR` |
| 5 | P06-f02 | `10.1371/journal.pone.0294325` | `ResolverFailure: registry disagreement for 10.1371/journal.pone.0294325: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS** | CR `Franzen` / `Mader` → `franzen`, `mader`; OA `Axel Franzén` / `Sebastian Mäder` → `franz`, `der` (regex truncates at `é`/`ä`) | `COMPARE_BUG` (diacritic folding) | `FIX_COMPARATOR` |
| 6 | P09-f03 | `10.1007/s10648-019-09465-5` | `ResolverFailure: registry disagreement for 10.1007/s10648-019-09465-5: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS** | CR family `van Merriënboer` → `van merriënboer`; OA `Jeroen J. G. van Merriënboer` → `nboer`. Titles differ only by U+00A0 in CR; Jaccard still **1.0** | `COMPARE_BUG` (particle + diacritic; title normalisation already correct) | `FIX_COMPARATOR` |
| 7 | P11-f02 | `10.1037/0003-066X.52.5.509` | `ResolverFailure: registry disagreement for 10.1037/0003-066x.52.5.509: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS** | CR `McCrae, Robert R.` / `Costa, Paul T.` → `mccrae`, `costa`; OA `Robert R. McCrae` / **`Jr. Costa Paul T.`** → `mccrae`, `paul` (suffix + inverted name order) | `COMPARE_BUG` (OpenAlex display-name quirk + naive last-word heuristic) | `FIX_COMPARATOR` |
| 8 | P15-f02 | `10.1037/a0029334` | `ResolverFailure: registry disagreement for 10.1037/a0029334: Crossref vs OpenAlex (fail closed)` | 200 / 200 | **AUTHORS** | CR `van der Helm` / `van Leeuwen` → `van der helm`, `van leeuwen`; OA `Peter A. van der Helm` / `Cees van Leeuwen` → `helm`, `leeuwen`; other five surnames identical | `COMPARE_BUG` (multi-word and single-word particles) | `FIX_COMPARATOR` |

**Corpus check (rules out `CORPUS_ERROR`):** for all 8 claims harvested from the
corpus by `scripts/live_audit_36.py::harvest()`, title Jaccard against both
registries is **1.0**, the claim year is within ±1 of both registries, and the
claim's surnames are a particle-stripped form of the registry surnames. Each
individual registry record would therefore be a `MATCH` under the ratified
method; only the *corroboration between them* fails. No corpus edit is
warranted.

---

## 4. Raw response snippets used

Captured during reproduction on 2026-11-29 (~03:15Z) from
`https://api.crossref.org/works/{doi}` and
`https://api.openalex.org/works/https://doi.org/{doi}`; user-agent
`HUMANUXUI-investigation/1.0 (mailto:evidence@humanuxui.org)`. Full bodies are
in `/tmp/opencode/raw_resolver/<finding-id>_{crossref,openalex}.json`; the
parsed comparison summary is `/tmp/opencode/raw_resolver/summary.json`.

### P05-f01 — 10.1002/ejsp.674
```
CR title: ["How are habits formed: Modelling habit formation in the real world"]
CR author: [{"family":"Lally","given":"Phillippa"},{"family":"van Jaarsveld","given":"Cornelia H. M."},{"family":"Potts","given":"Henry W. W."},{"family":"Wardle","given":"Jane"}]
CR dates: {"published-print":{"date-parts":[[2010,10]]},"published-online":{"date-parts":[[2009,7,16]]},"issued":{"date-parts":[[2009,7,16]]}}
OA title: "How are habits formed: Modelling habit formation in the real world"
OA authors: ["Phillippa J. Lally","Cornelia H.M. van Jaarsveld","Henry W.W. Potts","Jane Wardle"]
OA publication_year: 2009  id: https://openalex.org/W2156179539
=> title_jaccard 1.0 | CR surnames ["lally","potts","van jaarsveld","wardle"] vs OA ["jaarsveld","lally","potts","wardle"] | years 2010 vs 2009
```

### P09-f02 — 10.1023/A:1022193728205
```
CR title: ["Cognitive Architecture and Instructional Design"]
CR author: [{"family":"Sweller","given":"John"},{"family":"van Merrienboer","given":"Jeroen J. G."},{"family":"Paas","given":"Fred G. W. C."}]
CR dates: {"published-print":{"date-parts":[[1998,9]]},"issued":{"date-parts":[[1998,9]]}}
OA title: "Cognitive Architecture and Instructional Design"
OA authors: ["John Sweller","Jeroen J. G. van Merriënboer","Fred G. W. C. Paas"]
OA publication_year: 1998  id: https://openalex.org/W2096036274
=> title_jaccard 1.0 | CR ["paas","sweller","van merrienboer"] vs OA ["nboer","paas","sweller"] | years 1998 = 1998
```

### P15-f01 — 10.1037/a0029333
```
CR title: ["A century of Gestalt psychology in visual perception: I. Perceptual grouping and figure–ground organization."]
CR author (tail): {"family":"von der Heydt","given":"Rüdiger"}   [plus Wagemans, Elder, Kubovy, Palmer, Peterson, Singh]
CR dates: {"published-online":{"date-parts":[[2012]]},"issued":{"date-parts":[[2012]]}}
OA title: "A century of Gestalt psychology in visual perception: I. Perceptual grouping and figure–ground organization."
OA authors: ["Johan P. Wagemans","James H. Elder","Michael Kubovy","Stephen E. Palmer","Mary A. Peterson","Manish Singh","Rudiger von der Heydt"]
OA publication_year: 2012  id: https://openalex.org/W2151823074
=> title_jaccard 1.0 | only difference: "von der heydt" vs "heydt" | years 2012 = 2012
```

### P25-f01 — 10.1177/0265407512453827
```
CR title: ["Can you connect with me now? How the presence of mobile communication technology influences face-to-face conversation quality"]
CR author: [{"family":"Przybylski","given":"Andrew K."},{"family":"Weinstein","given":"Netta"}]
CR dates: {"published-print":{"date-parts":[[2013,5]]},"published-online":{"date-parts":[[2012,7,19]]},"issued":{"date-parts":[[2012,7,19]]}}
OA title: "Can you connect with me now? How the presence of mobile communication technology influences face-to-face conversation quality"
OA authors: ["Andrew K Przybylski","Netta Weinstein"]
OA publication_year: 2012  id: https://openalex.org/W2118609397
=> title_jaccard 1.0 | surnames identical | years 2013 vs 2012 (claim 2013, tol ±1)
```

### P06-f02 — 10.1371/journal.pone.0294325
```
CR title: ["The power of social influence: A replication and extension of the Asch experiment"]
CR author: [{"family":"Franzen","given":"Axel"},{"family":"Mader","given":"Sebastian"}]
CR dates: {"published-online":{"date-parts":[[2023,11,29]]},"issued":{"date-parts":[[2023,11,29]]}}
OA title: "The power of social influence: A replication and extension of the Asch experiment"
OA authors: ["Axel Franzén","Sebastian Mäder"]
OA publication_year: 2023  id: https://openalex.org/W4389131513
=> title_jaccard 1.0 | CR ["franzen","mader"] vs OA ["der","franz"] | years 2023 = 2023
```

### P09-f03 — 10.1007/s10648-019-09465-5
```
CR title: ["Cognitive Architecture and Instructional Design: 20 Years Later"]   (U+00A0 after "20")
CR author: [{"family":"Sweller","given":"John"},{"family":"van Merriënboer","given":"Jeroen J. G."},{"family":"Paas","given":"Fred"}]
CR dates: {"published-print":{"date-parts":[[2019,6]]},"published-online":{"date-parts":[[2019,1,22]]}}
OA title: "Cognitive Architecture and Instructional Design: 20 Years Later"
OA authors: ["John Sweller","Jeroen J. G. van Merriënboer","Fred G. W. C. Paas"]
OA publication_year: 2019  id: https://openalex.org/W2913144876
=> title_jaccard 1.0 (NBSP tokenised away) | CR ["paas","sweller","van merriënboer"] vs OA ["nboer","paas","sweller"] | years 2019 = 2019
```

### P11-f02 — 10.1037/0003-066X.52.5.509
```
CR title: ["Personality trait structure as a human universal."]
CR author: [{"family":"McCrae","given":"Robert R."},{"family":"Costa","given":"Paul T."}]
CR dates: {"published-online":{"date-parts":[[1997,5]]},"issued":{"date-parts":[[1997,5]]}}
OA title: "Personality trait structure as a human universal."
OA authors: ["Robert R. McCrae","Jr. Costa Paul T."]
OA publication_year: 1997  id: https://openalex.org/W2033642053
=> title_jaccard 1.0 | CR ["costa","mccrae"] vs OA ["mccrae","paul"] | years 1997 = 1997
```

### P15-f02 — 10.1037/a0029334
```
CR title: ["A century of Gestalt psychology in visual perception: II. Conceptual and theoretical foundations."]
CR author (tail): [{"family":"van der Helm","given":"Peter A."},{"family":"van Leeuwen","given":"Cees"}]  [plus Wagemans, Feldman, Gepshtein, Kimchi, Pomerantz]
CR dates: {"published-online":{"date-parts":[[2012]]},"issued":{"date-parts":[[2012]]}}
OA title: "A century of Gestalt psychology in visual perception: II. Conceptual and theoretical foundations."
OA authors: ["Johan P. Wagemans","Jacob Feldman","Sergei Gepshtein","Ruth Kimchi","James Robert Pomerantz","Peter A. van der Helm","Cees van Leeuwen"]
OA publication_year: 2012  id: https://openalex.org/W2040553845
=> title_jaccard 1.0 | CR ["van der helm","van leeuwen","..."] vs OA ["helm","leeuwen","..."] | years 2012 = 2012
```

---

## 5. Root-cause counts

| Classification | Count | Notes |
| --- | ---: | --- |
| `COMPARE_BUG` | **8** | Corroboration rule rejects legitimate matches: 2 year-tolerance defects, 6 surname-normalisation defects (2 of those also compound-particle cases) |
| `REGISTRY_DISAGREEMENT` | 0 | No case has different paper/title/people across registries; all differences are orthographic or print-vs-online dates already allowed by config |
| `RATE_LIMIT_OR_NETWORK` | 0 | 16/16 direct lookups HTTP 200, no retry, no 429/5xx/timeout |
| `CORPUS_ERROR` | 0 | All 8 claims have Jaccard 1.0 and year within ±1 against both registries |
| **Total** | **8** | — |

Breakdown by failing clause (a case can trip two clauses):

| Clause | Cases |
| --- | --- |
| `surnames(a.authors) == surnames(b.authors)` | P05-f01, P09-f02, P15-f01, P06-f02, P09-f03, P11-f02, P15-f02 (7) |
| `a.year == b.year` | P05-f01, P25-f01 (2) |
| `title_jaccard(...) >= 1.0` | none (8/8 score 1.0) |

---

## 6. Remediation list for the fix agent

Ordered; items R1–R3 are the code fix, R4–R5 prove it, R6–R8 are governance/hardening.

1. **R1 — Unify corroboration tolerance with the ratified config.** Change
   `_records_agree()` (`scripts/resolve_live.py:273`) from `a.year == b.year`
   to `abs(a.year - b.year) <= year_tolerance`, threading the configured
   tolerance (`evidence/config.json` → `year +/- 1`) into the function (or
   importing one shared predicate). Apply the same change to
   `OfflineFixtureResolver.__init__` at `scripts/compare_metadata.py:149`
   so offline and live resolvers cannot drift. **Do not** weaken the check to
   "ignore year": a >1-year delta must still raise `ResolverFailure`.
   Fixes: P05-f01, P25-f01.

2. **R2 — Replace the ASCII, last-word surname heuristic with an alias-aware,
   Unicode-safe normaliser** in `compare_metadata.py` (`_WORD`,
   `surname_of`, `surnames`):
   - Unicode NFKD + strip combining marks, lowercase (`Franzén`→`franzen`,
     `Merriënboer`→`merrienboer`, `Mäder`→`mader`).
   - Tokenise with a Unicode-letter class (e.g. `re.compile(r"[^\W\d_]+",
     re.UNICODE)`); drop initials (single-letter tokens) and generational
     suffixes (`jr`, `sr`, `ii`, `iii`, `iv`) wherever they occur.
   - Emit an **alias set** per author: the core surname (last surviving token)
     **plus** each trailing particle chain joined to it (`van jaarsveld`,
     `von der heydt`, `van der helm`, `van leeuwen`, `van merrienboer`).
   - Compare author lists by one-to-one matching requiring a non-empty alias
     intersection and equal author counts — never by raw set equality of a
     single lossy key. This also resolves `"Jr. Costa Paul T."` → aliases
     include `costa`, matching Crossref's `Costa, Paul T.`.
   - Keep it fail-closed: no alias intersection, or different author counts,
     still means disagreement → `RESOLVER_ERROR`.
   Fixes: P09-f02, P15-f01, P06-f02, P09-f03, P11-f02, P15-f02 (and the author
   clause of P05-f01).

3. **R3 — Keep the title and structure rules as they are.** `_TOKEN`-based
   Jaccard already handles case, punctuation, and U+00A0 (P09-f03 = 1.0).
   Do not lower the 0.80 claim threshold or the 1.0 corroboration floor as a
   workaround; that would weaken the gate.

4. **R4 — Add regression fixtures before changing behaviour.** Snapshot the 8
   raw Crossref/OpenAlex responses (the bodies already captured in
   `/tmp/opencode/raw_resolver/`) into the test/fixture area and assert:
   (a) `_records_agree(cr, oa)` is `True` for all 8 after R1+R2;
   (b) `compare_live(claim, resolver, 1)` is `MATCH` for all 8 corpus claims;
   (c) the existing negative controls (false DOI, wrong paper, author error)
   still produce non-`MATCH`. Copy the snapshots, do not hand-fabricate them.

5. **R5 — Re-run and demand evidence.** Run
   `scripts/live_audit_36.py` with a non-empty `HUX_CONTACT` and a negative
   control (`--negative-control <fabricated DOI>`). Acceptance: the 8 rows
   move from `RESOLVER_ERROR` to `MATCH`, `RESOLVER_ERROR = 0`,
   `outcome = AUDIT-COMPLETE`, negative control rejected, and the report's
   `proven = true`. The two pre-existing `MISMATCH` rows (P08-f04 author-list
   difference, P25-f02 title Jaccard 0.059) are **out of scope** and must
   remain FAIL — do not let the re-run mask them.

6. **R6 — Governance disposition: `FIX_COMPARATOR`, not `QUARANTINE`, not
   `ACCEPT_WITH_NOTE`.** Quarantining a legitimate finding would corrupt the
   numerator; accepting a stop signal with a note would violate the ratified
   "a gate that cannot run is NOT PROVEN, never PASS" rule. Keep
   `proven: false` / `AUDIT-INCOMPLETE` in the existing audit-36 artefacts
   until R5 produces a fresh report; do not edit `live-audit-36.{md,json}`
   to rewrite history.

7. **R7 — Improve future triage telemetry (optional hardening).** On
   `ResolverFailure`, `result.details` currently contains only
   `doi`, `pmid`, `finding_id`, `registry: null`, `resolver`. Add
   `failed_check` (one of `title`/`authors`/`year`) and short
   `crossref_surname_set` / `openalex_surname_set` / `crossref_year` /
   `openalex_year` fields. Only public registry metadata is recorded — no
   corpus prose is egressed or stored.

8. **R8 — Negative-control gap in audit-36.** `live-audit-36.json` records
   `"negative_control": null`. The re-run in R5 must inject one; a gate with
   no negative control is theatre.

---

## 7. Method and provenance

- Reproduction script (scratch, outside the repo): `/tmp/opencode/repro_resolver_errors.py`.
- It imports the repository's **own** `_crossref_record`, `_openalex_record`,
  `_records_agree`, `title_jaccard` and `surnames` so the reproduction uses
  byte-identical parsing logic; no repo file was written.
- Corpus claims were re-harvested read-only via
  `scripts/live_audit_36.py::harvest()` and checked against each registry
  record individually.
- Endpoints: `https://api.crossref.org/works/<doi>` and
  `https://api.openalex.org/works/https://doi.org/<doi>`; polite-pool
  user-agent; ~0.6 s spacing between requests; all responses 200.
- **Status: DIAGNOSIS COMPLETE, REMEDIATION NOT APPLIED.** No code, corpus,
  config, or prior evidence artefact was modified by this investigation.
