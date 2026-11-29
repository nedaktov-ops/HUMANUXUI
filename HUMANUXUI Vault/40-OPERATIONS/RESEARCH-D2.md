<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# RESEARCH-D2 — REUSE/SPDX header convention and a provenance-safe fix for defect D2

> **Date:** 2026-11-29 · **Role:** targeted research agent (REUSE/SPDX compliance) · **Trigger:** reviewer defect D2 in `REVIEWER-WAVE1.md` §1/§6.
> **Authority:** `20-ROLES/01-CUSTOM-RECIPE-REVIEWER.md`; `AGENTS.md` §5 line 36; `docs/decisions/ADR-0000.md` §D-0.5/§D-0.6; `docs/decisions/0001-licensing.md` §D-1.1; `HUMANUXUI Vault/40-OPERATIONS/ACTION-ROADMAP.md` action 10.
> **Scope:** guidance only. This is **engineering guidance, not legal advice**. Nothing here changes a repository file, runs `git`, or claims a gate is green. All tool probes ran in disposable `/tmp` directories against **copies**; no HUMANUXUI file was written by this research.

---

## 1. Executive findings

1. **D2 is real.** All nine files named by the reviewer still begin with a `#` heading, not an SPDX comment (re-checked from disk on 2026-11-29; see §5).
<!-- REUSE-IgnoreStart -->
2. **The reviewer's proposed fix is not valid SPDX.** The programme's existing convention, `<!-- SPDX-License-Identifier: CC BY-SA-4.0 -->`, uses a **space** where the canonical SPDX short identifier requires a hyphen: `CC-BY-SA-4.0`. Pinned `reuse` 6.3.0 reports `invalid SPDX License Expression 'CC BY-SA-4.0'`, `no license identifier`, `no copyright notice`. Eight files in the tree currently carry this invalid form (§5.3).
<!-- REUSE-IgnoreEnd -->
3. **A bare license identifier is not REUSE-compliant either.** REUSE 3.3 requires a comment header to contain **one or more Copyright Notices** *and* **one or more `SPDX-License-Identifier` tag-value pairs**. `reuse lint` reports `no copyright notice` for a canonical bare identifier with no copyright tag. A D2 fix that only prepends the reviewer's one-liner would leave the files **still non-compliant** with the very standard the programme adopted.
4. **Tool-verified fix:** put both tags at the top of the file in HTML comments (`<!-- ... -->`), using canonical IDs. Both accepted shapes are in §3; the primary recommendation keeps the identifier on **line 1** as `AGENTS.md` §5 requires and passes `reuse lint`.
5. **The corpus boundary holds.** None of the nine files is one of the 78 certified corpus files (`research/`, `psychology-research/`, `future-stack/`, `HUMANUXUI Vision.md`, `HUMANUXUI Vision.docx`). SPDX's own guidance explicitly supports this sequencing: "You can start adding SPDX IDs to new files without changing anything already present in your codebase." Corpus tagging remains a separate, checksum-gated Stage-1 commit under ADR-0000 §D-0.6.
6. **Do not call `reuse lint` clean yet.** Full-project lint cannot pass while the 78 untagged corpus files exist. The correct local gate for D2 is `reuse lint-file` on each fixed file plus the 78-line manifest `diff` proving zero corpus writes. `reuse lint` is expressly **not** a GATE-0 item (ADR-0000 §D-0.5).

---

## 2. Verified sources (12)

