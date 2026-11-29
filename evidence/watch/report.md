<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Watch-signal first report — template

> **Packet:** W1-A10 · **Roadmap action:** 14 · **Gate evidence:** GATE-1 #9.
> **Producer:** `scripts/watch.py --dry-run` (stdlib, read-only, no egress).
> **Status:** TEMPLATE — rows below are pinned fixture state, not live checks.
> **Result:** `NOT PROVEN` until nedaktov-ops pastes raw `--dry-run` output here
> and the supervisor + reviewer certify it. Evidence over assertion.

## Leash policy (binding)

- A proposal is a **label, never a CI gate**. Every proposal row carries the
  literal `watch-only` and `gate=none`; proposal state never changes exit code.
- **Two consecutive silent misses are an incident** (P1, SLO-12 watch signal),
  not a shrug. One miss is recorded and watched; two in a row raise an alert.
- **No third-party egress of corpus text.** This report is rendered locally from
  pinned state; no DOI resolver, ToS fetch or link fetch was performed.
- **No corpus DOI minted until archival copies exist** (SWHID + local WARC + a
  third copy). `corpus_doi_minted=NO`.
- Alert path: **ntfy -> GitHub issue** (labels `evidence-integrity`,
  `needs-reaudit`; ack within 1 business day).

## SLO-3 ratchet

`89% baseline -> >=95% first quarter -> >=99% steady state` — ratchet only after
two consecutive clean measurement windows (DOI resolution over 625 unique DOIs).

## Rows

### version / ToS

| id | subject | observed | status | misses | gate |
| --- | --- | --- | --- | ---: | --- |
| VER-001 | GitHub ToS / AI-training clause (C-02) | unchanged | watch | 0 | n/a |
| VER-002 | llms.txt v2.1 | informal proposal | watch-only | 0 | none (label only) |
| VER-003 | WebMCP | informal proposal | watch-only | 0 | none (label only) |
| VER-004 | WCAG 3 | draft, not a standard | watch-only | 0 | none (label only) |
| VER-005 | APCA | community proposal | watch-only | 0 | none (label only) |
| VER-006 | DTCG | draft tokens format | watch-only | 0 | none (label only) |
| VER-007 | GitHub Actions SHA pinning snapshot | dated 2026-11-29 | re-verify | 0 | n/a |

### link-rot

| id | subject | observed | status | misses | gate |
| --- | --- | --- | --- | ---: | --- |
| LINK-001 | canonical owner drift (amzn/ -> style-dictionary/) | 2 silent misses | watch | 2 | n/a |
| LINK-002 | DeepSpeech / coqui-ai STT dead repos | dead-archived | contained | 0 | n/a |
| LINK-003 | negative-control fake URL must 404 | 404 as expected | control-ok | 0 | n/a |

### licence

| id | subject | observed | status | misses | gate |
| --- | --- | --- | --- | ---: | --- |
| LIC-001 | Open WebUI (NOASSERTION control) | NOASSERTION | BLOCKED | 0 | n/a |
| LIC-002 | SSPL / Elastic / BUSL source-available red line | not OSD-conformant | BLOCKED | 0 | n/a |
| LIC-003 | SPDX 3.0.1 / REUSE 3.3 snapshot re-verify | 1 silent miss | watch | 1 | n/a |

### claim

| id | subject | observed | status | misses | gate |
| --- | --- | --- | --- | ---: | --- |
| CLM-001 | SLO-3 DOI resolution (625 unique DOIs) | 89% baseline | tracking | 0 | n/a |
| CLM-002 | corpus DOI mint | archival copies absent | blocked | 0 | n/a |
| CLM-003 | P06 f16 belonging "halved the gap" (N=92) | contested | watch-list | 0 | n/a |

## Alert events

- **LINK-001** — 2 consecutive misses -> `P1`, kind `two-consecutive-misses`,
  labels `evidence-integrity,needs-reaudit`, route **ntfy -> GitHub issue**.
  Dry-run renders `dispatch=WOULD-DISPATCH` (no egress, no credentials).
- One silent miss (LIC-003) is recorded and watched, not an incident.

## Raw output (paste here)

`NOT PROVEN` — nedaktov-ops to paste raw `python3 scripts/watch.py --dry-run`
output and date the paste before this report is called first-report green.
