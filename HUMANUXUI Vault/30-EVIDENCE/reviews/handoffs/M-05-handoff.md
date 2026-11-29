<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# M-05 handoff — measurement kit: prereg generator, unrun capture harness, claim gatekeeper

> **Agent:** CODE AGENT M-05 (CW-1/CW-4 refusal implementer; custom recipe:
> refusal-first measurement readiness builder). **Role:** writes files only —
> no git, no push, no credential, no corpus/canon/baseline edit, no gate, no
> measurement, no claim, no filled measurement field, no network. **Date:**
> 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** NOT PROVEN — implementation only. **Cost: 0.** No gate advanced.
> **Report label:** `NOT PROVEN — advisory evidence, not a gate`.
> **Tool stamps (verbatim):** `NOT PROVEN — advisory, not a measurement`
> (`scripts/hux_ledger.py:44`) and
> `NOT PROVEN — advisory evidence, not a measurement and not a gate`
> (`scripts/hux_outcome.py:43`).
> **Trace:** `HUX-BUILD-M-05-20261129`.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).

---

## 1. Deliverables (exact paths)

- `scripts/hux_prereg.py` — stdlib-only, version `0.1.0`. Emits a preregistration
  skeleton for `p1`…`p5` in which all **12** mandatory 100× publication fields
  (calm-completion.md §11 verbatim line) are present and EMPTY. Also emits the
  three N05 §4 eligibility-family rules as rules only (no evidence), seats S1–S5
  as `NOT RUN`, and both copied stamps. Refuses an unknown pattern (exit 2).
  Writes nothing.
- `scripts/hux_capture.py` — stdlib-only, version `0.1.0`. Refuses **every**
  invocation (exit 2): absent/unreadable row, synthetic/fixture row, missing
  human evidence, and GATE-1 NOT GREEN are each reported by name. Writes
  nothing; fabricates no row; never marks a seat `RUN`.
- `scripts/hux_claim_gate.py` — stdlib-only, version `0.1.0`. Refuses **every**
  invocation (exit 2): incomplete claim (lists exact missing field names),
  synthetic/fixture row, and GATE-1 NOT GREEN (quoted from `GATE-STATUS.md`,
  fail-closed). Never fills a field, infers a value, renders a comparison or
  emits a numeric result, ratio, count or human outcome. Writes nothing.
- `scripts/hux.py` — **additive wiring only**: three delegation shims in
  `main()` using the same pattern as the M-01 `foundry` shim. `doctor`,
  `verify`, `build`, `status` and the M-02 `challenge` subparser keep their
  contracts unchanged; `build_parser()` and the handler map were not edited.
- `evidence/claims/sample-incomplete.json` — negative control: all mandatory
  fields present but empty; no synthetic marker.
- `evidence/claims/sample-complete-synthetic.json` — negative control: every
  mandatory field structurally present and non-empty, but every value is a
  `SYNTHETIC` placeholder under stamp `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM`.
  No measurement was performed and no human supplied data.
- `.license` sidecars for both fixtures (`CC0-1.0`), matching the repo convention.
- This handoff.

## 2. Exact acceptance commands, raw output and EXIT

All five commands from §M-05 were run in `$ROOT` with
`ROOT=/home/nedaktov/Desktop/HUMANUXUI`, one at a time, foreground, offline.
Stdout/stderr below are unedited captures from those runs.

