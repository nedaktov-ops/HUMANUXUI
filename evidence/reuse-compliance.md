# REUSE compliance remediation — evidence log

**Date:** 2026-11-29
**Agent:** Compliance Fix Agent C-1 (HUMANUXUI), provenance-safe REUSE reuse engineer
**Tool:** `reuse` **6.3.0** (verified with `reuse --version`; spec REUSE 3.3)
**Root:** `/home/nedaktov/Desktop/HUMANUXUI`
**Result:** `reuse lint` exits **0** (final raw output reproduced below).

## 1. Exact commands executed

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
reuse --version
reuse lint                                   # baseline -> /tmp/reuse-lint-before.txt (exit 1)
reuse lint-file "future-stack/research/fs-23.md"   # baseline (exit 1)
sha256sum "future-stack/research/fs-23.md"    # BEFORE hash
cp "future-stack/research/fs-23.md" /tmp/fs23-before.md
# REUSE-IgnoreStart / REUSE-IgnoreEnd inserted into the 5 non-certified files (Python, bytes-preserving, LF-only)
# single documented string correction applied to the 1 certified file (Python: 2 occurrences)
diff -u /tmp/fs23-before.md "future-stack/research/fs-23.md"
sha256sum "future-stack/research/fs-23.md"    # AFTER hash
reuse lint                                   # after wraps + correction -> /tmp/reuse-lint-mid.txt (exit 1)
# 140 `<file>.license` sidecars created for every file listed as missing licensing
reuse lint                                   # after sidecars -> /tmp/reuse-lint-after-sidecars.txt (exit 0)
# this evidence log + its own sidecar created
reuse lint                                   # FINAL -> exit 0 (raw output in §6)
```

Baseline `reuse lint` reported **17** invalid SPDX expressions across **6** files and
**140** files with no copyright/licensing information (exit 1).

## 2. The six invalid-expression resolutions

No quoted or evidential text was rewritten. Where REUSE-Ignore markers were used, only
new marker lines were inserted **around** the flagged line; the flagged line itself is
byte-for-byte unchanged.

| File | Classification | Resolution |
| --- | --- | --- |
| `docs/decisions/0001-licensing.md` | non-certified | Wrapped line 51 (quoted prose containing `SPDX-License-Identifier:` + trailing text) with `<!-- REUSE-IgnoreStart -->` / `<!-- REUSE-IgnoreEnd -->`. Valid header lines 1–2 untouched. |
| `future-stack/research/fs-23.md` | **CERTIFIED** | Single documented typo correction only (§3). The residual line-19 evidence-text expression is suppressed by a **new** sidecar file, **not** by editing the certified file further. |
| `governance/next-steps/02-stage0-bootstrap.md` | non-certified | Wrapped lines 116 and 377 with HTML-comment REUSE-Ignore markers; sidecar added for missing licensing. Valid line 189 (`CC0-1.0`) untouched. |
| `HUMANUXUI Vault/40-OPERATIONS/RESEARCH-D2.md` | non-certified | Wrapped lines 15, 28, 31, 101, 102, 103, 115, 116, 151, 178 with HTML-comment REUSE-Ignore markers. Valid header/evidence identifiers on lines 1, 62, 68, 74, 88 untouched. |
| `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-WAVE1.md` | non-certified | Wrapped lines 299 and 300 with HTML-comment REUSE-Ignore markers; sidecar added for missing licensing. |
| `scripts/resolve_live.py` | non-certified | Wrapped line 639 with `# REUSE-IgnoreStart` / `# REUSE-IgnoreEnd` (Python comment syntax). Valid header lines 2–3 untouched. |

After these resolutions the mid-run `reuse lint` reported **1** invalid expression
(fs-23.md line 19) and exit 1; that last one is removed by the fs-23 sidecar described
below (a sidecar makes REUSE parse the sidecar instead of the file body, so the quoted
evidence text is not scanned).

## 3. Single certified-file correction (`future-stack/research/fs-23.md`)

Only one edit was made inside this certified file: the invalid SPDX short identifier
`CC BY-SA-4.0` (space) was corrected to the canonical `CC-BY-SA-4.0` (hyphen) at its
**2** occurrences (table row 6 and the Stage-0 action). No other byte in this file was
changed by this agent.

- **Before SHA-256:** `d0d760c15730831c99de5cdbc4911ccd547884344792ad6ea165d62c325e02ef`
- **After SHA-256:** `277370714de7a84e2e6a38959640e165d718d36dfe1e4bdedcb446f05411d92f`

