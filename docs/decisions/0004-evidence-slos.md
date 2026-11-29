<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-C1-N25-20261129 -->

# 0004 — Proposed SLOs for evidence freshness

- **Status:** ACCEPTED — owner ratification recorded 2026-11-29. Advisory only;
  not a CI gate, not a certification, not an achieved result.
- **Owner (ratification): ACCEPTED — Ned Aktov — 2026-11-29**.
  The name is supplied by the owner, not invented by this recorder. Ratification
  is documentary and dated; it does not turn a proposal into a measurement.
- **Decision owner role:** evidence steward (role assigned, human not named);
  ratification requires a named non-author sign-off per the independence rule.
- **Date recorded:** 2026-11-29.
- **Recorder:** CODE AGENT FS-I5 (neglected item N-25). Custom recipe
  *honest-operations recorder*: a template is not an observation; a proposal is
  not a measurement.
- **Source:** `future-stack/research/fs-25.md` §3 (12 SLO proposals), §8 honesty
  notes; certified baselines in `research/FINAL-REPORT.md` and
  `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` (both 2026-11-28, sampled).
- **Related evidence:** `evidence/watch/report.md` (real `--dry-run` output),
  `evidence/watch/claims.json`, `docs/decisions/0002-stack-runtime.md`.

**Ratification addendum (2026-11-29):** the owner's "Ratify everything" decision is recorded in `40-OPERATIONS/OWNER-DECISIONS-2026-11-29.md` §1 row 6. The body below is preserved verbatim: every target remains a **proposed engineering choice, not a measured achievement**, and the honesty notes at the end stand unchanged. A signed slot does not supply human evidence, does not run a live audit, and does not turn an automated check into human validation.

## Decision (proposed, not ratified)

Adopt the twelve service-level objectives below as the **reliability contract
for the evidence itself**. The "production service" is the correctness and
availability of two sampled, dated corpora: 1,566 repository rows across 150
practices (96.4% relevance, 0 FAIL) and 627 findings / 625 unique DOIs
(154/154 re-verified sampled findings). A certification is a point-in-time
snapshot; these SLOs exist to make its decay visible instead of silent.

**Every target in this document is PROPOSED, not achieved.** The corpus numbers
they reference are counted facts from the two final reports; the targets are
engineering choices. None was measured by this recorder, and no scheduled audit
was run. Ratchet the DOI target from achieved reality — an SLO that opens at
99% against a measured 89% baseline is theatre.

### SLO-3 ratchet (the explicit baseline chain)

| Stage | Target | Kind | Status |
|---|---|---|---|
| baseline (measured, 625 unique DOIs) | **89%** | measured 2026-11-28 (sampled) | FACT — inherited, not re-attested here |
| first quarter | **≥95%** | proposed | UNRATIFIED — owner slot above |
| steady state | **≥99%** | proposed | UNRATIFIED — owner slot above |

Ratchet rule (proposed): move a stage only after **two consecutive clean
measurement windows**. `scripts/watch.py` renders this chain as
`baseline=89% -> first quarter=>=95% -> steady state=>=99%`; rendering is not
measurement.

## The twelve proposed SLOs

All windows, SLIs and actions below are **proposals**. "Alert / action" text
describes intended future behaviour; no such alert was dispatched by this
recorder.

