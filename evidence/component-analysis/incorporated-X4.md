<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# Incorporation record X-4 — provenance-bookkeeper (CycloneDX-lite licence inventory)

Date: 2026-11-29
Agent: CODE AGENT X-4 (custom recipe: provenance-bookkeeper)
Result: **NOT PROVEN — advisory, not a certification**

This record reports what was written and what the acceptance commands printed. A
licence claim without a generated inventory is an assertion; this tool generates
the inventory from the repository's own files and refuses to certify it.

## 1. Source components (mechanism studied, not code copied)

| Source URL | Role in this incorporation | What was taken |
| --- | --- | --- |
| https://github.com/aboutcode-org/scancode-toolkit | Licence detection/inventory engine | The **mechanism idea**: a licence position must be backed by a machine-generated, machine-checkable inventory with explicit identifiers and evidence, not by prose assertions. |
| https://github.com/licensee/licensee | Licence-file identification / match | The **mechanism idea**: identify the canonical licence text on disk (our `LICENSES/*.txt`) and keep the identifier allowlist separate from any ship decision. |

Both URLs are cited in the header of `scripts/hux_sbom.py` and in the generated
report's `metadata.tools` section. Neither package was installed, imported,
downloaded or invoked. No network call, no credential and no git command was
made in this task.

## 2. Superior mechanism

ScanCode Toolkit and licensee make licence posture *checkable*: an inventory is
derived from authoritative inputs, identifiers are normalised, and exceptions
are explicit records rather than footnotes. HUMANUXUI previously had a licence
inventory file and licence texts but no generated, parseable component list that
could fail closed on a forbidden promotion.

The incorporated mechanism is therefore a small, offline **inventory/allowlist
gate**:

1. read `evidence/licence-inventory.csv` (comment-prefixed, validated columns
   and field domains), `LICENSES/*.txt` (canonical texts present and non-empty)
   and `.reuse/dep5` (copyright/licence stanzas);
2. emit one CycloneDX-lite component per row with `name`, `licence_id`,
   `source_lane`, the declared SPDX status, blocked flag and ship flag;
3. keep a token allowlist of licence identifiers — `NOASSERTION` is forced for
   negative controls and source-available/fauxpen declarations (inventory rules
   R3 and R5);
4. exit `1` when a `BLOCKED` or source-available row carries `ship=yes` (R4/R5),
   exit `0` when the inventory parses cleanly, exit `2` on any input error;
5. stamp every output, JSON and text, with `NOT PROVEN — advisory, not a certification`.

No fix mode, no promotion, no cache and no write to any input file: the tool
reads ROOT only and writes solely to an explicit `--report` path supplied by the
caller.

## 3. Change — files written by this agent

| Path | Purpose |
| --- | --- |
| `scripts/hux_sbom.py` | Stdlib-only CLI: `hux sbom [--root ROOT] [--format json\|text] [--report FILE]`; the three-input parse, CycloneDX-lite report, exit codes 0/1/2. |
| `engine/tests/python/test_sbom.py` | 12 unittest cases: counts and component fields, blocked/source-available detection (exit 1), clean fixture (exit 0), stamp in text/JSON/report file, both source URLs in metadata, and five bad-input exits (2). |
| `evidence/component-analysis/incorporated-X4.md` | This record. |
| `evidence/component-analysis/incorporated-X4.md.license` | SPDX sidecar (`CC-BY-SA-4.0`) for this prose record. |

No git operation, no credential, no corpus file, no licence text, no inventory
row, no `.reuse/dep5` change and no other agent's file was touched. No gate was
advanced and no ship decision was made by this task.

## 4. Acceptance — raw output

### 4.1 Text report (exit 0)

Command: `python3 scripts/hux_sbom.py sbom --root /home/nedaktov/Desktop/HUMANUXUI --format text`

```text
[hux sbom] CycloneDX-lite component inventory (advisory)
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
[hux sbom] status: inventory parsed
[hux sbom] counts: components=18 license_texts=4 dep5_stanzas=1 violations=0
COMPONENT | name=open-webui/open-webui | licence_id=NOASSERTION | source_lane=code | spdx_status=NOASSERTION | blocked=BLOCKED | ship=no
COMPONENT | name=HabitRPG/habitica | licence_id=NOASSERTION | source_lane=code | spdx_status=NOASSERTION | blocked=BLOCKED | ship=no
COMPONENT | name=jspsych/jsPsych | licence_id=MIT | source_lane=code | spdx_status=VERIFIED | blocked=NO | ship=yes
COMPONENT | name=ggml-org/llama.cpp | licence_id=MIT | source_lane=code | spdx_status=VERIFIED | blocked=NO | ship=yes
COMPONENT | name=SurveyJS/survey-library | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=matomo-org/matomo | licence_id=GPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=plausible/analytics | licence_id=AGPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=umami-software/umami | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=formbricks/formbricks | licence_id=BSD-3-Clause | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=getodk/collect | licence_id=Apache-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=LimeSurvey/LimeSurvey | licence_id=AGPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=syncthing/syncthing | licence_id=MPL-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=nextcloud/server | licence_id=AGPL-3.0-or-later | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=apache/pouchdb | licence_id=Apache-2.0 | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=tauri-apps/tauri | licence_id=Apache-2.0 OR MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=uswds/uswds | licence_id=CC0-1.0 | source_lane=prose | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=omnidan/redux-undo | licence_id=MIT | source_lane=code | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
COMPONENT | name=jspsych/jsPsych:instrument | licence_id=CC0-1.0 | source_lane=data | spdx_status=DECLARED_UNVERIFIED | blocked=REVIEW | ship=no
[hux sbom] stamp: NOT PROVEN — advisory, not a certification
EXIT=0
```

