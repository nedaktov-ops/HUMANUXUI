<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# U-04 handoff — CLI research queries

> **Agent ID:** U-04 (*CLI research queries*). **Packet:** `ENHANCEMENT-PLAN.md` step 4.
> **Date:** 2026-11-29. **Recorder:** FIX AGENT F1-X (surgical closer; read-only re-run, no gate, no git).
> **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate. **Gates unchanged: GATE-1 NOT GREEN / GATE-2 blocked (0/6).**
> No corpus/canon edit, no credential, no dependency, no measurement and no "wow"/validated/certified/accessible claim.

---

## 1. Deliverables (named files only)

- `engine/python/hux_engine/cli.py` — five read-only query subcommands (`findings`, `repos`, `find`,
  `stats`, `path`); every output now carries the exact `LABEL` stamp; `audit` path and 0/1/2 codes untouched.
- `scripts/hux_engine.py` — thin offline wrapper; guard docstring now accurate.
- `engine/python/README.md` — documented offline query usage.
- `engine/tests/python/test_cli_queries.py` — ten new unittest tests (stats counts, find results,
  filters, exit 2 bad input, exit 3 no matches, stamp on every output, audit exit-code guard).

No corpus/canon file, no gate recipe, no git state and no credential was touched.

## 2. Acceptance commands and raw output (read-only re-run by this recorder, 2026-11-29)

All output below was obtained by this recorder re-running the commands; nothing is copied from an
author self-report. Piped `head -N` is shown verbatim where used.

```
$ python3 scripts/hux_engine.py stats
{
  "audit_verdict": {
    "CONFIRMED": 119,
    "DOWNGRADED": 4,
    "PARTIAL": 504
  },
  "canon_version": "1.0.0",
  "confidence": {
    "HIGH": 323,
    "LOW": 20,
    "MEDIUM": 284
  },
  "findings": 627,
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "replication_status": {
    "CONTESTED": 55,
    "ESTABLISHED_MYTH_CORRECTION": 6,
    "FAILED_REPLICATION": 9,
    "META_ANALYSIS": 51,
    "REPLICATED": 71,
    "SINGLE_STUDY": 435
  },
  "repo_audit_verdict": {
    "WEAK": 1566
  },
  "repo_link_status": {
    "UNVERIFIED": 1566
  },
  "repos": 1566,
  "verbs": {
    "act": 101,
    "behave": 99,
    "feel": 139,
    "interact": 81,
    "react": 69,
    "think": 437
  }
}
STATS_EXIT=0
```

```
$ python3 scripts/hux_engine.py findings --verb act --confidence HIGH --limit 2 | head -20
{
  "command": "findings",
  "count": 2,
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "rows": [
    {
      "audit_verdict": "PARTIAL",
      "canon_version": "1.0.0",
      "canonical_owner": true,
      "claim": "Reviewing 17 independent estimates, all but one fell between 3 and 5 chunks and most between 3 and 4. Miller's seven was \"meant more as a rough estimate and a rhetorical device than as a real capacity limit\". The limit applies to the focus of attention under conditions that block rehearsal and recoding.",
      "confidence": "HIGH",
      "confidence_note": "Source caveat: peer-reviewed target article with wide citation. Limit: only observable under specific blocking conditions; real users chunk freely, so real-world spans are larger and highly strategy-dependent.",
      "content_hash": "sha256:a8697cb31bd92f750095d8e8ebab5b65ba78fd261e94b17ed6c6748d55a03cc4",
      "design_implication": "Cap any one decision surface at roughly four novel items; put the rest behind progressive disclosure, search or saved state.",
      "domain": "P01-cognitive-architecture",
      "duplicate_of": null,
      "evidence": [
        {
          "kind": "DOI",
          "locator": "10.1017/S0140525X01003922",
FINDINGS_EXIT=0
```

```
$ python3 scripts/hux_engine.py repos --practice 19.2 --limit 2 | head -20
{
  "command": "repos",
  "count": 2,
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "rows": [
    {
      "archived": false,
      "audit_verdict": "WEAK",
      "canon_version": "1.0.0",
      "canonical_url": "https://github.com/knadh/listmonk",
      "content_hash": "sha256:4cfb03874abb25d399b1697784692c1d5a957dc00d6823f3e2bfd4a433b2e002",
      "duplicate_of": null,
      "enabler_only": true,
      "evidence_key": "97898b99-6a5a-57c8-80c5-e9d39f0c2ca2",
      "id": "REPO-R19-19.02-0001",
      "licence": null,
      "link_status": "UNVERIFIED",
      "mechanism": null,
      "path": "19",
      "practice": "19.2",
REPOS_EXIT=0
```

