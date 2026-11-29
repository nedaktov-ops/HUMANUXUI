<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# X-04 handoff — CycloneDX-lite licence inventory gate

> **Agent ID:** CODE AGENT X-4 (custom recipe: provenance-bookkeeper). **Recorder:** CODE AGENT X-7 (single-surface integrator;
> read-only re-run, no gate, no git, no credential).
> **Date:** 2026-11-29. **Root:** `/home/nedaktov/Desktop/HUMANUXUI`.
> **Status:** PROVEN — implementation only; not a gate pass. **Cost: 0.**
> **Report label:** NOT PROVEN — advisory evidence, not a gate.
> **Gates unchanged:** GATE-1 NOT GREEN / GATE-2 blocked (0/6).
> **SPDX-clean:** every file added or edited by this agent passes
> `python3 -m reuse lint-file <file>` with exit 0; this handoff carries the
> two-line SPDX header on its first lines. Whole-project `reuse lint` is exit 1
> for pre-existing gaps outside this work.

---

## 1. Deliverables (named files only)

- `scripts/hux_sbom.py` — offline, read-only generated inventory/allowlist with fail-closed promotion rules.
- `engine/tests/python/test_sbom.py` — twelve unittest gates.
- `evidence/component-analysis/incorporated-X4.md` — incorporation record (source URLs `https://github.com/aboutcode-org/scancode-toolkit`, `https://github.com/licensee/licensee`).
- Invocable from `hux verify` and `just verify-sbom` by X-7; the tool itself was not changed.

## 2. Acceptance commands and raw output (read-only re-run, 2026-11-29)

The blocks below are the unedited stdout/stderr of commands actually run in the
project root. No output was reconstructed or invented; the exit codes were
observed. The text report is shown as the last six lines of the real, full run.

```
$ python3 -m unittest discover -s engine/tests/python -p 'test_sbom.py'
............
----------------------------------------------------------------------
Ran 12 tests in 0.595s

OK
EXIT=0

$ python3 scripts/hux_sbom.py sbom --root /home/nedaktov/Desktop/HUMANUXUI --format text | tail -n 6
COMPONENT | name=apache/pouchdb | licence_id=Apache-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=tauri-apps/tauri | licence_id=Apache-2.0 OR MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=uswds/uswds | licence_id=CC0-1.0 | source_lane=prose | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=omnidan/redux-undo | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=jspsych/jsPsych:instrument | licence_id=CC0-1.0 | source_lane=data | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
EXIT=0

```

## 3. Honest limits

These are offline deterministic implementation checks, not human-outcome,
conformance, accessibility, energy-measurement or gate evidence. No gate was
advanced, no corpus/canon file was edited, no credential or git write was made,
and no dependency or hosted service was introduced. Approval stays with the
human owner. **GATE-1 NOT GREEN / GATE-2 blocked; NOT A VALIDITY CLAIM.**

*End of X-04-handoff.md. Report label: NOT PROVEN — advisory evidence, not a gate.*
