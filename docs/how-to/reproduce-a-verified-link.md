<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-I7-VERIFIED-LINK-20261129 -->

# Reproduce a verified link (DOI check, negative controls, sampled caveat)

> **NOT PROVEN — reproduction recipe, not a gate claim.** These commands replay
> checks that already exist in this tree. They do not certify a citation, advance a
> gate, sign anything or edit the corpus. Only public identifiers (DOIs) may leave
> the machine in step 5; no credential and no git operation is used.

## What "verified link" means here

A citation is *machine-comparable* when it carries a public DOI/PMID and its
title, author surnames and year agree with a registry record under the ratified
rule in `evidence/config.json`: **title Jaccard floor 0.80, year ±1, HTTP 200 is
not truth, 429 is never cached as success, no skip flag**. Four fail-closed verdicts
exist: `MATCH`, `MISMATCH`, `NOT_FOUND`, `NO_MACHINE_ID`; a resolver failure is
`RESOLVER_ERROR`. A match is a comparison, **not** proof that the cited claim is
true, authentic, permanent or human-reviewed.

The current live audit is `evidence/live-audit-36.md`. Its own first line is the
caveat that governs every number below:

> **CAVEAT: sampled re-audit; unsampled rows not verified; not a certification gate**

It sampled 40 findings (the file header says `sample_size: 40`, `MATCH 40`, `TOTAL 40`)
out of 627 findings in `canon/data/findings.jsonl`. The 587 unsampled rows are
**not verified by that audit**. Do not read a 40/40 result as a 627/627 result.

## 1. Pin the exact audit bytes you are reproducing

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 scripts/hux_content_id.py content-id evidence/live-audit-36.md --root .
grep -nE 'CAVEAT|sample_size|TOTAL' evidence/live-audit-36.md
```

`hux_content_id.py` emits a `hux-sha256-v1` envelope (bytes, SHA-256, stamp) and
writes nothing unless `--report` is given — it is omitted here. Byte identity is
not authenticity, availability or a human check (its stamp says so). The `grep`
reads the caveat and sample size straight from the committed evidence file.

## 2. Run the offline comparator over the corrected rows

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 scripts/compare_metadata.py
```

This uses `OfflineFixtureResolver` over `fixtures/registry-snapshots/` and the
four rows in `evidence/corrected-rows.json` (the rows that were once historic
errors). It prints `network=none verification_bypass=none` and the per-row verdicts.
Its `GATE: PASS (NOT PROVEN (offline fixtures))` line is the comparator's own result
on four fixtures — **not** GATE-0/1/2 and not a project gate.

## 3. Run the negative controls (the reason the comparator is trusted)

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 scripts/controls.py
```

Expected, from `evidence/negative-controls.json`:

| Control | Historic fault | Required verdict |
| --- | --- | --- |
| E1 | false DOI `10.1037/0022-3514.79.1.146` (volume 79) | `NOT_FOUND` |
| E2 | sepsis DOI resolves under HTTP 200 to the wrong paper | `MISMATCH` |
| E3 | "Fan & Chen" wrong author string | `MISMATCH` (displayed `CAUGHT`) |
| E4 | claim with no DOI | `NO_MACHINE_ID` |

The script fails non-zero on any deviation or tampered snapshot, and also requires
all four corrected rows to come back `MATCH`. These are offline fixtures; a pass
here means the checker detects the three errors that actually occurred, nothing more.

## 4. Confirm the sample is drawn, not exhaustive

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
python3 scripts/spotcheck.py --mode pr
```

`spotcheck.py` deterministically draws at least 3 findings per domain file with a
fixed PR seed (`HUX-PR-FIXED-2026-11-28`), prints `cycle_findings=75` for the 25
psychology files and `replay=identical`. It calls no resolver and no network. The
fixed seed makes a cycle reproducible; it does not make the sample complete.

## 5. Optional: re-resolve the four corrected DOIs live

```sh
# Live network step: only public DOIs are egressed; reports are written under /tmp.
cd /home/nedaktov/Desktop/HUMANUXUI
mkdir -p /tmp/opencode/hux-live-evidence
cp evidence/config.json /tmp/opencode/hux-live-evidence/config.json
python3 scripts/resolve_live.py --claims evidence/corrected-rows.json --evidence /tmp/opencode/hux-live-evidence --limit 12
```

`resolve_live.py` uses the chain Crossref → OpenAlex (corroboration) → Europe PMC
(fallback), polls politely (≤4 requests/s, ≤3 retries), and writes
`live-report.json` / `live-report.md` into the `--evidence` directory — here `/tmp`,
so the repo's `evidence/` is untouched. `--limit 12` is a request budget; exhausting
it is a failure, never a pass. There is no `--skip` or fail-open switch. The contact
in the User-Agent falls back to the script's declared default; no credential is
read or printed. `GATE: PASS (LIVE REGISTRY COMPARISON ...)` is that resolver's own
four-row verdict, **not** a project gate.

For the wider 40-row live audit use `scripts/live_audit_36.py`; it refuses to start
with an empty `HUX_CONTACT`, and its output carries the same sampled caveat. It is
not run here because it rewrites evidence reports and this recipe is non-destructive
to the tree.

## How to read the result honestly

- A `MATCH` means title/author/year agreement at the ratified threshold. It does
  **not** mean the finding's claim is correct; `canon/data/findings.jsonl` still
  carries `audit_verdict: PARTIAL` on most rows and `resolves: true` only records
  the archive's own stated citation check (`scripts/canon_etl.py` §honesty note 4).
- The 40/40 audit is a *sample*. Unsampled findings, repo links (`link_status:
  UNVERIFIED`) and repository licences (`licence: null`) are not validated by it.
- No result here changes GATE-0/1/2. `GATE-0 GREEN (caveated)`, `GATE-1 NOT GREEN`,
  `GATE-2 blocked (0/6)` are quoted from the vault, not re-certified by this guide.

*End of recipe — `NOT PROVEN — advisory, not a certification gate`.*