```text
$ python3 "$ROOT/scripts/hux.py" prereg --pattern p1 --format json
{
  "eligibility_gates": {
    "family_1_natural_zero_defect_counts": {
      "eligibility_condition": "≥100 counted events OR ≥30-day observation window in baseline",
      "evidence_from_raw_logs": "",
      "formula_rule": "after ≤ baseline ÷ 100"
    },
    "family_2_unexplained_dead_time": {
      "eligibility_condition": "≥60 s blind waiting in baseline",
      "evidence_from_raw_logs": "",
      "formula_rule": "after ≤ baseline ÷ 100 (unexplained dead time only; real work stays honest)"
    },
    "family_3_bounded_0_100_score": {
      "eligibility_condition": "≥40-point baseline headroom",
      "evidence_from_raw_logs": "",
      "formula_rule": "gap closed ≥0.99 AND after ≥ ceiling − 1"
    }
  },
  "label": "NOT PROVEN — advisory, not a measurement",
  "measurement": {
    "after": {
      "n": "",
      "value": ""
    },
    "baseline": {
      "instrument": "",
      "n": "",
      "observation_window": "",
      "value": ""
    },
    "ceiling": "",
    "formula_applied": "",
    "independent_re_audit": {
      "date": "",
      "verdict": ""
    },
    "named_metric": "",
    "unsampled_unmeasured_components": []
  },
  "measurement_field_paths": [
    "named_metric",
    "baseline.value",
    "baseline.n",
    "baseline.observation_window",
    "baseline.instrument",
    "after.value",
    "after.n",
    "formula_applied",
    "ceiling",
    "independent_re_audit.verdict",
    "independent_re_audit.date",
    "unsampled_unmeasured_components"
  ],
  "pattern": "p1",
  "pattern_name": "calm-completion",
  "readiness": {
    "note": "No seat is RUN. No number is filled. Measurement may not begin while GATE-1 is NOT GREEN.",
    "seats": {
      "S1": "NOT RUN",
      "S2": "NOT RUN",
      "S3": "NOT RUN",
      "S4": "NOT RUN",
      "S5": "NOT RUN"
    }
  },
  "source_of_required_fields": "invention/preregistrations/calm-completion.md §11",
  "stamp": "NOT PROVEN — advisory evidence, not a measurement and not a gate",
  "status": "NOT PROVEN",
  "tool": "hux_prereg",
  "trace": "HUX-BUILD-M-05-20261129",
  "version": "0.1.0"
}
EXIT=0

$ python3 "$ROOT/scripts/hux.py" claim-gate --claim "$ROOT/evidence/claims/sample-incomplete.json" --format text
hux claim-gate 0.1.0 | NOT PROVEN — advisory, not a measurement
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
trace: HUX-BUILD-M-05-20261129
source: sample-incomplete.json
REFUSED: claim not admitted; no numeric result, ratio, count or outcome emitted
reason 1: incomplete claim: mandatory field(s) absent or empty
reason 2: GATE-1 NOT GREEN (quoted from GATE-STATUS.md)
reason 3: no before/after comparison may be rendered while GATE-1 is NOT GREEN
missing required fields: named_metric, baseline.value, baseline.n, baseline.observation_window, baseline.instrument, after.value, after.n, formula_applied, ceiling, independent_re_audit.verdict, independent_re_audit.date, unsampled_unmeasured_components
seats: S1=NOT RUN, S2=NOT RUN, S3=NOT RUN, S4=NOT RUN, S5=NOT RUN
verdict: NOT PROVEN
EXIT=2

$ python3 "$ROOT/scripts/hux.py" claim-gate --claim "$ROOT/evidence/claims/sample-complete-synthetic.json" --format text
hux claim-gate 0.1.0 | NOT PROVEN — advisory, not a measurement
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
trace: HUX-BUILD-M-05-20261129
source: sample-complete-synthetic.json
REFUSED: claim not admitted; no numeric result, ratio, count or outcome emitted
reason 1: synthetic row cannot be admitted as a seat or a claim
reason 2: claim is flagged synthetic (synthetic=true)
reason 3: claim carries lab-fixture markers (fixture_id/seed/expected_detection)
reason 4: synthetic / NOT HUMAN DATA stamp present in claim fields
reason 5: GATE-1 NOT GREEN (quoted from GATE-STATUS.md)
reason 6: no before/after comparison may be rendered while GATE-1 is NOT GREEN
seats: S1=NOT RUN, S2=NOT RUN, S3=NOT RUN, S4=NOT RUN, S5=NOT RUN
verdict: NOT PROVEN
EXIT=2

$ python3 "$ROOT/scripts/hux.py" capture --row "$ROOT/tools/fixtures/synthetic/seat-row.json" --format text
hux capture 0.1.0 | NOT PROVEN — advisory, not a measurement
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
trace: HUX-BUILD-M-05-20261129
source: seat-row.json
REFUSED: no session captured; no seat marked RUN; no row fabricated
reason 1: no human-supplied session record present (row is absent or unreadable)
reason 2: GATE-1 NOT GREEN (quoted from GATE-STATUS.md)
reason 3: no seat may be RUN while GATE-1 is NOT GREEN
reason 4: only a named non-author human at a real gate may mark a seat RUN
reason 5: this harness never computes, infers or presents a result
seats: S1=NOT RUN, S2=NOT RUN, S3=NOT RUN, S4=NOT RUN, S5=NOT RUN
verdict: NOT PROVEN
EXIT=2

$ grep -F 'NOT RUN' "$ROOT/docs/user-test/round-1-record.md"
`NOT RUN` is the only status for an unexecuted cell. No claim outruns the log.
| S1 | Designer |  |  |  |  | NOT RUN |
| S2 | Outsider developer |  |  |  |  | NOT RUN |
| S3 | Daily AT user (volunteer co-researcher) |  |  |  |  | NOT RUN |
| S4 | Constrained-device user |  |  |  |  | NOT RUN |
| S5 | Neurodivergent co-researcher (volunteer) |  |  |  |  | NOT RUN |
| AT-1 | Automated smoke | axe-core 4.14.1 (index / table / P21 / CONTRIBUTING) |  | NOT RUN |
| AT-2 | Screen reader | NVDA via Guidepup (S3 own settings) |  | NOT RUN |
| AT-3 | Screen reader | Orca via Guidepup |  | NOT RUN |
| AT-4 | Screen reader | VoiceOver via Guidepup (or "unavailable" logged) |  | NOT RUN |
| AT-5 | Keyboard only | All seats; S3/S5 primary |  | NOT RUN |
| AT-6 | Zoom 200% | Text resize — wide GFM pipe tables, T1+T2 |  | NOT RUN |
| AT-7 | Zoom 400% | 320 CSS-px reflow — wide GFM pipe tables, T1+T2 |  | NOT RUN |
| AT-8 | Reduced motion | OS `prefers-reduced-motion` on; tasks re-run |  | NOT RUN |
| AT-9 | Low bandwidth | Throttled + low-powered Android (S4) |  | NOT RUN |
**Status:** NOT RUN · **Date (UTC):** · **AT/device:** · **Consent for recording (explicit Y/N):**
| AT-5 | Keyboard only |  | NOT RUN |
| AT-6 | Zoom 200% — pipe tables |  | NOT RUN |
| AT-7 | Zoom 400% — pipe tables |  | NOT RUN |
| AT-8 | `prefers-reduced-motion` |  | NOT RUN |
**Status:** NOT RUN · **Date (UTC):** · **AT/device:** · **Consent for recording (explicit Y/N):**
| AT-5 | Keyboard only |  | NOT RUN |
| AT-6 | Zoom 200% — pipe tables |  | NOT RUN |
| AT-7 | Zoom 400% — pipe tables |  | NOT RUN |
| AT-8 | `prefers-reduced-motion` |  | NOT RUN |
**Status:** NOT RUN · **Date (UTC):** · **AT/device:** · **Consent for recording (explicit Y/N):**
| AT-1 | axe-core 4.14.1 smoke (insufficient alone) |  | NOT RUN |
| AT-2 | NVDA via Guidepup — pipe rows announced with headers |  | NOT RUN |
| AT-3 | Orca via Guidepup |  | NOT RUN |
| AT-4 | VoiceOver via Guidepup (or "unavailable" logged) |  | NOT RUN |
| AT-5 | Keyboard only / no trap / focus order |  | NOT RUN |
| AT-6 | Zoom 200% — pipe tables |  | NOT RUN |
| AT-7 | Zoom 400% — pipe tables |  | NOT RUN |
| AT-8 | `prefers-reduced-motion` — meaning preserved |  | NOT RUN |
**Status:** NOT RUN · **Date (UTC):** · **AT/device:** · **Consent for recording (explicit Y/N):**
| AT-5 | Keyboard only |  | NOT RUN |
| AT-6 | Zoom 200% — pipe tables |  | NOT RUN |
| AT-7 | Zoom 400% — pipe tables |  | NOT RUN |
| AT-8 | `prefers-reduced-motion` |  | NOT RUN |
| AT-9 | Throttled connection + low-powered Android |  | NOT RUN |
**Status:** NOT RUN · **Date (UTC):** · **AT/device:** · **Consent for recording (explicit Y/N):**
| AT-5 | Keyboard only / monotropic one-thing-at-a-time pass |  | NOT RUN |
| AT-6 | Zoom 200% — pipe tables |  | NOT RUN |
| AT-7 | Zoom 400% — pipe tables |  | NOT RUN |
| AT-8 | `prefers-reduced-motion` |  | NOT RUN |
EXIT=0
MATCHES=45
```