| ID | SLO (proposed) | SLI (how it would be measured) | Proposed target | Window | Alert / action when breached |
|---|---|---|---|---|---|
| SLO-1 | Link re-verification coverage | Count of 1,566 GitHub URLs with a successful canonical API lookup and recorded `last_verified` ÷ 1,566 | 100% per 90 d, with ≥25% touched monthly so no row is >95 d stale | rolling 90 d | Any row older than 95 d blocks new "certified" claims; issue opened |
| SLO-2 | Dead / archived link detection latency (MTTD) | Days from a row first returning 404 or `archived: true` to its status flag being written | median ≤7 d, p95 ≤14 d | rolling 30 d | Dead row unflagged >14 d → P1 evidence-integrity incident |
| SLO-3 | DOI resolution rate | Unique DOIs resolving through `doi.org` ÷ 625 | **89% baseline → ≥95% first quarter → ≥99% steady state** | rolling 30 d, quarterly review | Unresolved DOI → issue in 1 business day; >1% unresolved → freeze new psychology findings |
| SLO-4 | DOI metadata match rate | DOIs whose Crossref **and** OpenAlex title/authors/year match the cited row ÷ DOIs checked | ≥97% (two registries must agree) | quarterly | Mismatch → human adjudication before publication; never auto-correct |
| SLO-5 | Uncorrected bad-citation budget | Known false DOIs / wrong-author strings still in a public file | 0, permanently | continuous | Any recurrence → revert to last signed good tag, re-run recertification gate |
| SLO-6 | Archival coverage — code | Cited repos with a stored SWHID and verified resolution ÷ live cited repos | ≥95% within 30 d of a row being added; 100% of 1,566 by end of first quarter | rolling 30 d | Missing SWHID → row is "unarchived", not "certified"; batch Save Code Now |
| SLO-7 | Archival coverage — web/DOI | Cited landing pages / DOI records with a Wayback snapshot or local WARC copy ÷ cited URLs | ≥90% within 30 d | rolling 30 d | Below target → ArchiveBox import for the shortfall before next badge |
| SLO-8 | Negative-control integrity | Deliberately fake URLs and a known-bad DOI that **correctly fail** each run | 100% — ≥2 fake URLs and 1 bad DOI per run; a passing control invalidates the run | every run | Checker declared broken; no certification until fixed |
| SLO-9 | Relevance gate | `(PASS + 0.5 × WEAK) / total`, FAIL counted separately | ≥80% fleet floor; ≥95% and 0 FAIL for any new batch | per audit and quarterly | Below floor → no ship claim; correction + independent re-auditor rule |
| SLO-10 | Certification freshness | Published badge states date and sample size, with independent re-auditor sign-off | re-audit within 30 d of any material table change and at least annually | rolling 365 d | Stale badge → remove it, do not merely update the number |
| SLO-11 | Backup RPO / RTO | Max data-loss window / measured restore time for corpus + audit artifacts | RPO ≤24 h, RTO ≤4 h; restore drill 100% success | daily backup, quarterly drill | Failed `restic check` or drill → P1; backup unverified until a restore succeeds |
| SLO-12 | Alert delivery | Time from failed audit job to human-visible notification | ≤5 min to ntfy/GitHub issue; ack within 1 business day | every run | No delivery → the audit is effectively not running |

## Error-budget policy (proposed)

Treat "stale or unarchived evidence" as the error budget. If SLO-1 or SLO-6 is
breached, **stop shipping new evidence claims** and spend the cycle re-verifying
and archiving — the direct analogue of freezing feature work when an
availability budget is exhausted. A 100% quarter-end coverage target is
deliberate: 1,566 authenticated API calls and 625 DOI lookups are cheap; the
cost is discipline, not infrastructure.

## Consequences / non-goals

- No new scheduled workflow, DOI mint, Alertmanager stack or paid SaaS is
  authorised by this record. Scheduled execution is a separate, human-owned
  decision.
- No corpus byte is edited here. The two certified corpora remain sampled,
  dated judgements; this document does not upgrade them.
- "Proposed" means ratification has not happened. Two consecutive clean
  windows, a named non-author sign-off and a dated commit are required before
  any target is called adopted.

## Honesty notes

- **No live audit was executed by this recorder.** No link was re-fetched and no
  DOI re-resolved. The `89%` figure is inherited from the psychology final
  report, not measured here.
- **Resolution is not truth.** A DOI can resolve perfectly to the wrong paper;
  HTTP 200 and archived snapshots prove availability, not that a causal claim
  survives replication.
- **The watch report is an observation, not a gate.** `evidence/watch/report.md`
  contains real `--dry-run` stdout with `dispatch=WOULD-DISPATCH`; its exit 0 is
  a rendering property, and its LINK-001 alert event derives from pinned
  fixture state, not a live sweep.
- **Not legal advice and not certification.** This is reliability engineering
  guidance; it does not make any "validated", "accessible" or green-gate claim.
