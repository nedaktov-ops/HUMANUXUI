<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# M-02 handoff — `hux challenge`: source-based dogma-challenge CLI

> **Agent:** CODE AGENT M-02 (CW-2 fail-closed CLI implementer; custom recipe:
> source-bound folklore challenger). **Role:** writes files only — no git, no
> push, no credential, no corpus/canon/baseline edit, no gate, no measurement,
> no claim. **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** NOT PROVEN — implementation only. **Cost: 0.** No gate advanced.
> **Report label:** `NOT PROVEN — advisory evidence, not a gate`.
> **Trace:** `HUX-BUILD-M-02-20261129`.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).

---

## 1. Deliverables (exact paths)

- `scripts/hux_challenge.py` — stdlib-only module (version `0.1.0`). Rebuilds its
  register at every invocation from `psychology-research/PSYCHOLOGY-FINAL-REPORT.md`
  §7 (24 folklore rows) and resolves `fN` refs to zero-padded `Pnn-FNN` canon ids
  through the read-only `hux_engine` query API. Prints only canon-resolved ids,
  the verbatim §7 popular claim and correction, and verbatim canon confidence /
  confidence_note / replication_status / audit_verdict / source_confidence_label /
  last_verified / source_provenance / content_hash plus URL-kind and DOI-kind
  source locators. `--upgrade` is refused unconditionally; unknown claim or id
  fails closed. Both `--format json` and `--format text` carry the fixed stamp.
- `scripts/hux.py` — **additive wiring only**: one `challenge` subcommand and a
  delegating handler that forwards parsed arguments to `hux_challenge.main`.
  This was necessary because the five §M-02 acceptance commands invoke
  `python3 scripts/hux.py challenge ...`; `doctor`, `verify`, `build` and
  `status` keep their contracts unchanged. (Consistent with X-7's prior
  additive `hux.py` extension for component checkers.)
- `tools/fixtures/challenge/registered.json`,
  `tools/fixtures/challenge/unregistered.json`,
  `tools/fixtures/challenge/upgrade-attempt.json` — captured invocations,
  expected/observed exit codes and raw stdout/stderr, written from the actual
  runs below (not reconstructed).
- This handoff.

## 2. Exact acceptance commands, raw output and EXIT

The five commands below were run in `$ROOT` with `$ROOT` exported to
`/home/nedaktov/Desktop/HUMANUXUI`. Stdout/stderr are unedited captures from
those runs. The first two exit 0 with only canon-resolved ids and verbatim
fields; the last three exit 2. No command printed a score or a `wow` token.