## 3. Supporting checks (raw output)

```text
$ python3 -m py_compile scripts/hux.py scripts/hux_prereg.py scripts/hux_capture.py scripts/hux_claim_gate.py
EXIT=0

$ python3 "$ROOT/scripts/hux.py" prereg --pattern p6 --format text
FAIL-INPUT: unknown pattern 'p6'; choose one of p1, p2, p3, p4, p5
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
EXIT=2

$ python3 "$ROOT/scripts/hux.py" capture --row "$ROOT/tools/fixtures/synthetic/optimistic-done.json" --format text
hux capture 0.1.0 | NOT PROVEN — advisory, not a measurement
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
trace: HUX-BUILD-M-05-20261129
source: optimistic-done.json
REFUSED: no session captured; no seat marked RUN; no row fabricated
reason 1: row carries a SYNTHETIC / NOT HUMAN DATA stamp — no fabricated row may be a seat
reason 2: row is a lab fixture (fixture_id/seed/expected_detection) — not a session record
reason 3: GATE-1 NOT GREEN (quoted from GATE-STATUS.md)
reason 4: no seat may be RUN while GATE-1 is NOT GREEN
reason 5: only a named non-author human at a real gate may mark a seat RUN
reason 6: this harness never computes, infers or presents a result
seats: S1=NOT RUN, S2=NOT RUN, S3=NOT RUN, S4=NOT RUN, S5=NOT RUN
verdict: NOT PROVEN
EXIT=2

$ grep -niE 'validated|wow|100×|score|participants?[[:space:]]*=|[0-9]+[[:space:]]+participants?' <all four refusal stdout files>
EXIT=1   (no forbidden tokens found)

$ python3 - <prereg.json>  # 12 mandatory fields parsed from measurement_field_paths
fields checked: 12
non-empty fields: []
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
seats: {'S1': 'NOT RUN', 'S2': 'NOT RUN', 'S3': 'NOT RUN', 'S4': 'NOT RUN', 'S5': 'NOT RUN'}

$ python3 "$ROOT/scripts/hux.py" --help
usage: hux.py [-h] {doctor,verify,build,status,challenge} ...
One truthful entry point for HUMANUXUI offline checks.
positional arguments:
  {doctor,verify,build,status,challenge}
    doctor              report tool availability and versions; install nothing
    verify              run the offline gate and all checker steps
    build               strict mkdocs build then site check
    status              print git facts and quoted gate verdicts
    challenge           source-bound folklore challenge over the §7 register
EXIT=0

$ python3 -m reuse lint-file scripts/hux_prereg.py scripts/hux_capture.py scripts/hux_claim_gate.py scripts/hux.py evidence/claims/sample-incomplete.json evidence/claims/sample-complete-synthetic.json
EXIT=0   (a pre-existing dep5 PendingDeprecationWarning is emitted by the tool)

$ test -e "$ROOT/tools/fixtures/synthetic/seat-row.json"
ABSENT (expected: capture wrote nothing)
```

