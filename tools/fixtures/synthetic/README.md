<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-BUILD-M-NN-20261129-M07 -->

# Synthetic fixtures — SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM

> **Every row in this directory is labelled `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM`.**
> These files are deterministic test plumbing for `scripts/hux_simulate.py` (M-07).
> They are **not** observations of people, **not** a study, **not** a result and
> **not** evidence for any human outcome. **NOT PROVEN — synthetic fixture, not human data.**

## What is here

Five seeded fixture files, one per negative-control arm drawn from `CONTROL_ARMS`
(`engine/js/index.js`, mirrored in `scripts/hux_foundry.py`):

| File | Control arm |
| --- | --- |
| `optimistic-done.json` | `optimistic-done` |
| `timer-driven.json` | `timer-driven` |
| `asymmetric-consent.json` | `asymmetric-consent` |
| `person-blame.json` | `person-blame` |
| `fixed-depth-no-fade.json` | `fixed-depth-no-fade` |

Seed: `20261129`. Each row carries `fixture_id`, `seed`, `expected_detection`,
`label = SYNTHETIC` and the `SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM` stamp.

## What this tests

`hux simulate` reads these files, confirms every row is visibly labelled
SYNTHETIC, detects the expected control arm per file, and reports min/max/spread
dispersion over fixture **arm indices** in the style of `scripts/hux_variance.py`.
That dispersion is a property of the fixture set, never a human measurement.

## What this never does

- No `participant_id`, `seat`, `name`, `date_of_birth`, free-text quote, score,
  effect size or human measurement is present or emitted.
- No row is mapped to a person, a seat or an outcome.
- `--as-human` is a negative-control flag that always refuses (exit 2).
- Output is `NOT PROVEN` for any human outcome and cannot be fed to `claim-gate` (M-05).
- No network, no paid model, no corpus/canon edit, no credential, no git write.

## Label

`SYNTHETIC — NOT HUMAN DATA — NOT A CLAIM` (row level);
`NOT PROVEN — synthetic fixture, not human data` (report level).