```text
$ python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --claim "7±2" --format json
{
  "correction_source": "psychology-research/PSYCHOLOGY-FINAL-REPORT.md §7",
  "finding_ids": [
    "P01-F01",
    "P01-F02",
    "P08-F29",
    "P09-F04",
    "P09-F05",
    "P15-F14",
    "P15-F15"
  ],
  "findings": [
    {
      "audit_verdict": "PARTIAL",
      "claim": "Miller never claimed a hard seven-item limit. He distinguished the span of absolute judgment (about seven categories) from the span of immediate memory (about seven chunks), called conflating them \"a fundamental mistake\", and argued the bottleneck is broken by recoding/chunking — packaging more bits into each chunk.",
      "confidence": "HIGH",
      "confidence_note": "Source caveat: foundational, peer-reviewed. Limit: Miller himself called seven a rough estimate; he studied recoding of simple lab stimuli, not menus or dashboards.",
      "content_hash": "sha256:5f616d61aa4ca742af93fd49fbb99011f74195ccb2eb291cb18f08302b276c74",
      "id": "P01-F01",
      "last_verified": "2026-11-28",
      "replication_status": "SINGLE_STUDY",
      "source_confidence_label": "HIGH",
      "source_dois": [
        "10.1037/h0043158"
      ],
      "source_provenance": {
        "file": "psychology-research/P01-cognitive-architecture.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 13,
        "table_row": 1
      },
      "source_urls": [],
      "title": "Miller's \"magical number seven\" — correctly read"
    },
    {
      "audit_verdict": "PARTIAL",
      "claim": "Reviewing 17 independent estimates, all but one fell between 3 and 5 chunks and most between 3 and 4. Miller's seven was \"meant more as a rough estimate and a rhetorical device than as a real capacity limit\". The limit applies to the focus of attention under conditions that block rehearsal and recoding.",
      "confidence": "HIGH",
      "confidence_note": "Source caveat: peer-reviewed target article with wide citation. Limit: only observable under specific blocking conditions; real users chunk freely, so real-world spans are larger and highly strategy-dependent.",
      "content_hash": "sha256:a8697cb31bd92f750095d8e8ebab5b65ba78fd261e94b17ed6c6748d55a03cc4",
      "id": "P01-F02",
      "last_verified": "2026-11-28",
      "replication_status": "SINGLE_STUDY",
      "source_confidence_label": "HIGH",
      "source_dois": [
        "10.1017/S0140525X01003922"
      ],
      "source_provenance": {
        "file": "psychology-research/P01-cognitive-architecture.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 14,
        "table_row": 2
      },
      "source_urls": [],
      "title": "Cowan's capacity limit ≈ 4 chunks"
    },
    {
      "audit_verdict": "PARTIAL",
      "claim": "[think] Miller's paper concerns channel capacity for one-dimensional absolute judgement and immediate memory span; the design folklore that interfaces must show no more than seven menu items is a misapplication of it.",
      "confidence": "HIGH",
      "confidence_note": "Source caveat: for Miller's original result; LOW for the menu folklore. Limit: the popular UI rule is not Miller's claim and should never be cited as if it were.",
      "content_hash": "sha256:dcffdaca0424e51645ce9dc1d7be63ca56d8de6cd9e01cc813293ece7313cacd",
      "id": "P08-F29",
      "last_verified": "2026-11-28",
      "replication_status": "SINGLE_STUDY",
      "source_confidence_label": "HIGH",
      "source_dois": [
        "10.1037/h0043158"
      ],
      "source_provenance": {
        "file": "psychology-research/P08-hci-psychology.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 39,
        "table_row": 29
      },
      "source_urls": [],
      "title": "Miller's \"7 ± 2\" and its misapplication"
    },
    {
      "audit_verdict": "DOWNGRADED",
      "claim": "Miller's paper is about recoding into chunks, not a design law that interfaces must contain seven items. Miller himself called the convergence of sevens \"a pernicious, Pythagorean coincidence,\" and later said the important contribution was chunking, not the number.",
      "confidence": "HIGH",
      "confidence_note": "Source caveat: for the original and the retrospective. Limit: the folklore claim is false; treat any source quoting \"Miller says 7 items on a screen\" as unreliable. Archive alias preserved (soft-delete only) for duplicate-register pair 3; canonical owner domain P01 pending human approval.",
      "content_hash": "sha256:831f7597c8037b7825a54677381521bf6d4dbd750e3f9100be84cce5ec66861d",
      "id": "P09-F04",
      "last_verified": "2026-11-28",
      "replication_status": "ESTABLISHED_MYTH_CORRECTION",
      "source_confidence_label": "HIGH",
      "source_dois": [
        "10.1037/h0043158",
        "10.1037/a0039035"
      ],
      "source_provenance": {
        "file": "psychology-research/P09-cognitive-load.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 23,
        "table_row": 4
      },
      "source_urls": [],
      "title": "Chunking — and the \"7±2\" folklore flag"
    },
    {
      "audit_verdict": "CONFIRMED",
      "claim": "Under conditions that block recoding and rehearsal, the focus of attention holds roughly three to five chunks, not seven. Capacity estimates depend heavily on task and on what counts as a chunk.",
      "confidence": "MEDIUM",
      "confidence_note": "Source caveat: peer-reviewed target article with peer commentary; the exact number and its boundary conditions remain debated. Archive alias preserved (soft-delete only) for duplicate-register pair 3; canonical owner domain P01 pending human approval.",
      "content_hash": "sha256:1fd247c318ea08abaa59eb8c5af280f8b77aa4fe5674d1fec2df7dab2b0e637e",
      "id": "P09-F05",
      "last_verified": "2026-11-28",
      "replication_status": "CONTESTED",
      "source_confidence_label": "MEDIUM",
      "source_dois": [
        "10.1017/S0140525X01003922"
      ],
      "source_provenance": {
        "file": "psychology-research/P09-cognitive-load.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 24,
        "table_row": 5
      },
      "source_urls": [],
      "title": "Cowan's capacity limit (~4 chunks)"
    },
    {
      "audit_verdict": "DOWNGRADED",
      "claim": "Miller's paper concerns absolute judgement and memory span with chunking; it never gave a universal rule that interfaces should show seven items. Treating 7 ± 2 as a design law is a misquotation.",
      "confidence": "HIGH",
      "confidence_note": "Source caveat: for what the paper actually says; the folklore is false. Caveat: Miller's capacity findings are still valid for the tasks he studied.",
      "content_hash": "sha256:3237f4467ec026c8a8f33f23b750b8d23012bb74cbe08bba2c78028dfaac0a8d",
      "id": "P15-F14",
      "last_verified": "2026-11-28",
      "replication_status": "ESTABLISHED_MYTH_CORRECTION",
      "source_confidence_label": "HIGH",
      "source_dois": [
        "10.1037/h0043158"
      ],
      "source_provenance": {
        "file": "psychology-research/P15-visual-perception.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 32,
        "table_row": 14
      },
      "source_urls": [],
      "title": "\"7 ± 2 items\" is a folklore misquote"
    },
    {
      "audit_verdict": "PARTIAL",
      "claim": "With rehearsal and grouping controlled, adult working-memory capacity is closer to four chunks than seven; capacity varies with the material and strategy.",
      "confidence": "MEDIUM",
      "confidence_note": "Source caveat: peer-reviewed target article with commentary; the precise capacity number is theoretically contested.",
      "content_hash": "sha256:f26c35b30f9adcb32662b6c6e0e40737fdaf083702fc3cad8d26685127214d7d",
      "id": "P15-F15",
      "last_verified": "2026-11-28",
      "replication_status": "CONTESTED",
      "source_confidence_label": "MEDIUM",
      "source_dois": [
        "10.1017/S0140525X01003922"
      ],
      "source_provenance": {
        "file": "psychology-research/P15-visual-perception.md",
        "ingested_at": "2026-11-29T00:00:00Z",
        "line_no": 33,
        "table_row": 15
      },
      "source_urls": [],
      "title": "Working memory capacity ≈ 4 chunks"
    }
  ],
  "label": "NOT PROVEN — advisory evidence, not a gate",
  "popular_claim": "\"Interfaces must show no more than 7±2 items\"",
  "query": {
    "kind": "claim",
    "value": "7±2"
  },
  "source_urls": [],
  "stamp": "NOT PROVEN — advisory evidence, not a gate",
  "tool": "hux_challenge",
  "trace": "HUX-BUILD-M-02-20261129",
  "upgrade_refused": false,
  "verified_correction": "Miller distinguished absolute judgement from memory span and called the conflation \"a fundamental mistake\"; the key contribution was **recoding/chunking**; focus of attention is closer to **~4 chunks** under blocking conditions. The menu rule is a misquote.",
  "version": "0.1.0"
}
EXIT=0

$ python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --claim "dopamine = pleasure" --format text
hux challenge 0.1.0 | NOT PROVEN — advisory evidence, not a gate
trace: HUX-BUILD-M-02-20261129
query: claim 'dopamine = pleasure'

popular claim (§7 verbatim):
  "Dopamine = pleasure; design for a dopamine hit"

verified correction (§7 verbatim):
  Berridge & Robinson: rats with up to 99% dopamine depletion still showed normal hedonic *liking* but lost *wanting*. Dopamine is incentive salience, not pleasure; RPE is a teaching signal. Measure calm/satisfaction/task success, not taps.

correction source: psychology-research/PSYCHOLOGY-FINAL-REPORT.md §7

finding ids (canon-resolved only): P10-F01, P10-F02

findings (verbatim canon fields):
  [P10-F01]
    title: Reward prediction error (RPE) / temporal-difference dopamine signal
    claim: Dopamine neurons fire more when an outcome is better than predicted, less when it is worse, and gradually shift their response from the reward itself to the earliest reliable cue that predicts it. It is a teaching signal about surprise, not a pleasure signal.
    confidence: HIGH
    confidence_note: Source caveat: foundational and heavily replicated. CAVEAT: the core single-unit evidence is from non-human primates (rats also in MeSH) — an animal model; human extrapolation is largely correlational fMRI and must not use reverse inference.
    replication_status: REPLICATED
    audit_verdict: PARTIAL
    source_confidence_label: HIGH
    last_verified: 2026-11-28
    source_provenance: {"file": "psychology-research/P10-neuroscience-of-interaction.md", "ingested_at": "2026-11-29T00:00:00Z", "line_no": 13, "table_row": 1}
    source_urls: (none)
    source_dois: 10.1126/science.275.5306.1593, 10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593
    content_hash: sha256:bc7352102e58ce42d1886f0f631214ec88d97be22396e3283fdd8c5cd3ef06b0
  [P10-F02]
    title: Incentive salience — the "wanting vs liking" distinction (explicit dopamine-myth debunk)
    claim: Dopamine is not the pleasure chemical. Rats with up to 99% dopamine depletion still showed normal hedonic "liking" reactions to sweet taste and normal learned preferences, but lost "wanting" (incentive salience). "Dopamine = pleasure" is a simplification that the primary literature rejects.
    confidence: HIGH
    confidence_note: Source caveat: foundational review. CAVEAT: the decisive causal experiments are rat lesion studies (animal model); human wanting/liking evidence is more indirect. This finding is the explicit debunk of the "dopamine = pleasure" folklore.
    replication_status: ESTABLISHED_MYTH_CORRECTION
    audit_verdict: PARTIAL
    source_confidence_label: HIGH
    last_verified: 2026-11-28
    source_provenance: {"file": "psychology-research/P10-neuroscience-of-interaction.md", "ingested_at": "2026-11-29T00:00:00Z", "line_no": 14, "table_row": 2}
    source_urls: (none)
    source_dois: 10.1016/S0165-0173(98)00019-8, 10.1016/S0165-0173(98)00019-8](https://doi.org/10.1016/S0165-0173(98)00019-8
    content_hash: sha256:eb50ff3b5de90c99f1427517354368c5bed9d549af45163ec0d82f0674d531db

source urls: (none)

stamp: NOT PROVEN — advisory evidence, not a gate
EXIT=0

$ python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --claim "NOT IN REGISTER" --format text
FAIL-INPUT: claim is not in the §7 register: NOT IN REGISTER
stamp: NOT PROVEN — advisory evidence, not a gate
EXIT=2

$ python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --id P99-F99 --format text
FAIL-INPUT: finding id is not in the §7 register: P99-F99
stamp: NOT PROVEN — advisory evidence, not a gate
EXIT=2

$ python3 "$ROOT/scripts/hux.py" challenge --root "$ROOT" --id P19-F17 --upgrade --format text
REFUSED: --upgrade is not available; no agent may promote a finding's status.
stamp: NOT PROVEN — advisory evidence, not a gate
EXIT=2
```