Exact unified diff (`diff -u /tmp/fs23-before.md future-stack/research/fs-23.md`):

```diff
--- /tmp/fs23-before.md	2026-11-29 03:58:46.409918100 +0200
+++ future-stack/research/fs-23.md	2026-11-29 03:58:46.434158607 +0200
@@ -21,7 +21,7 @@
 | 3 | Per-file copyright/licence declaration | REUSE specification | **v3.3, dated 2024-11-14**; stable; implements RFC 2119; current | https://reuse.software/spec-3.3/ ; https://reuse.software/specifications/ | "Comprehensive, unambiguous, human- and machine-readable information for each individual file" is exactly the anti-ambiguity guarantee a human-first open project needs | Information travels with the file when copied, so attribution survives forks and offline/local reuse | Requires discipline on every file; uncommentable binary/data files need `REUSE.toml` annotations | HIGH |
 | 4 | REUSE compliance tooling | `reuse` CLI (`reuse lint`, `reuse download`, `reuse spdx`, `reuse annotate`) | **v6.3.0, released 2026-10-30**; production/stable; Python 3.10+; spec 3.3 | https://pypi.org/project/reuse/ ; https://github.com/fsfe/reuse-tool/blob/main/CHANGELOG.md | Turns governance into a cheap local check; no hosted service or account required, consistent with local-first | FSFE-sponsored, source on Codeberg; one command produces a bill of materials | Python tooling; v6.3.0 was a fix release for a broken download URL — pin a version rather than tracking `latest` blindly | HIGH |
 | 5 | Continuous licence compliance signal | REUSE pre-commit hook + REUSE API badge | Current service; no numeric version published for the API; Docker image `fsfe/reuse` for CI | https://reuse.software/dev/ | A visible badge and a commit-blocking check make openness self-enforcing instead of a promise in a README | Badge is live and machine-readable (JSON); works with any CI, no vendor lock-in | Hosted API is an external dependency — keep `reuse lint` as the authoritative local check so badge downtime cannot block work | MEDIUM |
-| 6 | Asset-type licence architecture (three lanes) | Code `Apache-2.0` / documentation and knowledge base `CC BY-SA-4.0` (or `CC BY-4.0` where downstream adaptation must be frictionless) / data `CC0-1.0` or `CDLA-Permissive-2.0`; SPDX headers in source files | Model is current: ASWF guidelines and the OpenSSF charter both use Apache-2.0/MIT code + data licence + CC BY 4.0 docs + DCO | https://tac.aswf.io/process/contribution_guidelines.html ; https://cdn.platform.linuxfoundation.org/agreements/openssf.pdf | Separating code, prose and data prevents a copyleft prose licence from contaminating reusable code, and prevents a code licence from silently governing research data | Mirrors what two Linux Foundation foundations actually do; easy to explain to contributors and designers | Requires a clear `LICENSES/` layout and a written policy; mixing lanes accidentally is the main real-world failure mode | HIGH |
+| 6 | Asset-type licence architecture (three lanes) | Code `Apache-2.0` / documentation and knowledge base `CC-BY-SA-4.0` (or `CC BY-4.0` where downstream adaptation must be frictionless) / data `CC0-1.0` or `CDLA-Permissive-2.0`; SPDX headers in source files | Model is current: ASWF guidelines and the OpenSSF charter both use Apache-2.0/MIT code + data licence + CC BY 4.0 docs + DCO | https://tac.aswf.io/process/contribution_guidelines.html ; https://cdn.platform.linuxfoundation.org/agreements/openssf.pdf | Separating code, prose and data prevents a copyleft prose licence from contaminating reusable code, and prevents a code licence from silently governing research data | Mirrors what two Linux Foundation foundations actually do; easy to explain to contributors and designers | Requires a clear `LICENSES/` layout and a written policy; mixing lanes accidentally is the main real-world failure mode | HIGH |
 | 7 | Default code licence | `Apache-2.0` (SPDX identifier `Apache-2.0`), OSI-approved, explicit patent grant | Current, stable; SPDX-listed; Apache-2.0 is the default for Linux Foundation / OpenSSF / ASWF code | https://tac.aswf.io/process/contribution_guidelines.html ; https://spdx.org/licenses/ | Patent grant protects contributors and users; permissive terms let designers adopt tooling commercially without surveillance-related field-of-use restrictions | Broadest downstream combinability among copyleft-free options; standard in foundation governance | Permissive licence permits proprietary downstream forks — if HUMANUXUI later wants to force share-alike on tools, this choice must be revisited *before* first release | HIGH |
 | 8 | Small standalone tools / scripts licence | `MIT` (SPDX identifier `MIT`), OSI-approved | Current, stable; SPDX-listed; MIT is an allowed OpenSSF code licence | https://cdn.platform.linuxfoundation.org/agreements/openssf.pdf ; https://spdx.org/licenses/ | Minimal header burden for tiny scripts and examples; keeps the contribution barrier low for non-lawyer designers | Maximal durability — MIT text has been stable for decades and is understood everywhere | No patent grant; do not use MIT for anything where a patent pledge matters — use Apache-2.0 there | HIGH |
 | 9 | Knowledge base / research corpus prose | `CC BY-SA 4.0` (SPDX `CC-BY-SA-4.0`) | **v4.0, published November 2013**, still the latest CC suite; stable; includes sui generis database rights | https://creativecommons.org/licenses/by-sa/4.0/ ; https://creativecommons.org/faq/ | Attribution + ShareAlike keeps the accumulated UX/UI knowledge in the commons; "No additional restrictions" blocks wrapping the corpus in restrictive ToS or DRM, which matches anti-surveillance/local control | 4.0 is drafted for international validity and is the version Creative Commons recommends over all earlier ones | CC explicitly recommends *against* CC licences for software; BY-SA 4.0 is only one-way compatible with GPLv3 and is **not** MIT/Apache-2.0 compatible — keep prose and code in separate files | HIGH |
@@ -53,7 +53,7 @@
 
 Staged, assuming the starting state is Markdown files with no git, no LICENSE, no CI:
 
-1. **Stage 0 — decision record before code (day 1).** Write `DECISIONS/0001-licensing.md`: initiator signs off in writing on the three-lane policy (code Apache-2.0 / prose CC BY-SA-4.0 / data CC0-1.0 + CDLA-Permissive-2.0), DCO-only inbound, and "no CLA without counsel". Record that this is guidance, not legal advice. Create `NOTICE`/`ATTRIBUTION.md` skeleton for the two research corpora.
+1. **Stage 0 — decision record before code (day 1).** Write `DECISIONS/0001-licensing.md`: initiator signs off in writing on the three-lane policy (code Apache-2.0 / prose CC-BY-SA-4.0 / data CC0-1.0 + CDLA-Permissive-2.0), DCO-only inbound, and "no CLA without counsel". Record that this is guidance, not legal advice. Create `NOTICE`/`ATTRIBUTION.md` skeleton for the two research corpora.
 2. **Stage 1 — repository and licence corpus (day 1–2).** `git init`; create `LICENSES/` with canonical full texts `Apache-2.0.txt`, `MIT.txt`, `CC-BY-SA-4.0.txt`, `CC0-1.0.txt`, `CDLA-Permissive-2.0.txt` (use `reuse download`); add a root `README.md` licensing section naming each lane; add SPDX headers (`SPDX-FileCopyrightText:`, `SPDX-License-Identifier:`) to every Markdown file using HTML comments, and `REUSE.toml` annotations for uncommentable files.
 3. **Stage 2 — make compliance automatic (day 2).** `pip install reuse==6.3.0`; run `reuse lint` until clean; add the pre-commit hook and a CI job using `fsfe/reuse`; register with the REUSE API for the live badge; pin the tool version.
 4. **Stage 3 — contribution and community governance (week 1).** Add `CONTRIBUTING.md` requiring `git commit -s` (DCO 1.1, canonical text linked verbatim); add a DCO check; add `CODE_OF_CONDUCT.md` from Contributor Covenant 3.0 (or 2.1 if translations are essential) with a real reporting contact; add `SECURITY.md` and `GOVERNANCE.md` covering maintainers and decision-making (OSPS Baseline Governance/Legal controls).
```