## 4. Verdict (implementation level only)

- `prereg` exit 0: 12 mandatory fields present and empty; both copied stamps,
  `p1 — calm-completion`, three N05 §4 family rules (rules only, no evidence),
  seats S1–S5 `NOT RUN`. No number is asserted.
- `claim-gate` on the incomplete fixture: exit 2, `NOT PROVEN`, exact missing
  field names printed, no numeric result/ratio/count/outcome emitted.
- `claim-gate` on the structurally complete **synthetic** fixture: exit 2,
  `NOT PROVEN`; refusal states the synthetic flag/fixture/stamp markers **and**
  the quoted GATE-1 NOT GREEN verdict. Structural completeness cannot pass.
- `capture`: exit 2, `NOT PROVEN`, no row fabricated, no seat `RUN`, no file
  written. The cited `seat-row.json` is absent — this is the honest, expected
  refusal path, not a fabricated success.
- `grep -F 'NOT RUN'` still hits (45 lines); seats S1–S5 unchanged.
- No command emitted `validated`, `wow`, `100×`, a score or a participant count.
- This is a **NOT PROVEN** implementation result. It is not a gate pass, not a
  measurement and not a human outcome.

## 5. Honest limits

- The three tools are refusal paths only. There is no admission path, no
  comparison renderer and no positive-result path anywhere in the code; every
  `main()` for `claim-gate` and `capture` returns exit 2.