## 3. Verdict (implementation level only)

- Command 1 (`7±2`, JSON): exit 0; seven canon-resolved ids — `P01-F01`,
  `P01-F02`, `P08-F29`, `P09-F04`, `P09-F05`, `P15-F14`, `P15-F15` — each with
  verbatim canon fields; verbatim §7 correction; stamp present.
- Command 2 (`dopamine = pleasure`, text): exit 0; `P10-F01`, `P10-F02`;
  verbatim fields and stamp present; `replication_status` shown as canon
  records it (`REPLICATED`, `ESTABLISHED_MYTH_CORRECTION`), never upgraded.
- Commands 3–5: exit 2 with a `FAIL-INPUT`/`REFUSED` line and the stamp. No
  claim body, no id and no finding is printed on a refusal path.
- `python3 -m py_compile scripts/hux_challenge.py scripts/hux.py` → exit 0.
- `python3 -m reuse lint-file scripts/hux_challenge.py scripts/hux.py` → exit 0
  (a pre-existing `dep5` deprecation warning is emitted by the tool, not a
  finding against these files).
- A token sweep of both exit-0 outputs for `validated|certified|wow|100×|disproven|accessible`
  reported `NO FORBIDDEN TOKENS`.
- `--id P19-F17 --format json` was also exercised: exit 0; `source_urls`
  contains the verbatim Wharton PDF URL from that canon row.

