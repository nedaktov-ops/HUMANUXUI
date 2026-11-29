<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-I8-FINAL-COVERAGE-20261129 -->

# FINAL-COVERAGE — future-stack reconciliation and FS-I fleet register

> **Report label: `NOT PROVEN — advisory coverage record, not a gate`.** This
> file is a **coverage closer**, not a validation, conformance or "wow" claim.
> The reconciliation numbers below were recomputed from disk on 2026-11-29 by
> `python3 scripts/hux.py coverage`; the per-file URL figures are transcribed
> from `C-2-coverage.md`, which parsed all 26 files directly. None was copied
> on trust from a summary.
> **Cost: 0.** No git command, credential, corpus byte, canon file, gate
> record or new tool was touched by this closer. The sole build-plan authority
> remains `future-stack/reviews/RECONCILIATION-ADR.md`; the `fs-*.md` files are
> evidence only.

## 1. Reconciliation (independently recomputed)

| Metric | Value | Source of the count |
| --- | ---: | --- |
| `fs-*.md` source files | **26** | `future-stack/research/fs-01.md` … `fs-26.md` |
| Recommendation rows (9-column parse) | **457** | `evidence/future-stack-inventory.json` `recommendation_count` = 457; `recommendations` length = 457 |
| Unique URLs | **764** | inventory `unique_urls` = 764; `links` keys = 764 |
| Total URL occurrences | **1,098** | inventory link-occurrence refs; six slice occurrence sums |
| Link slices | **6** | `evidence/future-stack-link-slice-1.json` … `-6.json` |
| Double-assigned URLs | **0** | union of six slices = 764 unique; no URL in two slices |
| URLs in no slice | **0** | union covers all 764 |
| Recommendation cell mismatches | **0** | tool / version / source / confidence vs inventory |

The naive `https?://` regex cross-check yields 757 unique URLs / 1,096
occurrences; the 7-unique and 2-occurrence deltas are extraction artefacts of
that regex (placeholder braces, quotes and ellipses adjacent to URLs), not
missing URLs. Every one of the 764 inventory URLs resolves as a literal
substring in at least one of the 26 files, and all 1,098 occurrence references
resolve to a real file:line. This is recorded in `C-2-coverage.md` and was
re-observed by the `coverage` lane.

### 1.1 Per-file counts (26 files, 457 rows, 764 unique URLs)

| File | Rows | URL occurrences | Unique URLs | File | Rows | URL occurrences | Unique URLs |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| fs-01.md | 18 | 35 | 25 | fs-14.md | 19 | 35 | 27 |
| fs-02.md | 15 | 36 | 29 | fs-15.md | 20 | 24 | 24 |
| fs-03.md | 16 | 56 | 46 | fs-16.md | 19 | 78 | 37 |
| fs-04.md | 18 | 52 | 43 | fs-17.md | 17 | 44 | 29 |
| fs-05.md | 20 | 47 | 42 | fs-18.md | 17 | 59 | 43 |
| fs-06.md | 15 | 29 | 21 | fs-19.md | 17 | 45 | 39 |
| fs-07.md | 18 | 39 | 30 | fs-20.md | 19 | 55 | 45 |
| fs-08.md | 19 | 63 | 55 | fs-21.md | 20 | 39 | 25 |
| fs-09.md | 23 | 36 | 29 | fs-22.md | 18 | 35 | 20 |
| fs-10.md | 18 | 31 | 24 | fs-23.md | 21 | 57 | 44 |
| fs-11.md | 17 | 40 | 30 | fs-24.md | 15 | 37 | 33 |
| fs-12.md | 16 | 37 | 27 | fs-25.md | 14 | 19 | 15 |
| fs-13.md | 15 | 49 | 36 | fs-26.md | 13 | 21 | 20 |
| **TOTAL** | **228** | **550** | — | **TOTAL** | **229** | **548** | **764 global** |

(Per-file figures are transcribed from `C-2-coverage.md`, which parsed all 26
files directly. Left half fs-01…fs-13 = 228 rows; right half fs-14…fs-26 =
229 rows; 228 + 229 = 457. URL occurrences 550 + 548 = 1,098.)

## 2. Six row-coverage reports reconciled

| Report | Scope (`fs-*.md`) | Rows | Reconciles |
| --- | --- | ---: | --- |
| `ROW-COVERAGE-A.md` | fs-01 … fs-04 (18+15+16+18) | **67** | YES |
| `ROW-COVERAGE-B.md` | fs-05 … fs-09 (20+15+18+19+23) | **95** | YES |
| `ROW-COVERAGE-C.md` | fs-10 … fs-14 (18+17+16+15+19) | **85** | YES |
| `ROW-COVERAGE-D.md` | fs-15 … fs-19 (20+19+17+17+17) | **90** | YES |
| `ROW-COVERAGE-E.md` | fs-20 … fs-23 (19+20+18+21) | **78** | YES |
| `ROW-COVERAGE-F.md` | fs-24 … fs-26 (15+14+13) | **42** | YES |
| **Sum** | **fs-01 … fs-26** | **457** | **= inventory 457** |