WEAK / UNVERIFIED / SINGLE_STUDY labels are copied verbatim; no WEAK→PASS upgrade.

```
$ python3 scripts/hux_engine.py find 'dark pattern' > /tmp/f1x-find.txt
FIND_EXIT=0
$ head -4 /tmp/f1x-find.txt
NOT PROVEN — advisory evidence, not a gate
P02-F26	title: Dark patterns at scale (audited in the wild)
P06-F12	title: Dark patterns — manufactured social proof
P07-F20	title: Dark patterns at scale (Mathur et al.)
```

```
$ python3 scripts/hux_engine.py path 19
NOT PROVEN — advisory evidence, not a gate
### PATH 19 — Dark-Pattern Avoidance / Ethical Persuasion
1. Ban forced continuity, confirmshaming and hidden costs.
2. Give cancel/unsubscribe parity with signup/subscribe.
3. Audit interfaces specifically for manipulation.
PATH_EXIT=0
```

Stamp on every query output (exact string grep):

```
$ for c in stats "findings --limit 1" "repos --limit 1" "find calm" "path 19"; do \
    python3 scripts/hux_engine.py $c 2>/dev/null | grep -F 'NOT PROVEN — advisory evidence, not a gate' | head -1; done
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "label": "NOT PROVEN — advisory evidence, not a gate",
NOT PROVEN — advisory evidence, not a gate
NOT PROVEN — advisory evidence, not a gate
```

Exit-code contract (0/2/3 for queries, 0/1/2 for audit):

```
$ python3 scripts/hux_engine.py audit tools/fixtures/dark_pattern_seeded/negative --format json >/dev/null 2>&1
audit negative EXIT=0
$ python3 scripts/hux_engine.py audit tools/fixtures/dark_pattern_seeded/positive --format json >/dev/null 2>&1
audit positive EXIT=1
$ python3 scripts/hux_engine.py audit /nonexistent/path >/dev/null 2>&1
audit missing EXIT=2

$ python3 scripts/hux_engine.py findings --verb notaverb
ERROR: unratified verb tag(s): notaverb
NOT PROVEN — advisory evidence, not a gate
EXIT=2
$ python3 scripts/hux_engine.py path 999
ERROR: invalid path id: '999'
NOT PROVEN — advisory evidence, not a gate
EXIT=2
$ python3 scripts/hux_engine.py find 'zzzzNONEXISTENTneedle12345'
NOT PROVEN — advisory evidence, not a gate
no matches
EXIT=3
$ python3 scripts/hux_engine.py repos --practice 99.99
NOT PROVEN — advisory evidence, not a gate
no matches
EXIT=3
```

New regression suite (G2 gap closed by this recorder):

```
$ python3 -m unittest discover -s engine/tests/python
.......................
----------------------------------------------------------------------
Ran 23 tests in 5.924s

OK
UNITTEST_EXIT=0
```

Thirteen pre-existing tests plus ten new query tests; zero failures.

## 3. Verdicts — file-backed, dated 2026-11-29 (transcribed from the 40-OPERATIONS reports)

- **Supervisor (product value), `SUPERVISOR-FLEET1.md` §2 U-4: PASS (code) — with gaps G1/G2.**
  "All five subcommands run offline from a terminal, return verbatim canon rows with WEAK/UNVERIFIED/
  SINGLE_STUDY labels intact, exit 0/2/3, and leave `audit` at 0/1/2."
- **Reviewer (correctness), `REVIEWER-FLEET1.md` §4–§5: PASS.** Stats 627/1566, all query exit-code
  probes as documented; query commands read-only, no socket, no writes.
- **G1/G2 now closed by this fix agent:** exact stamp emitted on all five outputs (success, no-match
  and input-error); ten new Python tests added. No gate recipe added; gates remain as stated above.

## 4. Honest limits / hand-on

- All results are offline canon reads; no human outcome, real page or measurement is implied.
- Human sign-off and any gate decision stay with `nedaktov-ops`. **GATE-1 NOT GREEN / GATE-2 blocked;
  NOT A VALIDITY CLAIM.**

*End of U-04-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
