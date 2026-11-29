<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-CI-ADVISORY-20261129 -->

# CI / automation index — advisory only

**Status:** `NOT PROVEN — advisory index, not a certification gate`.

This file indexes the GitHub workflow and dependency-update configuration that
exists in the tree. **None of the entries below is a certification gate.** None
is enforced as a blocking merge check, none claims a verified or SLSA/Scorecard
posture, and none publishes a pass mark. Raw output and the **true** exit code
of each check are the evidence product; a green job title is not a verdict.

## 1. Index

| File | Kind | Purpose | Triggers | Permissions | Emits |
| --- | --- | --- | --- | --- | --- |
| `.github/workflows/mirror-codeberg.yml` | existing workflow | Git-level one-way mirror to Codeberg (pre-existing; not part of this task) | `push` to `main`/`gh-pages`, `workflow_dispatch` | `contents: read` | mirror push result; uses a pre-existing repository credential — out of scope for the three new files |
| `.github/workflows/evidence-gate.yml` | new, report-only | Runs `just verify` and `python3 scripts/hux.py verify`; captures stdout and each true exit code | `pull_request`, `push` to `main`, `workflow_dispatch` | `contents: read` | `evidence-gate-<run>-<attempt>` artifact (`doctor.txt`, `*.stdout`, `*.exit`) |
| `.github/workflows/security-advisory.yml` | new, advisory | Runs `scripts/hux_privacy.py` on a clean `/tmp` fixture and `scripts/hux_sbom.py` on the as-built tree | `pull_request`, `workflow_dispatch` | `contents: read` | `security-advisory-<run>-<attempt>` artifact (JSON reports, stdout, true exit codes) |
| `.github/dependabot.yml` | new, config | GitHub-native `github-actions` version updates; one bot only; native 3-day cooldown retained | platform schedule | n/a (not a workflow) | reviewable PRs, not a verdict |
| `tools/fixtures/runtime/pins.md` | new, record | Records observed local tool versions and declared adopt-time targets; enforces nothing | n/a | n/a | `NOT PROVEN` record, no lockfile created |

No branch-protection ruleset, status-check enforcement, auto-merge, second
update bot, hosted scanner account or secret was introduced by this task.

## 2. Acceptance evidence (commands run in this workspace, raw output)

### A1 — YAML parses with Python `yaml`

```
OK  .github/workflows/evidence-gate.yml  jobs=['evidence-report']  permissions={'contents': 'read'}  on_keys=['pull_request', 'push', 'workflow_dispatch']
OK  .github/workflows/security-advisory.yml  jobs=['advisory-source-scan']  permissions={'contents': 'read'}  on_keys=['pull_request', 'workflow_dispatch']
OK  .github/dependabot.yml  version=2  ecosystems=['github-actions']
ALL_YAML_OK
yaml_parse_exit=0
```

Caveat: PyYAML's YAML 1.1 loader maps the literal mapping key `on` to boolean
`True`; the validation script reads `d.get(True, d.get("on"))` and confirms the
three trigger names. This is a parser quirk, not a workflow defect.

### A2 — no credential references in the new workflow/config files

```
grep -R -nE '\$\{\{\s*secrets\.|secrets\.|token:|password:|api[_-]?key' <three new files>
grep_exit=1   # no matches
```

The pre-existing mirror workflow is deliberately excluded: it uses a
repository credential that predates this task and was not touched.

### A3 — report-only (no merge enforcement)

```
grep -R -nEi 'required|branch_protection|status_checks|enforce_admins|merge_queue|auto-merge|automerge|badge|green mark' <three new files>
grep_exit=1   # no matches
```

Both new workflows declare `permissions: contents: read` and upload their
artifact with `if: always()`, including on a failed check.

### A4 — advisory scan rehearsal (read-only, `/tmp` output only)

Commands mirror the `security-advisory.yml` steps exactly; no repository file
was written by the rehearsal.

```
privacy_exit=0
privacy_verdict= NO_HITS findings= 0 label= NOT PROVEN — advisory, not a gate
sbom_exit=0
bomFormat= CycloneDX components= 18 stamp= NOT PROVEN — advisory, not a certification
artifact_files=6
```

### A5 — credential-pattern scan of `scripts/` and `engine/` (N-09)

```
grep -R -nE 'BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{20}' scripts/ engine/ | wc -l
0
```

### A6 — observed local tool versions (read-only `just doctor`)

```
doctor: python=Python 3.12.15 bats=Bats 1.14.0 just=just 1.59.0
```

Recorded in `tools/fixtures/runtime/pins.md` as adopt-time values, not asserted
pins.

## 3. Honesty statement

- These checks prove only that the files parse, carry least-privilege blocks,
  reference no credentials, declare no enforcement, and that the two advisory
  tools ran successfully on this machine at the time of the run. They do **not**
  prove that any job has run on GitHub, that any artifact was uploaded, or that
  any claim in the corpus is true.
- A first YAML validation attempt failed on the fixture heredoc indentation in
  `security-advisory.yml`; it was corrected to `printf`-based fixture creation
  and re-validated above. The failure is recorded here rather than hidden.
- No git command, credential, corpus edit, or other agent's file was used or
  modified in producing these five additive files.