`67 + 95 + 85 + 90 + 78 + 42 = 457`. The `coverage` lane re-counts all six
reports from disk with the pattern `^\|\s*fs-\d+\.md\s*\|\s*\d+\s*\|` and
fails closed on any count change, missing file or malformed inventory. Each of
the 457 inventory keys `(file, row)` appears in exactly one report; no row is
merged, double-counted or omitted.

## 3. The eight implemented FS-I items

All eight are **implementation complete and re-runnable offline**; none is a
gate pass, a measurement or a human ratification. The on-disk trace headers are
authoritative where present (`FS-I4`, `FS-I5`, `FS-I7`); the packet-to-artefact
list for the remaining items is quoted from the integration brief.

| Item | What was built | On-disk evidence | Status |
| --- | --- | --- | --- |
| **FS-I1** | Read-only MCP-style stdio canon interface: `server/discover`, `tools/list`, four read-only `tools/call` tools; no write, network, subprocess or credential | `tools/mcp/server.py`, `tools/mcp/README.md`, `engine/tests/python/test_mcp_server.py` | PROVEN — implementation only; NOT PROVEN stamp on every response |
| **FS-I2** | Report-only CI substrate: evidence gate, security advisory, one dependency bot, runtime pin record | `.github/workflows/evidence-gate.yml`, `.github/workflows/security-advisory.yml`, `.github/dependabot.yml`, `evidence/ci-advisory.md`, `tools/fixtures/runtime/pins.md` | PROVEN — implementation only; no status check enforced |
| **FS-I3** | Governance and licensing quality artefacts: ownership routing, PR evidence template, independence policy, citation metadata, code of conduct, governance record, licence-field checker | `CODEOWNERS`, `.github/CODEOWNERS`, `.github/pull_request_template.md`, `docs/reviews/independence-policy.md`, `CITATION.cff`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `tools/fixtures/licensing/check_licence_fields.py` | PROVEN — implementation only; checker findings are advisory |
| **FS-I4** | Descriptive MADRs, working V1–V9 index, changelog pointer list, ADR ratification-slot lint, governance status index | `docs/decisions/0002-stack-runtime.md`, `docs/decisions/0003-vision-clause-index.md`, `CHANGELOG.md`, `tools/fixtures/governance/vision_clause_lint.py`, `evidence/governance-status.md` (all traced `HUX-GOV-FS-I4`) | PROVEN — implementation only; owner slots EMPTY, UNRATIFIED |
| **FS-I5** | Neglected-item cleanup: real watch dry-run observation, proposed evidence SLOs, privacy notice + Article-30-style register, documentary threat models, offline tracker scanner | `evidence/watch/report.md`, `docs/decisions/0004-evidence-slos.md`, `PRIVACY.md`, `privacy/processing-register.md`, `docs/threat-models/README.md`, `scripts/fixtures/tracker_scan.py` | PROVEN — implementation only; proposals unratified, no AT/measurement |
| **FS-I6** | Discovery and accessibility policy artefacts: honest accessibility statement, standards-vs-proposals agent/crawler policy, structural discovery checker | `ACCESSIBILITY.md`, `docs/agent-policy.md`, `tools/fixtures/discovery/check_discovery.py` | PROVEN — implementation only; no conformance or crawl claim |
| **FS-I7** | DTCG-shaped token projection and parity/drift checker, plus four how-to/data documents | `tokens/primary/tokens.json`, `tools/fixtures/tokens/dtcg_drift.py`, `docs/how-to/reproduce-a-verified-link.md`, `docs/performance-budget.md`, `DATA.md`, `docs/how-to/self-host-the-evidence-site.md` (traced `HUX-FS-I7-*`) | PROVEN — implementation only; projection not a W3C standard |
| **FS-I8** | Single-surface visibility: `hux.py` lanes `mcp`, `verify-future`, `coverage`; `justfile` `verify-future` with fail-closed guard; Bats count 30→31; this closer, the handoff and PACE D-042 | `scripts/hux.py`, `justfile`, `tests/verify_meta.bats`, this file, `HUMANUXUI Vault/30-EVIDENCE/reviews/handoffs/FS-I1..FS-I8-handoff.md`, `PACE-DECISION-FRAMEWORK.md` D-042 | PROVEN — implementation only; gates unchanged |

