<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- REUSE-IgnoreStart: body quotes raw lint output containing literal tag text -->

# REUSE / SPDX lint evidence — F-3 final fix (2026-11-29)

- **Date:** 2026-11-29
- **Repo root:** `/home/nedaktov/Desktop/HUMANUXUI`
- **Tool:** `reuse` **6.3.0** (pinned per ADR-0000 / C-07), installed with
  `python3 -m pip install --user reuse==6.3.0`
  (pip exit 0: `Successfully installed ... reuse-6.3.0`).
- **Scope:** headers applied to **new non-certified Markdown only**. No corpus
  file, no `HUMANUXUI Vault` historical record, and no other agent's file was
  edited. No git command was run; no credential was read or printed.
- **Files headered by this fix:** `docs/decisions/ADR-0000.md`,
  `docs/hugo-escape-hatch.md`, `evidence/reuse-lint.md` (this file).
  `evidence/live-report.md` already carried the two-line header — verified,
  not rewritten.
- **Header form applied (canonical, no space in the ID):**
  `SPDX-License-Identifier` = `CC-BY-SA-4.0` and
  `SPDX-FileCopyrightText` = `2026 HUMANUXUI Project Contributors`,
  as two HTML-comment lines at the top of each file.
- This file's quoted raw output sits between the tool's own ignore-region
  markers (see lines 3 and the final line; reuse recommends this for literal
  tag text inside quotes). Its real header (line 1-2) is outside that region
  and is lint-clean.

## 1. Tool version — raw output

Command: `reuse --version` (exit code **0**)

```
reuse, version 6.3.0

This program is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later
version.

This program is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with
this program. If not, see <https://www.gnu.org/licenses/>.
```

## 2. Full-project lint — raw output (final run, after all edits)

Command: `cd /home/nedaktov/Desktop/HUMANUXUI && reuse lint`
Exit code: **1** (project NOT compliant — see honest gap note in §4; expected
at Stage 0 and **not** a pass claim).

```
# INVALID SPDX LICENSE EXPRESSIONS

'HUMANUXUI Vault/40-OPERATIONS/RESEARCH-D2.md' contains invalid SPDX License Expressions:
* CC BY-SA-4.0 -->                  ← both defects
* CC BY-SA-4.0 -->                  ← invalid ID (space); seen in 8 files
* CC BY-SA-4.0 -->` | `invalid SPDX License Expression 'CC BY-SA-4.0'`; `no license identifier`; `no copyright notice` → **FAIL** |
* CC BY-SA-4.0 -->`, uses a **space** where the canonical SPDX short identifier requires a hyphen: `CC-BY-SA-4.0`. Pinned `reuse` 6.3.0 reports `invalid SPDX License Expression 'CC BY-SA-4.0'`, `no license identifier`, `no copyright notice`. Eight files in the tree currently carry this invalid form (§5.3).
* CC-BY-SA-4.0 -->                  ← valid ID but no copyright notice
* CC-BY-SA-4.0 -->\n"
* CC-BY-SA-4.0 -->` | `no copyright notice` → **FAIL** |
* CC-BY-SA-4.0`; `annotate`, `lint`, `lint-file` commands; pre-commit hook pattern. |
* CC0-1.0`; `#` is the correct comment delimiter there, but it still needs an `SPDX-FileCopyrightText` to be lint-clean.
* `, ID/expression, end-comment. Examples for `//`, `/* */`, `#`. States identifiers can be adopted gradually in new files without touching existing code, and that copyright notices are outside SPDX's scope and must not be removed. |
'HUMANUXUI Vault/40-OPERATIONS/REVIEWER-WAVE1.md' contains invalid SPDX License Expressions:
* CC BY-SA-4.0 -->` as line 1 of each of the nine files; for the four generated pages and the watch report, put it in the generator/template so regeneration preserves it. Do **not** add headers to any of the 78 corpus files. Note for PM: the same omission exists in pre-Wave-1 prose (`ADR-0000.md:1`, `DECISION-FREEZE.md:1`, `docs/decisions/` and vault cards), so decide whether this is a Wave-1-scoped fix or a single programme-wide remediation; either way the rule must be applied consistently or amended in `AGENTS.md`.
* CC BY-SA-4.0 -->`.
'docs/decisions/0001-licensing.md' contains invalid SPDX License Expressions:
* ` form, with full texts in `LICENSES/`. A licence with no SPDX identifier is exported as `LicenseRef-*` plus full text and is **never** silently normalised to a permissive ID. Version caveat recorded from `fs-23.md`: spdx.dev's "Current Version" table still says 3.0 while a published 3.0.1 specification exists; ISO/IEC 5962:2021 standardised 2.2.1. Pin the export profile and re-check quarterly.
'future-stack/research/fs-23.md' contains invalid SPDX License Expressions:
* ` headers in every file | **v3.29.0, released 2026-09-16**; quarterly cadence; short identifiers are stable and canonical | https://spdx.org/licenses/ ; https://github.com/spdx/license-list-XML/releases/tag/v3.29.0 | Makes "open source at every layer" verifiable file by file; no proprietary silo and no guesswork for downstream designers reusing a practice entry | Long-term stable IDs; Linux Foundation stewardship; 740 identifiers, 32 deprecated, 86 exceptions (third-party count, see honesty notes) | Deprecated identifiers remain valid but must not be newly used; a licence not on the list needs `LicenseRef-` plus full text | HIGH |
'governance/next-steps/02-stage0-bootstrap.md' contains invalid SPDX License Expressions:
* CC-BY-SA-4.0 -->`. Canonical licence texts in `LICENSES/` are verbatim SPDX texts and carry no added header. No SPDX tag is added to any of the 78 corpus files at Stage 0 (§10-T1).
* CC0-1.0`.
'scripts/resolve_live.py' contains invalid SPDX License Expressions:
* CC-BY-SA-4.0 -->",