## 4. Sidecars created

Each sidecar is `<file>.license` containing exactly:

```
SPDX-License-Identifier: <id>
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors
```

- **140** sidecars for the files the baseline `reuse lint` reported as missing licensing:
  - prose Markdown → `CC-BY-SA-4.0` — **105**
  - Python / shell (`.py`, `.bats`) / build config (`justfile`, `mkdocs.yml`, `.gitignore`) → `Apache-2.0 OR MIT` — **14**
  - CSV / JSON / data (`.json`, `.jsonl`, `.csv`, `.xml`, `.txt`, `.sha256`, `.docx`) → `CC0-1.0` — **21**
- **+1** sidecar for this evidence log (`evidence/reuse-compliance.md.license`, `CC-BY-SA-4.0`).
- **Total created by this agent: 141.** No sidecar was added to a `.license` file; the
  pre-existing `research/00-master-plan.md.license` was not modified.

## 5. Restrictions honoured

- **No `git` commands were executed.** No commit, amend, rebase, force-push or history
  rewrite occurred. **The first commit remains byte-proven in git history** exactly as it
  was before this task; every change described here is an uncommitted working-tree change
  with a checksummed before/after record.
- No credentials were used or requested.
- No certified file other than `future-stack/research/fs-23.md` was edited, and that file
  received only the single documented correction of §3.