### 4.2 JSON report with `--report` (exit 0)

Command: `python3 scripts/hux_sbom.py sbom --root /home/nedaktov/Desktop/HUMANUXUI --format json --report /tmp/opencode/x4-sbom.json > /tmp/opencode/x4-sbom-stdout.json`

```text
[hux sbom] report written: /tmp/opencode/x4-sbom.json
EXIT=0
{
  "bomFormat": "CycloneDX",
  "specVersion": "1.5-lite",
  "schema": "CycloneDX-lite advisory subset; not a certified SBOM",
  "label": "NOT PROVEN — advisory, not a certification",
  "stamp": "NOT PROVEN — advisory, not a certification",
  "status": "inventory parsed",
  "metadata": {
    "component": {
      "name": "HUMANUXUI",
      "type": "application"
    },
... (report body elided here; full file at /tmp/opencode/x4-sbom.json)
```

Verification of the written sidecar report (`python3 -c '...'`, reading only
`/tmp/opencode/x4-sbom.json`):

```text
report label: NOT PROVEN — advisory, not a certification
report counts: {'components': 18, 'license_texts': 4, 'dep5_stanzas': 1, 'violations': 0}
report tools: ['https://github.com/aboutcode-org/scancode-toolkit', 'https://github.com/licensee/licensee']
```

### 4.3 Unit tests (exit 0)

Command: `python3 -m unittest discover -s engine/tests/python -p 'test_sbom.py' -v`

```text
test_invalid_blocked_domain_exits_2 (test_sbom.SbomBadInputTest.test_invalid_blocked_domain_exits_2) ... ok
test_malformed_dep5_exits_2 (test_sbom.SbomBadInputTest.test_malformed_dep5_exits_2) ... ok
test_missing_header_column_exits_2 (test_sbom.SbomBadInputTest.test_missing_header_column_exits_2) ... ok
test_missing_root_exits_2 (test_sbom.SbomBadInputTest.test_missing_root_exits_2) ... ok
test_no_license_texts_exits_2 (test_sbom.SbomBadInputTest.test_no_license_texts_exits_2) ... ok
test_module_counts_match_cli (test_sbom.SbomCountsTest.test_module_counts_match_cli) ... ok
test_real_inventory_counts_and_component_fields (test_sbom.SbomCountsTest.test_real_inventory_counts_and_component_fields) ... ok
test_source_urls_are_cited_in_report_metadata (test_sbom.SbomStampTest.test_source_urls_are_cited_in_report_metadata) ... ok
test_stamp_in_text_json_and_report_file (test_sbom.SbomStampTest.test_stamp_in_text_json_and_report_file) ... ok
test_blocked_row_marked_ship_yes_exits_1 (test_sbom.SbomViolationTest.test_blocked_row_marked_ship_yes_exits_1) ... ok
test_clean_inventory_exits_0 (test_sbom.SbomViolationTest.test_clean_inventory_exits_0) ... ok
test_source_available_row_without_blocked_flag_exits_1 (test_sbom.SbomViolationTest.test_source_available_row_without_blocked_flag_exits_1) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.646s

OK
EXIT=0
```

The exit-1 path is proven in the sandbox fixtures of §4.3 (blocked row marked
`ship=yes`; source-available row marked `ship=yes`), not by promoting any real
row. No real inventory row was edited.

## 5. Limits of this evidence

- The inventory itself declares `CENSUS STATUS: TODO`; the generated component
  list reports **18 example rows**, not a completed census. Unsampled repos and
  tools were not re-audited here.
- Identifiers are derived from declared cells and the on-disk `LICENSES/` texts;
  no live upstream verification was performed (R2). `DECLARED_UNVERIFIED` rows
  remain review rows regardless of their identifier.
- REUSE scope: the two Python files carry inline SPDX headers; this prose record
  carries a `.license` sidecar. No existing file was re-tagged. Whether the whole
  project passes `reuse lint` was **not re-run in this task** and is not claimed.
- Result: **NOT PROVEN — advisory, not a certification**. No gate, ship decision
  or legal conclusion follows from this tool or this record.
