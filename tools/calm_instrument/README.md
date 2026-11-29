<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

> **UNVALIDATED PROTOTYPE — NOT A CLAIM** · **NOT PROVEN.**
> Every output of `calm_instrument.py` is stamped `UNVALIDATED — NOT A CLAIM`.
> No psychometric validity is claimed. This is a project-defined proxy, not a
> validated calm scale.

**Cost: 0. Trade-off: a fixed, documented arithmetic formula is reproducible but carries no empirical weight calibration. No remuneration offered. No credential touched. No measurement run.**

# calm_instrument — deterministic 0–100 calm-composite scorer

An original Python 3 **standard-library-only** CLI that maps operator-supplied
numbers onto a 0–100 composite. It reads one local JSON file you supply, or runs
a self-test on embedded synthetic sentinels. **It collects no data, opens no
network connection, installs no package and ships no participant data file.**
Observed Python during construction: 3.12.15 (reported, not asserted).

## Sources this implements (read, not edited)

| Source | Section | What is taken |
| --- | --- | --- |
| `invention/preregistrations/calm-completion.md` (P1) | **§4 / §5** | "calm composite (PANAS-NA plus 'I felt rushed', normalised 0–100)" as a **project-defined proxy**; ceiling 100; 7-pt resolution ≈14.3 points; PANAS-NA mean resolution 0.1 unit. |
| `governance/next-steps/05-invention-programme.md` (N05) | **§5.1** | Calm = PANAS-NA + two 7-pt situation items ("I felt rushed", "I knew what was happening"); **no validated dedicated calm instrument exists** — label a proxy, never a validated scale. |
| `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` | **§9 A1** (play A, item 1) | Define success in human terms: use SWLS (`P21` f21), PANAS (`P21` f22), PERMA-Profiler as a *profile* (`P21` f23); ban engagement KPIs as primary success metrics. PANAS-NA is the affect input; PA/PERMA are **not** collapsed here. |
| `invention/briefs/G1-aesthetics.md` | **§4 / §5 / §8** | Calm as a 7-pt PANAS-NA-style proxy; instrument licences/attributions recorded before any claim. |
| `invention/briefs/G2-joy.md` | **§4 / §5 / §8** | PANAS-NA + "felt pushed to continue" item; PANAS/PERMA terms checked; attributions recorded. |
| `LICENCE-NOTE.md` (this directory) | §2–§4 | Attribution, non-validated status and the licence lane. |

## Formula (version 0.1.0 — fixed before any run)

Inputs from the operator's JSON file:

- `panas_na`: exactly 10 integers in `[1, 5]` — **PANAS-NA-style numeric
  ratings with project-authored prompts; no PANAS item text is copied or
  stored.**
- `felt_rushed`: integer in `[1, 7]` (7-pt situation item, reversed).
- `knew_what_was_happening`: integer in `[1, 7]` (7-pt situation item,
  reversed, per N05 §5.1).
- `case_id`: optional string, echoed only.

Let `S = sum(panas_na)` (so `S ∈ [10, 50]`). Then:

```
C_na     = (50 - S) / 40 * 100
C_rushed = (7 - felt_rushed) * (100 / 7)
C_knew   = (7 - knew_what_was_happening) * (100 / 7)

composite = 0.50*C_na + 0.30*C_rushed + 0.20*C_knew
            rounded HALF_UP to 0.1, then clamped to [0, 100]
```

The three weights sum to 1.00. They are **project-defined bookkeeping
choices, not empirically derived coefficients**; the composite is a proxy.

### Ceiling and resolution table (from P1 §5)

| Quantity | Ceiling | Resolution as administered | Effect on composite |
| --- | --- | --- | --- |
| Calm composite | 100 | 0.1 (rounded output) | — |
| 7-pt situation item (`felt_rushed`, `knew_what_was_happening`) | 100 (composite ceiling) | **1 category ≈ 14.3 points** (`100/7`) | `100/7 × 0.30` or `× 0.20` |
| PANAS-NA sum / mean | 50 / 5 | **mean 0.1 unit** = sum step 1.0 on the 10–50 range | `1.0 × 100/40 × 0.50 = 2.5` points |

A 7-pt item alone cannot span the full 0–100 range (`6 × 100/7 ≈ 85.7`);
that limited resolution is a documented limitation of the proxy, not a defect
to be smoothed over. The code and this table implement the same arithmetic —
`_na_calm_subscore`, `_situation_subscore` and `score_record` in
`calm_instrument.py` are the single source of truth.

## Usage

```bash
# Wiring check only — reads no file, uses embedded SYNTHETIC sentinels:
python3 tools/calm_instrument/calm_instrument.py --self-test

# Score one operator-supplied file (the only way to get a --score result):
python3 tools/calm_instrument/calm_instrument.py --score /tmp/my-input.json
```

Example `/tmp/my-input.json` (synthetic, supplied by the operator — **not
shipped and not a participant record**):

```json
{"case_id": "SYNTHETIC-EXAMPLE", "panas_na": [2,2,3,2,3,2,2,3,2,2],
 "felt_rushed": 2, "knew_what_was_happening": 6}
```

- `--score` with no file, a missing path, a directory, a file inside the
  instrument directory, invalid JSON or a schema violation **exits non-zero**.
- Neither mode, or both modes together, also exits non-zero.
- Only stdlib modules are imported: `argparse`, `json`, `sys`, `decimal`,
  `pathlib`. No `socket`, no `urllib`, no subprocess, no third-party package.

## What the output means — and does not mean

- A number in `[0, 100]` is an **arithmetic transformation of input numbers**.
  Higher is defined here as "calmer" by construction of the reversal.
- It is **not** a score on a validated instrument, **not** a clinical or
  diagnostic value, **not** comparable to published PANAS norms, and **not**
  evidence for any hypothesis or gate.
- The `--self-test` values are expected outputs of the formula on hand-written
  vectors; they prove wiring, **not** validity. They are stamped
  `SYNTHETIC SENTINEL ONLY — NOT A MEASUREMENT — NOT PROVEN`.
- No participant data file exists anywhere under `tools/calm_instrument/`.
  Any scoring is done on a file the operator supplies at run time; this tool
  neither stores nor transmits it.
- GATE-1 **NOT GREEN** (0/5 sessions; axe-core NOT PROVEN). GATE-2 **blocked
  (0/6)**. Under construction exception (f), no measurement may be attempted
  or presented while GATE-1 is not green.