- No bible, charter, role card, PM board, supervisor or reviewer report was edited beyond
  the five explicitly named non-certified files (REVIEWER-WAVE1.md is one of those five).
- No facts were fabricated; all output above is captured raw from the named commands.

## 6. Final `reuse lint` — raw output and exit code

Command: `reuse lint`
**Exit code: 0**

```
# SUMMARY

* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 166 / 166
* Files with license information: 166 / 166

Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
```

---

## 7. Addendum — 2026-11-29 (Fix Agent ZB-F1): six new zero-budget deliverables

After the first-commit proof above was recorded, six further zero-budget
deliverables entered the working tree without licensing. `reuse lint` (reuse
6.3.0) again exited **1**, listing exactly those six files under "MISSING
COPYRIGHT AND LICENSING INFORMATION"; it reported 0 bad licenses, 0 invalid
SPDX expressions and 176/182 files covered before the fix.

**New sidecars added: 6.** Each is `<file>.license` with exactly two lines —
`SPDX-License-Identifier: <id>` then
`SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors`:

| File | Lane | `SPDX-License-Identifier` |
| --- | --- | --- |
| `scripts/axe_smoke.mjs` | code | `Apache-2.0 OR MIT` |
| `evidence/axe-smoke.md` | prose | `CC-BY-SA-4.0` |
| `canon/canon.sqlite` | data | `CC0-1.0` |
| `canon/data/findings.jsonl` | data | `CC0-1.0` |
| `canon/data/repos.jsonl` | data | `CC0-1.0` |
| `evidence/canon_manifest.sha256` | data | `CC0-1.0` |

The optional inline-SPDX-header route was tested for `scripts/axe_smoke.mjs` in
an isolated scratch copy: putting `// SPDX-*` tags on line 1 pushes the
`#!/usr/bin/env node` shebang off byte 0 and `node --check` then fails with
`SyntaxError: Invalid or unexpected token`. The sidecar is lint-clean and leaves
the script byte-for-byte unchanged, so it was used instead.

No corpus file, historical vault report, or any file other than these six
targets plus the two named evidence files was edited. No git command, credential
or paid tool was used; no history was rewritten.

### Final `reuse lint` — raw output, exit code **0**

Command: `reuse lint` (cwd `/home/nedaktov/Desktop/HUMANUXUI`)

```
# SUMMARY

* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: 0
* Used licenses: Apache-2.0, CC-BY-SA-4.0, CC0-1.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 183 / 183
* Files with license information: 183 / 183

Congratulations! Your project is compliant with version 3.3 of the REUSE Specification :-)
```

The denominator moved 182 → 183 between the baseline run and the final run
because other, concurrent working-tree activity in this shared folder added one
further licensed file; it is not an effect of the six sidecars (removing them
temporarily yields 177/183 with exactly the same six files missing, then 183/183
on restore).

### Scope correction — "zero certified corpus bytes were rewritten"

That wording in `evidence/reuse-lint.md` applies **only to the FIRST COMMIT
byte-provenance proof** (consistent with the no-git-history-change statement in
§5 here) — the baseline-vs-fresh manifest `diff` / `cmp`
comparison that showed the corpus as committed was reproduced byte-for-byte. It
does **not** apply to the later, separately documented correction to the
certified file `future-stack/research/fs-23.md` (`CC BY-SA-4.0` → `CC-BY-SA-4.0`,
two occurrences; §3 above, before SHA-256
`d0d760c15730831c99de5cdbc4911ccd547884344792ad6ea165d62c325e02ef`, after
`277370714de7a84e2e6a38959640e165d718d36dfe1e4bdedcb446f05411d92f`). That one
later correction did change bytes and re-anchored the baseline:
`evidence/baseline-current.sha256` line 27 now holds the **after** hash, which is
why `sha256sum -c` passes today. `evidence/reuse-lint.md` has been amended to
state this precisely; no claim is made that the corpus was byte-identical across
that correction.