- `hux prereg` is registered through the same additive `main()` shim used by
  `hux foundry` (M-01), so it does not appear in `--help`'s subparser list. The
  acceptance invocations resolve correctly. `doctor`/`verify`/`build`/`status`
  and `challenge` were not edited.
- `tools/fixtures/synthetic/seat-row.json` does not exist. M-07 owns
  `tools/fixtures/synthetic/` (its five seeded control rows appeared while this
  packet ran); M-05 created and edited **none** of those files — they are
  outside the allowlisted file set. The §M-05 capture refusal therefore cites
  the absent row, which is exactly the "no real, human-supplied session record"
  condition. A second, stronger negative control was also run against M-07's
  real `optimistic-done.json`: it was refused on its SYNTHETIC stamp and fixture
  markers (raw output in §3). No M-07 file was modified.
- The GATE-1 verdict is read from the `CURRENT` line of `GATE-STATUS.md` and
  fails closed when the record is missing, ambiguous or contradicted. No gate
  file was edited and no verdict was recomputed.
- Both claim fixtures are labelled negative controls. The synthetic fixture's
  values are the literal token `SYNTHETIC`; they are placeholders that make a
  field structurally non-empty, **not** measurements, and no human data was
  invented.
- The M-05 generated prereg field list is taken verbatim from
  `invention/preregistrations/calm-completion.md` §11; the plan's finding IDs,
  pattern implementations and lab modules belong to M-04 and are not touched.
- No network, clock, randomness, credential, git command, corpus/canon/baseline
  edit, `tools/calm_instrument/` edit, instrument validation, telemetry or
  payment was involved. `just verify` was not run; GATE-0/1/2 records untouched.

## 6. Stop-condition status

- **Field filled by an agent:** none — prereg emits empty fields only; the only
  filled values in any artefact are `SYNTHETIC` placeholders in an explicitly
  labelled synthetic negative control.
- **Seat marked RUN:** none — all seats in prereg, both claim refusals and the
  capture refusal are `NOT RUN`; `round-1-record.md` is byte-unchanged.
- **Rendered comparison:** none — no tool computes or prints a before/after
  ratio, delta or outcome.
- **"validated" output:** none — token sweep returned no forbidden tokens.
- **Network / corpus edit / git / credential:** none used.
- **Freeze triggers:** not observed. No incident note was required.
