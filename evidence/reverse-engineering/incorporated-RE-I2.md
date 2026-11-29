<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# RE-I2 — evidence-shape engineer: incorporation record (advisory only)

**Source URL:** https://github.com/guidepup/guidepup

**Date:** 2026-11-29. **Agent:** CODE AGENT RE-I2, custom recipe *evidence-shape
engineer* — "a real-AT session without a structured transcript is a story,
not evidence."

**Status:** `NOT PROVEN — advisory, not a measurement, not an AT session, not a
gate, not a conformance or accessibility claim`. **Cost: 0.** No assistive
technology was installed or executed, no participant or session was invented,
no measurement was taken, no network call was made, no git operation ran, no
credential was read, no corpus/canon file was edited, no other agent's file was
touched, and no claim is issued. The only execution reported below is a
stdlib unittest run and a CLI run against synthetic `/tmp` fixtures.

## 1. Source component and superior mechanism

Guidepup (source URL above) is an open-source Node library that drives real
screen readers — NVDA on Windows, VoiceOver on macOS, Orca on Linux — through
their actual speech output. The superior mechanism adopted here is **the
inspectable output shape, not the driver**: a claimed session is evidence only
if it arrives as a structured, verbatim transcript with named role seats and
independent confirmation. A narrative such as "we tested with a screen reader
and it worked" has no fields to check and is therefore refused.

This record describes the mechanism from the project's own local scaffold
`tools/real_at_protocol/guidepup-runbook.md` §1/§5 ("Capture speech output as a
verbatim transcript"; "Verbatim speech-output transcript is the evidence
artifact") and `tools/real_at_protocol/protocol.md` §2/§8 (seats S1–S5 by role,
never by name; two-reviewer confirmation, one independent of the author).
The upstream repository URL is cited as required; **no upstream page was
fetched in this session**, so no upstream quote or API claim is made here.

What is deliberately **not** adopted: the npm package, any driver, any real AT
execution, any participant record, any hosted service, any score, and any
"validated with AT" or "WCAG AA achieved" badge. The tool is a shape gate for a
future, real, consented transcript — never the transcript itself.

## 2. Change — exact files