## 4. Remaining WATCH / DEFERRED items and why they remain

The table below groups every non-implemented disposition recorded in the six
row-coverage reports. Counts are mechanical tallies of disposition cells,
descriptive only. **Every one of these rows has an explicit disposition and a
reason in its parent report; none is silently dropped.**

| Disposition family | Rows | Why it remains (not a defect, not owed work today) |
| --- | ---: | --- |
| `WATCH-ONLY` (A/B/D/E) | **84** | Research itself marks the item pre-1.0, optional, compatibility-only or a watch option (e.g. WebGPU CR draft, A2A Agent Cards, WebMCP origin trial, CrUX/RUM Archive external datasets). No shipped surface depends on it. |
| `WATCH` (C) | **19** | ADR Stage-2 discovery/opt-in gate has not fired: no external consumer for JSON-LD/JSON Schema extensions, no named HTTP API consumer, no second compiler. Absence is intentional. |
| `DEFERRED-ADR` (C) | **16** | `RECONCILIATION-ADR.md` defers until a named trigger: an external consumer for OpenAPI 3.1.2, an MCP host demand, a named human-first AI feature, or Stage 2 discovery. The local read-only stand-in is recorded, not the official SDK. |
| `DEFERRED` (E) | **9** | ADR-RC-000 Stage-2 deferral: Vitest/Playwright until an interactive island or rendered-site E2E exists; ai-training crawler tokens until the owner ratifies a posture. |
| `DEFERRED (stage)` (C) | **5** | Staged adoption path named but not reached; no artefact is expected at this stage. |
| `STAGE-2 OPT-IN / NO`, `NO / deferred`, `NO / scale-up option` (F) | **8** | fs-24 C-20 banner marks r1–r13 opt-in after Stage 0; fs-25 r12 is a documented scale-up watch. Conditional tasks are supplied for the live substitute only. |
| `HUMAN-GATED` (D) | **5** | Owner ratification must precede code: OpenAI/Anthropic/Perplexity/Apple crawler training splits and the `__usage_ai-training` draft token (fs-16 §6). No agent may fill that decision. |
| `DO-NOT-ADOPT` (A/B) | **4** | Research "do not use / retire" section or ADR names the choice as not the default (e.g. paid hosted a11y SaaS, unsafe token registry). Deliberately declined, not neglected. |
| `DECLINED` (E) | **1** | ADR-RC-000 D4 bans self-certification; a self-awarded badge would breach "evidence over assertion". |
| `NOT-APPLICABLE` (E) | **1** | Row is conditional on a precondition absent from the tree (no HTTP API). |

Rows marked `NEGLECTED` / `NOT IMPLEMENTED` / `NO` (A 3, B 30, C 18, D 52, E
29, F 20 — F excludes the 8 NO-family rows already grouped above as deferred)
are **owed work with an exact-path task and acceptance string in
their parent report** — they are not WATCH/DEFERRED and are counted here so the
457-row total is fully accounted for. `PARTIAL` rows (A 9, B 16, C 19, D 18,
E 13, F 7) carry a named gap; `IMPLEMENTED`/`ADOPTED`/`YES` rows (A 8, B 15, C
8, D 3, E 11, F 5) point to a named on-disk artefact; `SUPERSEDED` rows (A 13,
B 3, D 1, E 2, F 2) carry the ADR override note and are not counted as owed
work. The disposition tallies are transcribed from the six reports and sum to
457 in each report; they are descriptive, not a gate result.

## 5. Explicit non-dropped statement

> **No element was silently dropped.** All 26 research files, all 457
> recommendation rows, all 764 unique URLs and all six link slices are present
> either as a named artefact/gap in the six `ROW-COVERAGE-*.md` reports or as a
> WATCH/DEFERRED/HUMAN-GATED/DECLINED disposition with its reason. The
> `coverage` lane mechanically re-counts every row and fails closed if any
> report loses a row or the inventory drifts. A row left unimplemented is
> recorded as such with a proposed path and acceptance; a row declined by the
> ADR keeps the ADR note rather than being rewritten into a false "done".

## 6. Scope and truth

- **Cost: 0.** Stdlib re-count only; no install, network, account, credential,
  git operation, corpus/canon edit or measurement.
- **Gates unchanged, quoted not re-certified:** GATE-0 **GREEN (caveated)**,
  GATE-1 **NOT GREEN**, GATE-2 **blocked (0/6)**.
- **No gate claim:** a clean reconciliation is a coverage fact, not a gate
  pass, an owner ratification, a validated outcome, a conformance result or a
  "wow" claim. Human-only blockers O-01…O-06 remain human-only.