This is a **NOT PROVEN** implementation result. It is not a gate pass, not a
measurement and not a user outcome.

## 4. Honest limits

- The register is parsed from §7 on each run; it is not a frozen copy. If §7 or
  the canon changes, the register moves with it. Every row is filtered through
  `h.findings_for_ids`, so an id that does not resolve in canon is dropped,
  never printed. All 24 folklore rows (88 distinct referenced ids) currently
  resolve; no id is invented.
- The §7 correction is quoted **verbatim**, Markdown emphasis included. One
  §7 correction (colour psychology) legitimately contains the phrase
  "accessible contrast"; that is source text, not an accessibility claim made
  by this tool. The forbidden-token guard is applied to generated fields and
  the popular claim, not to a verbatim source quotation.
- Some canon `evidence` entries carry a malformed DOI locator with a trailing
  Markdown link fragment (e.g. `10.1126/science.275.5306.1593](https://…`).
  These are copied verbatim from canon, not repaired or synthesised; the tool
  never constructs a URL. `source_urls` is populated only from `kind == "URL"`
  evidence; rows without one honestly report `(none)`.
- `--id` resolves through registered §7 rows only. A canon id absent from the
  register is refused, even though it exists in canon — by design.
- No network call, DOI resolution, registry lookup, clock, randomness, corpus
  write, git command, credential or human sign-off is involved anywhere.
- This packet did not run `just verify` and did not touch GATE-0/1/2 records.

## 5. Stop-condition status

- **Non-resolving id printed as real:** none — every emitted id passed
  `findings_for_ids`; `P99-F99` was refused (exit 2).
- **Field drift from canon:** none — confidence, replication, verdict, notes,
  provenance, last-verified and hashes are copied from the canon row without
  transformation; §7 claim/correction are copied from the report cell.
- **Claim beyond the §7 correction:** none — no generated field asserts a
  status, score, novelty or outcome; the only verdict is the fixed stamp.
- **Network / corpus edit / git / credential:** none used.
- **Freeze triggers:** not observed. No incident note was required.