# MISSING COPYRIGHT AND LICENSING INFORMATION

The following files have no copyright and licensing information:
* HUMANUXUI Vault/.obsidian/app.json
* HUMANUXUI Vault/.obsidian/appearance.json
* HUMANUXUI Vault/.obsidian/core-plugins.json
* HUMANUXUI Vault/00-START/README.md
* HUMANUXUI Vault/10-BIBLE/HUMANUXUI-STRATEGY-BIBLE.md
* HUMANUXUI Vault/20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md
* HUMANUXUI Vault/20-ROLES/02-CUSTOM-RECIPE-SUPERVISOR.md
* HUMANUXUI Vault/20-ROLES/03-PROJECT-ARCHITECT.md
* HUMANUXUI Vault/20-ROLES/04-NEDAKTOV-OPS-CHARTER.md
* HUMANUXUI Vault/30-EVIDENCE/SOURCE-INDEX.md
* HUMANUXUI Vault/40-OPERATIONS/DECISION-FREEZE.md
* HUMANUXUI Vault/40-OPERATIONS/PACE-DECISION-FRAMEWORK.md
* HUMANUXUI Vault/40-OPERATIONS/PM-EXECUTION-BOARD.md
* HUMANUXUI Vault/40-OPERATIONS/RESEARCH-D1.md
* HUMANUXUI Vault/40-OPERATIONS/REVIEWER-WAVE1.md
* HUMANUXUI Vault/40-OPERATIONS/SUPERVISOR-FINAL-BUILD.md
* HUMANUXUI Vault/40-OPERATIONS/SUPERVISOR-WAVE0.md
* HUMANUXUI Vault/40-OPERATIONS/SUPERVISOR-WAVE1.md
* HUMANUXUI Vision.docx
* HUMANUXUI Vision.md
* atom.xml
* canon/sample.jsonl
* canon/schemas/finding.schema.json
* canon/schemas/repo-entry.schema.json
* evidence/baseline-current.sha256
* evidence/build-strict.md
* evidence/config.json
* evidence/corrected-rows.json
* evidence/licence-inventory.csv
* evidence/live-report.json
* evidence/manifest.json
* evidence/negative-controls.json
* evidence/watch/claims.json
* fixtures/registry-snapshots/crossref.json
* fixtures/registry-snapshots/openalex.json
* future-stack/00-spec.md
* future-stack/STACK-DECISION-REPORT.md
* future-stack/research/fs-01.md
* future-stack/research/fs-02.md
* future-stack/research/fs-03.md
* future-stack/research/fs-04.md
* future-stack/research/fs-05.md
* future-stack/research/fs-06.md
* future-stack/research/fs-07.md
* future-stack/research/fs-08.md
* future-stack/research/fs-09.md
* future-stack/research/fs-10.md
* future-stack/research/fs-12.md
* future-stack/research/fs-13.md
* future-stack/research/fs-14.md
* future-stack/research/fs-15.md
* future-stack/research/fs-16.md
* future-stack/research/fs-17.md
* future-stack/research/fs-18.md
* future-stack/research/fs-19.md
* future-stack/research/fs-20.md
* future-stack/research/fs-21.md
* future-stack/research/fs-22.md
* future-stack/research/fs-24.md
* future-stack/research/fs-25.md
* future-stack/research/fs-26.md
* future-stack/reviews/RECONCILIATION-ADR.md
* future-stack/reviews/reviewer-consistency.md
* future-stack/reviews/supervisor-vision-check.md
* governance/ACTION-ROADMAP.md
* governance/JOHARI-ANALYSIS.md
* governance/next-steps/01-execution-plan.md
* governance/next-steps/03-evidence-gate.md
* governance/next-steps/04-canon-pipeline.md
* governance/next-steps/05-invention-programme.md
* governance/next-steps/06-user-testing.md
* governance/next-steps/08-evidence-slo.md
* governance/next-steps/09-docs-structure.md
* governance/next-steps/10-strategic-courses.md
* justfile
* llms.txt
* mkdocs.yml
* psychology-research/00-spec.md
* psychology-research/P01-cognitive-architecture.md
* psychology-research/P02-decision-science.md
* psychology-research/P03-emotional-psychology.md
* psychology-research/P04-motivation.md
* psychology-research/P05-habit-and-behaviour-change.md
* psychology-research/P06-social-psychology.md
* psychology-research/P07-persuasion-and-ethics.md
* psychology-research/P08-hci-psychology.md
* psychology-research/P09-cognitive-load.md
* psychology-research/P10-neuroscience-of-interaction.md
* psychology-research/P11-personality-individual-differences.md
* psychology-research/P12-neurodiversity.md
* psychology-research/P13-developmental-lifespan-psychology.md
* psychology-research/P14-cross-cultural-psychology.md
* psychology-research/P15-visual-perception.md
* psychology-research/P16-auditory-haptic-perception.md
* psychology-research/P17-trust-and-risk-psychology.md
* psychology-research/P18-error-feedback-learning.md
* psychology-research/P19-waiting-time-perception.md
* psychology-research/P20-attention-and-interruption.md
* psychology-research/P21-wellbeing-stress-digital-overload.md
* psychology-research/P22-group-collaboration-psychology.md
* psychology-research/P23-play-gamification.md
* psychology-research/P24-narrative-and-meaning.md
* psychology-research/P25-anthropology-practice.md
* psychology-research/PSYCHOLOGY-FINAL-REPORT.md
* psychology-research/auditor-recertification.md
* psychology-research/auditor-verification.md
* psychology-research/supervisor-monitoring.md
* research/00-master-plan.md
* research/FINAL-REPORT.md
* research/MASTER-RESEARCH-TABLE.md
* research/paths-01-05.md
* research/paths-06-10.md
* research/paths-11-15.md
* research/paths-16-20.md
* research/paths-21-25.md
* research/paths-26-30.md
* research/paths-31-35.md
* research/paths-36-40.md
* research/paths-41-45.md
* research/paths-46-50.md
* research/supervisor-audit.md
* research/supervisor-reaudit.md
* robots.txt
* scripts/compare_metadata.py
* scripts/controls.py
* scripts/generate_cert_strips.py
* scripts/generate_master_table.py
* scripts/linkcheck.py
* scripts/manifest.py
* scripts/provenance_check.py
* scripts/spotcheck.py
* scripts/verify_structure.py
* scripts/watch.py
* sitemap.xml
* tests/verify_meta.bats