| # | Source (URL) | What it verifies |
| --- | --- | --- |
| S1 | [REUSE Specification 3.3 — FSFE](https://reuse.software/spec-3.3/) | Comment headers are the RECOMMENDED method; must be as near the top as possible; a header **MUST contain one or more Copyright Notices and one or more `SPDX-License-Identifier` pairs**. Copyright prefixes: `SPDX-FileCopyrightText`, `Copyright`, `©`; holder is mandatory, year/contact are SHOULD. Defines covered vs ignored files and `REUSE.toml`. |
<!-- REUSE-IgnoreStart -->
| S2 | [SPDX — Handling License Info](https://spdx.dev/learn/handling-license-info/) | Short-identifier format on **one line**: begin-comment chars, `SPDX-License-Identifier:`, ID/expression, end-comment. Examples for `//`, `/* */`, `#`. States identifiers can be adopted gradually in new files without touching existing code, and that copyright notices are outside SPDX's scope and must not be removed. |
<!-- REUSE-IgnoreEnd -->
| S3 | [SPDX License List — CC-BY-SA-4.0](https://spdx.org/licenses/CC-BY-SA-4.0.html) | Canonical short identifier is exactly `CC-BY-SA-4.0` (hyphens). No standard license header. |
| S4 | [SPDX License List — CC0-1.0](https://spdx.org/licenses/CC0-1.0.html) | Canonical short identifier is exactly `CC0-1.0`. |
<!-- REUSE-IgnoreStart -->
| S5 | [reuse tool README / API docs](https://reuse.readthedocs.io/en/latest/readme.html) | Tool implements REUSE 3.3; canonical example header contains `SPDX-FileCopyrightText` then `SPDX-License-Identifier: CC-BY-SA-4.0`; `annotate`, `lint`, `lint-file` commands; pre-commit hook pattern. |
<!-- REUSE-IgnoreEnd -->
| S6 | [`reuse lint` command reference](https://reuse.readthedocs.io/en/latest/man/reuse-lint.html) | Lint criteria: invalid SPDX expressions, missing license texts, unused license texts, and **files without copyright and/or license information** are non-compliant. `-l` emits one line per error; `--json`, `-q` available. |
| S7 | [`reuse.comment` API — extension map](https://reuse.readthedocs.io/en/latest/api/reuse.comment.html) | Tool-verified source mapping: `.md` and `.markdown` → `HtmlCommentStyle` with `MULTI_LINE = ('<!--', '', '-->')`; `.docx`/`.json`/images → `UncommentableCommentStyle`. This is why HTML comments are the Markdown convention and why the `.docx` corpus file needs a different mechanism. |
| S8 | [REUSE FAQ](https://reuse.software/faq/) | Quick-summary header form; `SPDX-FileCopyrightText` is recommended; `REUSE.toml` can license files you may not edit — but headers remain the portable preference; page states "nothing here is legal advice". |
| S9 | [fsfe/reuse-example (real GitHub repo)](https://github.com/fsfe/reuse-example/blob/main/README.md) | A **Markdown file in a real REUSE-compliant repo** using an HTML comment block with `SPDX-FileCopyrightText` and `SPDX-License-Identifier`. Companion non-compliant branch exists for negative-control testing. |
| S10 | [fsfe/reuse-tool (real GitHub repo)](https://github.com/fsfe/reuse-tool/blob/main/README.md) | The tool's own repo is REUSE-compliant: source GPL-3.0-or-later, docs CC-BY-SA-4.0, config/data CC0-1.0 — the same three-lane pattern HUMANUXUI adopted. |
| S11 | [fsfe/reuse-action](https://github.com/fsfe/reuse-action) | Real CI enforcement: runs `reuse lint` and checks that every file has copyright and licensing information and that license texts exist. |
| S12 | [GNU/FSF — Identify licenses clearly](https://www.gnu.org/licenses/identify-licenses-clearly.html) · [OpenSSF OSPS Baseline OSPS-LE-03](https://baseline.openssf.org/versions/2026-08-28.html) | FSF: abbreviated identifiers invite ambiguity; use exact, unambiguous SPDX IDs (their guidance targets GNU `-only`/`-or-later`, not our lanes, but the precision principle transfers). OpenSSF: license must live in `LICENSE`, `COPYING`, `LICENSES/` or `LICENSE/` — HUMANUXUI's `LICENSES/` layout matches. |

**Empirical source (tool, not URL):** `reuse` 6.3.0 installed in an isolated `/tmp` venv; four verbatim license texts copied read-only from `HUMANUXUI/LICENSES/`; probe files created only under `/tmp/opencode/d2-probe/`. Results in §4.

---

## 3. Exact syntax and exact header lines

### 3.1 Markdown comment syntax

Markdown is a *commentable* text file. REUSE's tool maps `.md`/`.markdown` to `HtmlCommentStyle` (S7), so the header must be an HTML comment. CommonMark/GFM hides `<!-- ... -->` from rendered output, and no YAML frontmatter is used — which also satisfies `AGENTS.md` §5 ("no frontmatter").

### 3.2 Canonical short identifiers (tool-verified with `reuse supported-licenses`)

`Apache-2.0` · `MIT` · `CC-BY-SA-4.0` · `CC0-1.0`

`CC BY-SA-4.0` (with a space) is **not** one of them. Use the expression `Apache-2.0 OR MIT` for the dual-licensed code lane; `OR` is correct because the recipient may choose either (S2).

### 3.3 Primary recommendation — identifier on line 1, lint-clean

Per lane (replace the copyright string only if a named human ratifies a different holder; see §3.5):

**Prose lane — all nine D2 files (Markdown documentation, decisions, reports):**
```
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
```

**Code lane — only when a Markdown file actually documents/ships code as code:** (real source files must use their own comment delimiter, e.g. `#` or `//`, not HTML)
```
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
```

**Data lane — raw facts/metadata tables in Markdown:**
```
<!-- SPDX-License-Identifier: CC0-1.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
```

Then a blank line, then the original `#` heading and unchanged body. This shape is tool-verified lint-clean (case F in §4) and keeps the identifier literally on **line 1** as `AGENTS.md` §5 requires.

### 3.4 Canonical tool-generated alternative (single comment block)

`reuse annotate --license CC-BY-SA-4.0 --copyright 'HUMANUXUI Project Contributors' probe.md` produced exactly:

```
<!--
SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors

SPDX-License-Identifier: CC-BY-SA-4.0
-->
```

This is what the tool itself emits and what real REUSE repos use (S9). It is lint-clean (case C/G). Its drawback: the identifier is on line **4**, not line 1, so adopting it needs an explicit amendment to `AGENTS.md` §5 (e.g. "SPDX header block at the top of each new Markdown file; identifier on line 1 **or** in the first comment block"). **Do not silently mix** the two shapes: pick one and record it. Either way, amend `AGENTS.md` §5 to require the canonical hyphenated ID and *both* tags, because the current wording permits the invalid one-liner.

### 3.5 Copyright holder — ratification gap, not an invented person

`SPDX-FileCopyrightText` must name a holder (S1/S8); year and contact are recommended, not mandatory. `HUMANUXUI Project Contributors` is a collective descriptor modelled on the spec's own example `Contributors to Example Project`, and fits DCO 1.1 (no assignment). It is **not** a claim about any named human. No contact URL is included because `LICENSE` states no repository exists yet. A named human (LEG/PM) should ratify the exact holder string before first release; this research does not invent a name or legal entity.

### 3.6 Forms to reject

```
<!-- REUSE-IgnoreStart -->
<!-- SPDX-License-Identifier: CC BY-SA-4.0 -->                  ← invalid ID (space); seen in 8 files
<!-- REUSE-IgnoreEnd -->
<!-- REUSE-IgnoreStart -->
<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->                  ← valid ID but no copyright notice
<!-- REUSE-IgnoreEnd -->
<!-- REUSE-IgnoreStart -->
<!-- SPDX-License-Identifier: CC BY-SA-4.0 -->                  ← both defects
<!-- REUSE-IgnoreEnd -->
```
Also reject YAML-frontmatter headers: banned by `AGENTS.md` §5 and unnecessary — the tool's real Markdown output is an HTML comment.

---

## 4. Empirical `reuse lint` 6.3.0 verification (isolated /tmp probe)

Each probe directory contained only `probe.md` plus verbatim copies of all four `LICENSES/*.txt`. `-l` output (one line per finding); "unused license" lines for the three unused lanes are expected in a single-file probe and are filtered below.

| Case | First lines of `probe.md` | `reuse lint -l` result |
| --- | --- | --- |
<!-- REUSE-IgnoreStart -->
| A | `<!-- SPDX-License-Identifier: CC BY-SA-4.0 -->` | `invalid SPDX License Expression 'CC BY-SA-4.0'`; `no license identifier`; `no copyright notice` → **FAIL** |
<!-- REUSE-IgnoreEnd -->
<!-- REUSE-IgnoreStart -->
| B | `<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->` | `no copyright notice` → **FAIL** |
<!-- REUSE-IgnoreEnd -->
| C | Multi-line HTML comment with copyright + `CC-BY-SA-4.0` | no file-level findings → **PASS** |
| D | No header | `no license identifier`; `no copyright notice` → **FAIL** |
| E | `reuse annotate --license CC-BY-SA-4.0 --copyright ...` | tool inserted multi-line header with auto-added year; lint then passed |
| F | Line-1 ID + line-2 copyright as two single-line HTML comments | no file-level findings → **PASS**; `reuse lint-file probe.md` also exited clean |
| G | `reuse annotate --copyright 'HUMANUXUI Project Contributors'` (no year in string) | produced `SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors` — tool supplies current year |

**Conclusion:** case F is the minimal fix that satisfies both `AGENTS.md` §5 and REUSE 3.3 / `reuse lint` 6.3.0.

---

## 5. The nine affected files (verified from disk, 2026-11-29)

All are **outside** the 78-file certified corpus. All carry the prose lane by default (Markdown documentation/decision/report text); if a named human reclassifies one as a raw data table, use the CC0-1.0 header from §3.3 instead — record that decision, do not guess.

| # | File | Current line 1 | Target header |
| --- | --- | --- | --- |
| 1 | `canon/VOCABULARY.md` | `# HUMANUXUI Canon Vocabulary — working index (ratification record)` | prose (§3.3) |
| 2 | `docs/start-here.md` | `# Start here` | prose (§3.3) |
| 3 | `docs/generated/50-path-finder.md` | `# 50-path finder` | prose (§3.3) — **generator/template first** |
| 4 | `docs/generated/25-domain-finder.md` | `# 25-domain finder` | prose (§3.3) — **generator/template first** |
| 5 | `docs/generated/332-tool-index.md` | `# 332-tool index` | prose (§3.3) — **generator/template first** |
| 6 | `docs/generated/folklore-register.md` | `# Folklore register` | prose (§3.3) — **generator/template first** |
| 7 | `docs/llms.md` | `# llms.txt — browsable twin` | prose (§3.3) |
| 8 | `docs/decisions/0001-licensing.md` | `# ADR-0001: Licensing architecture — three lanes, DCO inbound, SPDX 3.0.1 export, and the \`NOASSERTION\` stop sign` | prose (§3.3) |
| 9 | `evidence/watch/report.md` | `# Watch-signal first report — template` | prose (§3.3) — **writer/template first** |

All nine use **LF** line endings and no BOM (verified from raw bytes), so a two-line ASCII header with `\n` is byte-compatible.

### 5.1 Scope decision for PM

The reviewer already noted the same omission in pre-Wave-1 prose. A Wave-1-only fix would leave two live conventions. Recommend **one programme-wide remediation**: these nine plus the following eight files that carry the *invalid* `CC BY-SA-4.0` string. If PM scopes D2 narrowly, record the remainder as an explicit, dated follow-up — never as "fixed".

`AGENTS.md` · `CONTRIBUTING.md` · `docs/user-test/protocol.md` · `docs/user-test/round-1-record.md` · `LICENSE` · `README.md` · `SECURITY.md` · `HUMANUXUI Vault/40-OPERATIONS/REVIEWER-WAVE1.md`

<!-- REUSE-IgnoreStart -->
Note: `LICENSES/*.txt` must stay **verbatim** with no added header (S1/S8). `.gitignore` already uses `# SPDX-License-Identifier: CC0-1.0`; `#` is the correct comment delimiter there, but it still needs an `SPDX-FileCopyrightText` to be lint-clean.
<!-- REUSE-IgnoreEnd -->

### 5.2 Optional alternative for the 78 corpus files

REUSE 3.3 permits `REUSE.toml` annotations (copyright and license strings, glob paths, `precedence`) as an alternative to in-file headers, and the FAQ explicitly suggests it for files you must not edit (S1/S8). That could make the corpus lint-visible with **zero byte changes**. It is *not* the current decision: ADR-0000 §D-0.5 says no `REUSE.toml` at Stage 0, and the approved Stage-1 path is a checksum-gated header commit. Mention it only as a fallback requiring a new decision, not as a shortcut around the gate.

---

## 6. Step-by-step fix procedure (byte-level provenance preserved)

No step in 1–7 requires `git`. Only step 8 is a commit, and only nedaktov-ops performs it.

1. **Ratify the text.** Named human confirms the holder string (`HUMANUXUI Project Contributors` or a documented alternative), the shape (§3.3 primary or §3.4 tool-generated), and the scope (§5.1). Record in `docs/decisions/` before editing. Amend `AGENTS.md` §5 to require canonical IDs + both tags.

2. **Freeze the corpus baseline first.** Regenerate the 78-line sha256 manifest with the read-only script and persist **one dated, authoritative** baseline (the Wave-1 supervisor flagged stale `/tmp/hux-corpus-before.sha256` as superseded):
   ```
   python3 scripts/manifest.py --out evidence/corpus-baseline.sha256
   test "$(wc -l < evidence/corpus-baseline.sha256)" -eq 78
   ```
   Paste raw output. This is the gate's "before" side.

3. **Fix generators before generated output.** For `docs/generated/*.md` and `evidence/watch/report.md`, add the header to the emitting script/template so regeneration preserves it (the reviewer's explicit instruction). Regenerate into a scratch directory, compare the regenerated header with the intended bytes, and only then apply the identical bytes to the tracked file. Never hand-edit a generated page and then let a later regeneration silently drop the header.

4. **Prepend bytes, do not rewrite.** For the five hand-authored files apply a binary-safe prefix insertion: read with `rb`, write with `wb`, prepend the exact ASCII header + one blank line, and assert the **old bytes are an exact suffix of the new bytes**. Sketch (illustrative, not executed here):
   ```python
   from pathlib import Path
   import hashlib
<!-- REUSE-IgnoreStart -->
   header = (b"<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->\n"
<!-- REUSE-IgnoreEnd -->
             b"<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->\n\n")
   for rel, old_sha in targets.items():          # targets = the nine paths + recorded sha256
       p = Path(root) / rel
       old = p.read_bytes()
       assert hashlib.sha256(old).hexdigest() == old_sha
       assert old.startswith(b"#") and b"SPDX-License-Identifier" not in old.splitlines()[:3]
       p.write_bytes(header + old)                # no normalisation, no BOM, no CRLF conversion
       new = p.read_bytes()
       assert new.endswith(old) and new.startswith(header)
   ```
   This gives an independently checkable invariant: **the original file's bytes survive unchanged as a suffix**. Detect and reuse CRLF if a future file uses it; all nine are LF today.

5. **Verify each fixed file.** Pin the tool; do not track `latest` (`0001-licensing.md` §D-1.1 / plan N07):
   ```
   python3 -m venv /tmp/hux-reuse-venv
   /tmp/hux-reuse-venv/bin/pip install 'reuse==6.3.0'
   cd <project-root> && /tmp/hux-reuse-venv/bin/reuse lint-file <each of the nine>
   /tmp/hux-reuse-venv/bin/reuse lint -l | grep -E 'invalid SPDX|no copyright notice|no license identifier' || echo 'no SPDX identifier/copyright findings'
   ```
   Expect **no** `no license identifier` / `no copyright notice` / `invalid SPDX` lines for the nine. Full-project `reuse lint` will still report the 78 untagged corpus files — that is the documented Stage-0 gap, **not** a pass. A negative control is already available: case A above must fail.

6. **Checksum gate — prove zero corpus writes.** Regenerate the manifest and compare; also run a header-aware scan (not a naive full-text grep, which gives a false positive at `future-stack/research/fs-23.md:19,57` per `REVIEWER-WAVE0.md` §negative controls):
   ```
   python3 scripts/manifest.py --out /tmp/hux-after-d2.sha256
   diff -u evidence/corpus-baseline.sha256 /tmp/hux-after-d2.sha256     # must exit 0
   python3 -c "from pathlib import Path; fs=list(Path('research').rglob('*.md'))+list(Path('psychology-research').rglob('*.md'))+list(Path('future-stack').rglob('*.md'))+[Path('HUMANUXUI Vision.md')]; print([str(f) for f in fs if 'SPDX-License-Identifier' in b''.join(f.read_bytes().splitlines()[:3]).decode('utf-8','replace')])"  # must print []
   ```
   Paste both raw outputs into the gate log. If the `diff` is non-empty, the freeze rule engages: stop, do not "fix forward".

7. **Re-run the existing offline gate.** `just verify` (doctor + bats + `scripts/verify.sh`) must stay green; if generated pages changed, confirm their counts still print `50/25/332` and the certification strips added under D1 are preserved byte-for-byte below the new header.

8. **Separate, signed commit — nedaktov-ops only.** Stage by explicit path, commit with DCO sign-off (`git commit -s`), and record in the decision record: which files, which exact header bytes, the before/after sha256 of each changed file, the 78-file manifest `diff`, and the `reuse lint-file` output. This is the "separate checksum-gated Stage-1 commit" already authorised by ADR-0000 §D-0.6 / roadmap action 10. Optional later enforcement: `fsfe/reuse-action` (S11) or the pre-commit hook from S5 — only after the corpus gate, never as a GATE-0 item.

---

## 7. Honest gaps

- This document is engineering guidance, **not legal advice**; licence choice, copyright ownership and enforceability remain with qualified counsel and named humans.
- No repository file was edited and no `git` command was run by this researcher. All lint evidence comes from disposable `/tmp` probes using copied license texts.
- The nine-file list is the reviewer's, re-verified from the working tree on 2026-11-29; if a file changed since, re-check before applying.
- The holder string `HUMANUXUI Project Contributors` is a proposed descriptor, not a ratified legal identity.
- `reuse lint` cannot be green for the whole project until the 78 corpus files are tagged in their own checksum-proven commit; no such claim is made here.
