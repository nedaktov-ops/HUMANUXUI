<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Watch-signal first report — dry-run observation

> **Packet:** W1-A10 · **Roadmap action:** 14 · **Gate evidence:** GATE-1 #9/#10.
> **Producer:** `scripts/watch.py --dry-run` (stdlib, read-only, no egress).
> **Observer / recorder:** CODE AGENT FS-I5 (neglected items N-25/N-24/N-10;
> custom recipe *honest-operations recorder*).
> **Observation date:** 2026-11-29.
> **Status:** DRY-RUN OBSERVATION — real pasted stdout, not a live scheduled run.
> **Gate claim:** NONE. GATE-1 #10 stays **NOT PROVEN** for a *live scheduled*
> run and for the LINK-001 triage; this file replaces the former placeholder
> body with a real observation and advances no gate.

## Observation note (dated, binding)

The block under **Raw output** is the verbatim stdout of one manual invocation
of `python3 scripts/watch.py --dry-run`, executed by this recorder on
2026-11-29 from the repository root. It is **not** the output of a cron job or
CI `schedule` trigger: no scheduler fired, no alert was dispatched, no network
egress occurred, no credential was read, and no corpus byte was written. The
literal `dispatch=WOULD-DISPATCH` in the output is the tool's own dry-run
rendering, not evidence of a delivery.

A placeholder is not an observation. The former instruction rows and the
"paste here" placeholder were removed rather than copied forward; no row value,
count or miss state was typed by hand. Everything below the divider is machine
output. The policy summary that follows the output is **interpretation only**
and is labelled as such.

## Leash policy (documented context, not machine output)

- A proposal is a **label, never a CI gate** — every proposal row carries
  `status=watch-only` and `gate=none (label only)`; proposal state cannot change
  the exit code.
- Two consecutive silent misses are an incident (P1); one miss is recorded and
  watched. The tool rendered **one** such event: LINK-001.
- No third-party egress of corpus text. No DOI resolver, ToS fetch or link
  fetch was performed by this recorder.
- No corpus DOI minted until archival copies exist: `corpus_doi_minted=NO`.
- Alert path rendered (not dispatched): **ntfy -> GitHub issue** with labels
  `evidence-integrity`, `needs-reaudit`.

## SLO-3 ratchet (proposed, not achieved)

`89% baseline -> >=95% first quarter -> >=99% steady state` — ratchet only after
two consecutive clean measurement windows over 625 unique DOIs. The 89% is the
measured baseline; the two higher targets are **proposals**, recorded in
`docs/decisions/0004-evidence-slos.md` with an unratified owner slot.

## Raw output (verbatim, captured 2026-11-29)

```text
==============================================================================
HUMANUXUI watch-signal report
mode=dry-run  source=pinned-fixture-state  egress=NONE  corpus_writes=NONE
scope=W1-A10 / roadmap action 14 / GATE-1 item 9
==============================================================================

POLICY -- a proposal is a label, never a CI gate
  proposals: llms.txt v2.1, WebMCP, WCAG 3, APCA, DTCG
  every proposal row -> status=watch-only, gate=none (label only)
  proposal state NEVER changes the exit code; this report exits 0

SLO-3 ratchet (DOI resolution, benchmark 625 unique DOIs)
  baseline=89%  ->  first quarter=>=95%  ->  steady state=>=99%
  rule: ratchet only after two consecutive clean measurement windows

DOI-MINT RULE -- no corpus DOI minted until archival copies exist
  corpus_doi_minted=NO  blocked_by='SWHID + local WARC + third copy absent'
  a DOI promises persistence; without archival copies the promise is hollow

------------------------------------------------------------------------------
[version/ToS]
id         subject                              status         observed           misses gate
VER-001    GitHub ToS / AI-training clause (... watch          unchanged          0      n/a
VER-002    llms.txt v2.1                        watch-only     informal proposal  0      none (label only)
VER-003    WebMCP                               watch-only     informal proposal  0      none (label only)
VER-004    WCAG 3                               watch-only     draft, not a standard 0      none (label only)
VER-005    APCA                                 watch-only     community proposal 0      none (label only)
VER-006    DTCG                                 watch-only     draft tokens format 0      none (label only)
VER-007    GitHub Actions SHA pinning snapshot  re-verify      dated 2026-11-29   0      n/a

------------------------------------------------------------------------------
[link-rot]
id         subject                              status         observed           misses gate
LINK-001   canonical owner drift (amzn/ -> s... watch          2 silent misses    2      n/a
LINK-002   DeepSpeech / coqui-ai STT dead repos contained      dead-archived      0      n/a
LINK-003   negative-control fake URL must 404   control-ok     404 as expected    0      n/a

------------------------------------------------------------------------------
[licence]
id         subject                              status         observed           misses gate
LIC-001    Open WebUI (NOASSERTION control)     BLOCKED        NOASSERTION        0      n/a
LIC-002    SSPL / Elastic / BUSL source-avai... BLOCKED        not OSD-conformant 0      n/a
LIC-003    SPDX 3.0.1 / REUSE 3.3 snapshot r... watch          1 silent miss      1      n/a

------------------------------------------------------------------------------
[claim]
id         subject                              status         observed           misses gate
CLM-001    SLO-3 DOI resolution (625 unique ... tracking       89% baseline       0      n/a
CLM-002    corpus DOI mint                      blocked        archival copies absent 0      n/a
CLM-003    P06 f16 belonging 'halved the gap... watch-list     contested          0      n/a

------------------------------------------------------------------------------
[alert events]  threshold=2 consecutive misses -> ntfy -> GitHub issue
  ALERT row=LINK-001 severity=P1 kind=two-consecutive-misses misses=2
        subject=canonical owner drift (amzn/ -> style-dictionary/)
        labels=evidence-integrity,needs-reaudit route=ntfy -> GitHub issue
        dispatch=WOULD-DISPATCH (dry-run: no egress, no credentials)
  note: one miss is watched; two consecutive misses are a P1 incident

------------------------------------------------------------------------------
[claim register]  evidence/watch/claims.json state=loaded claims=8
  register is evidence, not a gate: unreadable/missing never fails this run

SUMMARY rows=16 proposals=5 watch_only_rows=5 alert_events=1 exit=0
==============================================================================
```

## Recorder interpretation (not machine output)

- The report exited **0** by construction: 16 rows, 5 proposals, 5 watch-only
  rows, 1 alert event. That exit code is a rendering property of the tool, not
  a gate verdict.
- **LINK-001** (canonical owner drift `amzn/` -> `style-dictionary/`) holds two
  consecutive misses and therefore renders a P1 alert event. The source of
  those misses is the tool's pinned fixture state (`MISS_STATE`), not a fresh
  live sweep. Triage of the real backlog row remains an open human task; this
  observation does **not** clear it.
- **LIC-003** holds one miss and is watched, not an incident.
- The claim register loaded successfully with **8** claims; it is evidence, not
  a gate, so an unreadable register would not have failed this run.
- The DOI ratchet is shown as a proposal chain; only `baseline=89%` is recorded
  as measured. No target was achieved or certified here.