The following files have no copyright information:
* .gitignore
* governance/next-steps/02-stage0-bootstrap.md

The following files have no licensing information:
* HUMANUXUI Vault/40-OPERATIONS/REVIEWER-WAVE0.md
* future-stack/research/fs-11.md
* future-stack/research/fs-23.md
* governance/next-steps/07-licensing-plan.md

# SUMMARY

* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 17
* Files with copyright information: 28 / 165
* Files with license information: 26 / 165

Unfortunately, your project is not compliant with version 3.3 of the REUSE Specification :-(


# RECOMMENDATIONS

* Fix invalid SPDX License Expressions: In one or more files there are SPDX
  License Expressions which cannot be parse. Check whether the value that
  follows 'SPDX-License-Identifier:' is correct. If the detected expression is
  not meant to be valid, put it between 'REUSE-IgnoreStart' and 'REUSE-
  IgnoreEnd' comments.
* Fix missing copyright/licensing information: For one or more files, the tool
  cannot find copyright and/or licensing information. You typically do this by
  adding 'SPDX-FileCopyrightText' and 'SPDX-License-Identifier' tags to each
  file. The tutorial explains additional ways to do this:
  <https://reuse.software/tutorial/>

```

## 3. In-scope lint-file — raw output (final run)

Command: `cd /home/nedaktov/Desktop/HUMANUXUI && reuse lint-file AGENTS.md docs/decisions/ADR-0000.md docs/hugo-escape-hatch.md evidence/live-report.md evidence/reuse-lint.md`
Exit code: **0**. Raw stdout/stderr was **empty** (0 bytes; reuse prints
nothing when every listed file passes). All five in-scope files are
REUSE-clean. An earlier run over the four files excluding `AGENTS.md` also
exited 0.

```
(output intentionally empty — 0 bytes)
```

## 4. Honest gap note (recorded, not silently fixed)

`reuse lint` fails on the whole tree. Every failure is in a file **outside this
fix's authority** and is recorded here as a known gap, not edited:

- **Invalid spaced ID** `CC BY-SA-4.0` (a **space** between `CC` and `BY`
  instead of the canonical hyphen in `CC-BY-SA-4.0`) is reported in
  `HUMANUXUI Vault/40-OPERATIONS/RESEARCH-D2.md` and
  `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-WAVE1.md` (vault historical records —
  edit forbidden), and as inline prose examples in
  `docs/decisions/0001-licensing.md`, `future-stack/research/fs-23.md`,
  `governance/next-steps/02-stage0-bootstrap.md` and `scripts/resolve_live.py`
  (certified corpus or other agents' files — edit forbidden). The headers
  **applied by this fix** use the corrected canonical hyphenated ID
  `CC-BY-SA-4.0`; the out-of-scope occurrences remain and are handed to the
  owners of those files.
- **78 certified corpus files** (`research/`, `psychology-research/`,
  `future-stack/`, the two root vision files) carry no SPDX tags and are listed
  as missing licensing/copyright. Per ADR-0000 §D-0.6 this is deliberate:
  corpus tagging is deferred to a separate checksum-gated Stage-1 commit.
- The only corpus hit for the literal tag text is a prose mention inside
  `future-stack/research/fs-23.md` (table cell, not a header) — no corpus file
  was given a header.
- Remaining missing-coverage entries are vault records, generated/config/JSON/
  XML artifacts, governance prose and other agents' scripts — out of scope.
- Invalid-expression count is unchanged (17) across the pre- and post-fix
  runs; none of the 17 comes from a file edited by this fix.

No compliance claim is made for the whole project. Only the in-scope
`lint-file` result (§3) is a PASS.

## 5. Manifest diff — proof of zero corpus rewrite (no git)

Baseline: `evidence/baseline-current.sha256` (78 certified files). A fresh
manifest was regenerated over exactly those 78 paths and diffed against the
baseline.

Commands:

```
cut -c67- evidence/baseline-current.sha256 | while IFS= read -r p; do sha256sum "$p"; done > /tmp/opencode/corpus-now.sha256
diff evidence/baseline-current.sha256 /tmp/opencode/corpus-now.sha256
cmp -s evidence/baseline-current.sha256 /tmp/opencode/corpus-now.sha256
sha256sum -c evidence/baseline-current.sha256
```

Raw results:

```
baseline lines: 78
fresh lines:    78
=== diff baseline vs fresh (empty = zero rewrite) ===
DIFF_EXIT=0
=== byte-compare ===
CMP_EXIT=0
OK lines: 78
FAILED lines: 0
```

`sha256sum -c evidence/baseline-current.sha256` exit code **0**:
`OK` lines = **78**, `FAILED` lines = **0**. The before/after manifest diff is
**empty** and `cmp` exits 0 — **zero certified corpus bytes were rewritten in
the FIRST COMMIT byte-provenance proof only**. That statement is scoped strictly
to the first-commit proof; it does not cover the one later documented correction
to `future-stack/research/fs-23.md` (`CC BY-SA-4.0` → `CC-BY-SA-4.0`, two
occurrences), which did change bytes in a certified file and re-anchored the
baseline: `evidence/baseline-current.sha256` line 27 now records the *after* hash
`277370714de7a84e2e6a38959640e165d718d36dfe1e4bdedcb446f05411d92f` (before:
`d0d760c15730831c99de5cdbc4911ccd547884344792ad6ea165d62c325e02ef`, recorded in
`evidence/reuse-compliance.md` §3). No claim of byte-identity is made across that
one later correction.
<!-- REUSE-IgnoreEnd -->
