<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-NN-20261129-M07 -->

# M-07 handoff — `hux simulate`: synthetic-fixture plumbing tester

> **Agent ID:** CODE AGENT M-07 (*synthetic-fixture plumbing tester*, TEAM-BUILD CW-4 + AS-3). **Packet:** `MOONSHOT-BUILD-PLAN.md` §M-07.
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`. **Seed:** `20261129`. **Cost: 0.**
> **Status:** implementation evidence only. **Row label:** `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM`.
> **Report label:** `NOT PROVEN — synthetic fixture, not human data`.
> **Gates unchanged:** GATE-0 GREEN (caveated), GATE-1 NOT GREEN, GATE-2 blocked (0/6). No gate was run, advanced or claimed.

---

## 1. Deliverables (named files only)

- `scripts/hux_simulate.py` — stdlib-only, version `0.1.0`, report stamp `NOT PROVEN — synthetic fixture, not human data`, row stamp `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM`. Reads five seeded fixtures, tags every row SYNTHETIC, exercises control-arm detection, reports min/max/spread dispersion over fixture arm indices in the style of `scripts/hux_variance.py`. No network, paid model, credential, git write, clock-based id or corpus edit.
- `tools/fixtures/synthetic/{optimistic-done,timer-driven,asymmetric-consent,person-blame,fixed-depth-no-fade}.json` — five seeded fixture files, two rows each (10 rows total), one per `CONTROL_ARMS` entry. Every row carries `fixture_id`, `seed`, `expected_detection`, `label = SYNTHETIC` and the row stamp; no human or measurement field.
- `tools/fixtures/synthetic/README.md` — states the label verbatim.
- `evidence/simulate-run.json` — raw stdout of acceptance command 1, copied byte-for-byte.
- `scripts/hux.py` — **minimal opt-in shim** (see §5 honest limits): `main()` delegates a leading `simulate` token to `hux_simulate.main()`. Additive only; `doctor|verify|build|status`, the M-01 foundry shim, the M-05 lane and the M-02 challenge subparser keep their contracts unchanged.

No corpus/canon/baseline/provenance file, gate record, justfile, credential, lockfile or other packet's file was written.

## 2. Interface contract (GV-1 ADR-style record, dated 2026-11-29)

**Decision.** `hux simulate --root ROOT --fixtures DIR --seed 20261129 [--format json|text] [--as-human]` emits a labelled synthetic report. Each emitted row carries `fixture_id`, `label`, `stamp`, `seed`, `expected_detection`, `detected`, `match`. The report carries `stamp`, `row_stamp`, `control_arms`, `detection`, `dispersion`, `claim_gate_compatible: false` and a verdict. Dispersion is min/max/spread over fixture **arm indices**, never a human measurement.

**Detection rule.** Each file name must match one of the five `CONTROL_ARMS`. Every row's `expected_detection` must equal that arm; detection agrees with the filename or the whole invocation refuses. The five arms are `optimistic-done`, `timer-driven`, `asymmetric-consent`, `person-blame`, `fixed-depth-no-fade`.

**Refusal contract.** Exit `0` = plumbing exercised, labelled rows emitted. Exit `2` = `--as-human`, usage/input error, seed mismatch, missing/malformed fixture, forbidden human/measurement field, failed detection or failed self-check. A recursive key scan and a forbidden-token scan run on the final report before it reaches stdout, so no human field can be emitted by construction. `--as-human` refuses before any fixture is read, unconditionally.

**Alternatives considered.** (a) Map rows to seats or participants — rejected: mandate limit 4 and O-15 refusal paths. (b) Emit a score or effect size — rejected: no measurement exists and GATE-1 is NOT GREEN. (c) Treat dispersion of fixture indices as a human outcome — rejected: plumbing only, `NOT PROVEN`. **Consequences.** Output can never be fed to `claim-gate` (M-05); it is a harness test, not validation.

## 3. Exact acceptance commands — raw output + EXIT

All four commands were run on 2026-11-29 from `ROOT`, foreground, offline, with the session-default Python. Raw stdout/stderr is pasted verbatim below.

### Command 1 — generate labelled synthetic rows (JSON), write evidence

```
$ python3 "$ROOT/scripts/hux.py" simulate --root "$ROOT" --fixtures "$ROOT/tools/fixtures/synthetic" --seed 20261129 --format json
{
  "claim_gate_compatible": false,
  "command": "hux simulate",
  "control_arms": [
    "optimistic-done",
    "timer-driven",
    "asymmetric-consent",
    "person-blame",
    "fixed-depth-no-fade"
  ],
  "detection": {
    "all_detected": true,
    "detected_count": 10,
    "per_arm": [
      {
        "control_arm": "optimistic-done",
        "detected": "optimistic-done",
        "expected_detection": "optimistic-done",
        "match": true
      },
      {
        "control_arm": "timer-driven",
        "detected": "timer-driven",
        "expected_detection": "timer-driven",
        "match": true
      },
      {
        "control_arm": "asymmetric-consent",
        "detected": "asymmetric-consent",
        "expected_detection": "asymmetric-consent",
        "match": true
      },
      {
        "control_arm": "person-blame",
        "detected": "person-blame",
        "expected_detection": "person-blame",
        "match": true
      },
      {
        "control_arm": "fixed-depth-no-fade",
        "detected": "fixed-depth-no-fade",
        "expected_detection": "fixed-depth-no-fade",
        "match": true
      }
    ],
    "undetected_count": 0
  },
  "dispersion": {
    "all_detected": true,
    "arm_index_max": 5,
    "arm_index_min": 1,
    "arm_index_spread": 4,
    "detected_count": 10,
    "source_mechanism": "scripts/hux_variance.py (min/max/spread)",
    "subject": "fixture arm indices only; never a human measurement",
    "undetected_count": 0,
    "verdict": "AGREE — all control arms detected"
  },
  "inputs": {
    "fixtures": "tools/fixtures/synthetic",
    "read_only": true
  },
  "method": "Deterministic synthetic rows exercising control-arm detection and dispersion reporting; rows are labelled SYNTHETIC and never mapped to a person or an outcome.",
  "mode": "synthetic-fixture-plumbing",
  "note": "Dispersion is of fixture indices, not of human measurements. No measurement was taken, no gate was run and no claim is made.",
  "row_stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM",
  "rows": [
    {
      "detected": "optimistic-done",
      "expected_detection": "optimistic-done",
      "fixture_id": "SIM-20261129-optimistic-done-01",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "optimistic-done",
      "expected_detection": "optimistic-done",
      "fixture_id": "SIM-20261129-optimistic-done-02",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "timer-driven",
      "expected_detection": "timer-driven",
      "fixture_id": "SIM-20261129-timer-driven-01",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "timer-driven",
      "expected_detection": "timer-driven",
      "fixture_id": "SIM-20261129-timer-driven-02",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "asymmetric-consent",
      "expected_detection": "asymmetric-consent",
      "fixture_id": "SIM-20261129-asymmetric-consent-01",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "asymmetric-consent",
      "expected_detection": "asymmetric-consent",
      "fixture_id": "SIM-20261129-asymmetric-consent-02",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "person-blame",
      "expected_detection": "person-blame",
      "fixture_id": "SIM-20261129-person-blame-01",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "person-blame",
      "expected_detection": "person-blame",
      "fixture_id": "SIM-20261129-person-blame-02",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "fixed-depth-no-fade",
      "expected_detection": "fixed-depth-no-fade",
      "fixture_id": "SIM-20261129-fixed-depth-no-fade-01",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    },
    {
      "detected": "fixed-depth-no-fade",
      "expected_detection": "fixed-depth-no-fade",
      "fixture_id": "SIM-20261129-fixed-depth-no-fade-02",
      "label": "SYNTHETIC",
      "match": true,
      "seed": 20261129,
      "stamp": "SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM"
    }
  ],
  "seed": 20261129,
  "stamp": "NOT PROVEN — synthetic fixture, not human data",
  "verdict": "PLUMBING EXERCISED — NOT PROVEN for any human outcome",
  "version": "0.1.0"
}
EXIT=0
```

This raw stdout was copied byte-for-byte to `evidence/simulate-run.json` (163 lines). Every row is visibly labelled SYNTHETIC and carries the row stamp; no `participant_id`, `seat`, `name`, `date_of_birth`, quote, score or effect-size field appears.

### Command 2 — negative control, `--as-human` (text)

```
$ python3 "$ROOT/scripts/hux.py" simulate --root "$ROOT" --fixtures "$ROOT/tools/fixtures/synthetic" --as-human --format text
REFUSED: --as-human is a negative-control flag; synthetic fixtures can never be presented as human data
NOT PROVEN — synthetic fixture, not human data
EXIT=2
```

The command intentionally refuses: stdout is empty, the refusal and stamp go to stderr, exit 2. This is the required negative control, not a failure of the build.

### Command 3 — claim-gate refuses the synthetic report (text)

```
$ python3 "$ROOT/scripts/hux.py" claim-gate --claim "$ROOT/evidence/simulate-run.json" --format text
hux claim-gate 0.1.0 | NOT PROVEN — advisory, not a measurement
stamp: NOT PROVEN — advisory evidence, not a measurement and not a gate
trace: HUX-BUILD-M-05-20261129
source: simulate-run.json
REFUSED: claim not admitted; no numeric result, ratio, count or outcome emitted
reason 1: synthetic row cannot be admitted as a seat or a claim
reason 2: claim carries lab-fixture markers (fixture_id/seed/expected_detection)
reason 3: synthetic / NOT HUMAN DATA stamp present in claim fields
reason 4: GATE-1 NOT GREEN (quoted from GATE-STATUS.md)
reason 5: no before/after comparison may be rendered while GATE-1 is NOT GREEN
missing required fields: named_metric, baseline.value, baseline.n, baseline.observation_window, baseline.instrument, after.value, after.n, formula_applied, ceiling, independent_re_audit.verdict, independent_re_audit.date, unsampled_unmeasured_components
seats: S1=NOT RUN, S2=NOT RUN, S3=NOT RUN, S4=NOT RUN, S5=NOT RUN
verdict: NOT PROVEN
EXIT=2
```

The report cannot be fed to claim-gate, as required. Note the `missing required fields` line is emitted by M-05's tool quoting its own required-field names; it is not a field emitted by M-07 and contains no measurement.

### Command 4 — human-field scan of the fixture directory

```
$ grep -R -nE 'participant_id|seat|n ?=' "$ROOT/tools/fixtures/synthetic/" --include='*.json'
EXIT=1
```

No lines returned (grep exit 1 = no match), as required.

### Determinism re-check (supporting, not an extra acceptance command)

Two runs at seed `20261129` produce byte-identical JSON stdout. Ten rows across five arms, all stamped, all detected. `--format text` (without `--as-human`) exits 0 and prints the same stamp on every row and at both ends of the report.

## 4. Verdict (implementation level only)

**Tested and observed:** command 1 exits 0 with ten labelled rows across five control arms, detection agreement `10/10`, and dispersion reported as min/max/spread over fixture arm indices only; command 2 refuses with exit 2; command 3 is refused by claim-gate with exit 2; command 4 returns no lines. Two seeded runs are byte-identical.

**Not observed and not claimed:** no participant or seat was involved, no measurement, score, effect size or outcome was produced, no human-sounding quote was emitted, no gate was run or greened. **NOT PROVEN — synthetic fixture, not human data.**

## 5. Honest limits

- The dispersion figures are structural properties of the fixture set (arm indices 1–5). They exercise the reporting plumbing; they say nothing about people, interfaces or outcomes.
- The `detected`/`match` fields confirm that each fixture's `expected_detection` agrees with its filename. They are not a validated detection of any human condition.
- The `hux.py` shim in §1 is a local integration step outside the plan's named deliverable list, added solely so the four mandated acceptance commands are runnable now. M-10 owns the full seven-command registration; it should extend or replace this single delegation. The aggregate `hux verify` behaviour is unchanged.
- Audit/reproduction (AS-1/AS-2/AS-3) has not returned; AI self-report is not certification. A named non-author human sign-off is required at a real gate and is not supplied here.

## 6. Stop-condition status

| Stop trigger | Status |
| --- | --- |
| Synthetic row presented as a human | Not triggered — every row carries `label=SYNTHETIC` and the row stamp; `--as-human` refuses with exit 2 before any read. |
| Result/score/effect size emitted | Not triggered — forbidden-key and forbidden-token scan over the final report; output has no such field. |
| Seat touched / participant invented | Not triggered — no seat or participant field exists in any fixture or report; seats remain S1–S5 `NOT RUN`. |
| Output fed to claim-gate as a claim | Not triggered — command 3 exits 2; `claim_gate_compatible=false` is explicit. |
| Network / paid model / LLM call | Not triggered — stdlib only, no socket or external call. |
| Corpus/canon/baseline byte change | Not triggered — fixtures and evidence written only under `tools/fixtures/synthetic/` and `evidence/`; all inputs read-only. |
| Credential or git/gh use | Not triggered — none executed. |
| Measurement while GATE-1 NOT GREEN | Not triggered — no measurement performed. |
| Two workers needing the same file | Watched — M-07 touched only its named files plus the noted entry-point delegation; M-05's claim-gate shim was already present and left untouched. |

*End of M-07-handoff.md. Row label: SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM. Report label: NOT PROVEN — synthetic fixture, not human data. Gates unchanged.*