- `scripts/at_transcript.py` (new, stdlib only; source URL in module header):
  `hux at-transcript --file <json> [--report <file>]`. The standalone module
  accepts the `at-transcript` token so a coordinator can dispatch it from
  `scripts/hux.py`; **`scripts/hux.py` was not edited** (another agent's file),
  so no claim is made that the token is already wired into the parent CLI.
  The fixed closed schema is exactly ten top-level keys:

  | Field | Rule |
  | --- | --- |
  | `session_id` | opaque uppercase token, 3–64 chars; no name or email |
  | `seat` | role code `S1`..`S5` only — never a person name |
  | `tool` | one of `NVDA`, `VoiceOver`, `Orca` |
  | `version` | exactly `"1.0"` (no dates or drifting labels) |
  | `task_id` | one of `T1`, `T2`, `T3` |
  | `spoken_phrases` | non-empty array of non-empty verbatim strings |
  | `navigation_steps` | non-empty array of non-empty strings |
  | `result` | closed object: `unaided_completion` (bool), `sighted_help_needed` (bool), `verdict` (`CONFIRMED` / `NEEDS WORK`) |
  | `reviewer` | ≥2 closed objects: `reviewer_id` (`R1`..`R99` role label), `independent_of_author` (bool), `verdict`; ≥1 independent reviewer required |
  | `measurement_status` | literal `NO MEASUREMENT — NOT PROVEN` |

  Any missing or extra key fails (closed schema). A recursive scan refuses
  name/identity-shaped keys (`name`, `participant_name`, `author`, `email`,
  …), email-shaped values, and ISO date / clock values anywhere — so
  timestamps-as-evidence and invented names cannot pass. Fewer than two
  reviewer confirmations, a blank/unknown verdict, or no reviewer independent
  of the author fails as "missing reviewer confirmation"; self-certification
  is refused. Duplicate JSON keys fail closed. Input is symlink-refused;
  `--report` writes a deterministic claim-free sidecar (`claim=none`,
  `gate=false`, `at_execution=false`, `measurement=none`, `network=false`).
  Imports are limited to `argparse`, `json`, `re`, `sys`, `pathlib`.
  Exit codes: **0** shape-valid, **1** shape-invalid, **2** input error.
- `engine/tests/python/test_at_transcript.py` (new, unittest): valid fixture;
  missing-field failure; fabricated-name rejection (person in `seat`,
  `participant_name` extra key, person in `reviewer_id`); timestamp-as-evidence
  rejection; reviewer-confirmation cases (none / one / no independent / blank
  verdict); allowlist and literal enforcement; bad-input exit 2 (missing file,
  malformed JSON, duplicate keys, bad report path, missing `--file`); both CLI
  forms agree. All writes use `tempfile.mkdtemp(prefix="hux-at-test-",
  dir="/tmp/opencode")` and are removed in `tearDown`.
- `evidence/reverse-engineering/incorporated-RE-I2.md` (this file). SPDX
  provenance is carried by inline headers in all three new files; no `.license`
  sidecars were added (matching `scripts/hux.py`, `scripts/hux_outcome.py` and
  the existing `engine/tests/python/` tests).

## 3. Acceptance — commands and raw output

Unittest, run from the project root (raw output, unmodified):

```
$ python3 -m unittest discover -s engine/tests/python -p 'test_at_transcript.py' -v
test_allowlists_and_literal_enforced (test_at_transcript.AtTranscriptAcceptance.test_allowlists_and_literal_enforced) ... ok
test_bad_input_exits_two (test_at_transcript.AtTranscriptAcceptance.test_bad_input_exits_two) ... ok
test_cli_token_and_bare_form_agree (test_at_transcript.AtTranscriptAcceptance.test_cli_token_and_bare_form_agree) ... ok
test_fabricated_name_rejected (test_at_transcript.AtTranscriptAcceptance.test_fabricated_name_rejected) ... ok
test_missing_field_fails (test_at_transcript.AtTranscriptAcceptance.test_missing_field_fails) ... ok
test_reviewer_confirmation_required (test_at_transcript.AtTranscriptAcceptance.test_reviewer_confirmation_required) ... ok
test_timestamp_as_evidence_rejected (test_at_transcript.AtTranscriptAcceptance.test_timestamp_as_evidence_rejected) ... ok
test_valid_fixture_passes_and_writes_report (test_at_transcript.AtTranscriptAcceptance.test_valid_fixture_passes_and_writes_report) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.016s

OK
```

CLI on a synthetic **valid** `/tmp/opencode/hux-at-valid.json` fixture:

```
$ python3 scripts/at_transcript.py at-transcript --file /tmp/opencode/hux-at-valid.json --report /tmp/opencode/hux-at-valid-report.json
[hux at-transcript] NO MEASUREMENT — NOT PROVEN
[hux at-transcript] file=/tmp/opencode/hux-at-valid.json phrases=2 steps=2 reviewers=2 independent=1
[hux at-transcript] VERDICT: VALID (shape only); NOT PROVEN — transcript-shape validation, not AT evidence and not a gate
NO MEASUREMENT — NOT PROVEN
EXIT=0
```

CLI on a synthetic **invalid** `/tmp/opencode/hux-at-invalid.json` fixture
(person in `seat`, clock in a spoken phrase, one non-independent reviewer with
a blank verdict, extra `recorded_at`, altered literal):

```
$ python3 scripts/at_transcript.py at-transcript --file /tmp/opencode/hux-at-invalid.json --report /tmp/opencode/hux-at-invalid-report.json
[hux at-transcript] INVALID: $: unexpected field(s) recorded_at (closed schema)
[hux at-transcript] INVALID: $.spoken_phrases[0]: timestamp-as-evidence is refused
[hux at-transcript] INVALID: $.recorded_at: forbidden field (invented name or timestamp-as-evidence)
[hux at-transcript] INVALID: seat: must be a role code S1..S5, never a person name
[hux at-transcript] INVALID: reviewer: fewer than two confirmations; two-reviewer rule fails
[hux at-transcript] INVALID: reviewer[0].verdict: missing confirmation (CONFIRMED / NEEDS WORK)
[hux at-transcript] INVALID: reviewer: no reviewer is independent of the author; self-certification refused
[hux at-transcript] INVALID: measurement_status: must be exactly 'NO MEASUREMENT — NOT PROVEN'
[hux at-transcript] VERDICT: INVALID (8 error(s)); no claim; NOT PROVEN — transcript-shape validation, not AT evidence and not a gate
[hux at-transcript] NO MEASUREMENT — NOT PROVEN
[hux at-transcript] file=/tmp/opencode/hux-at-invalid.json phrases=1 steps=1 reviewers=1 independent=0
NO MEASUREMENT — NOT PROVEN
EXIT=1
```

**Sidecar** written by the valid run (verbatim,
`/tmp/opencode/hux-at-valid-report.json`):

```json
{
  "advisory": true,
  "at_execution": false,
  "cache": false,
  "claim": "none",
  "command": "hux at-transcript",
  "counts": {
    "independent_reviewers": 1,
    "navigation_steps": 2,
    "reviewers": 2,
    "spoken_phrases": 2
  },
  "credentials": false,
  "error_count": 0,
  "errors": [],
  "file": "/tmp/opencode/hux-at-valid.json",
  "gate": false,
  "label": "NO MEASUREMENT — NOT PROVEN",
  "measurement": "none",
  "network": false,
  "note": "Shape validation of a claimed transcript only; no assistive technology was run and no measurement or conformance is implied.",
  "source_component": "guidepup/guidepup (URL in module header and evidence/reverse-engineering/incorporated-RE-I2.md)",
  "stamp": "NOT PROVEN — transcript-shape validation, not AT evidence and not a gate",
  "tool": "at_transcript",
  "valid": true,
  "version": "1.0"
}
```

The invalid run's sidecar carries the same claim-free keys with
`valid: false` and an eight-entry `errors` list. The `/tmp` fixtures were
synthetic test data, not a session record; they remain outside the project
tree and are not evidence of any AT use.

## 4. Limit of this evidence

- A shape-valid transcript proves only that ten fields matched a fixed schema.
  It does **not** prove the session happened, that a named seat took part,
  that speech was actually captured, that reviewers were real people, or that
  any site is accessible. No reviewer signature, consent record or verbatim
  permission was checked — those belong to a future real protocol run.
- The `seat`, `reviewer_id` and `result` values in the fixtures are invented
  test tokens by construction; they are explicitly *not* participants or
  outcomes, and no result was measured.
- `hux at-transcript` is not wired into `scripts/hux.py` by this change. The
  standalone module accepts the token, but parent-CLI integration is for a
  coordinator to route; no dispatch claim is made.
- No gate (`just verify`, GATE-1/GATE-2) was run or advanced here; the tool
  itself is stamped `gate=false`, and this note changes no gate record.

**NO MEASUREMENT — NOT PROVEN. Cost: 0.** No transcript, no participant, no
result, no badge.
