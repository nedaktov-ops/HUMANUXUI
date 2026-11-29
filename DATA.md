<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Trace: HUX-FS-I7-N13-DATA-20261129 -->

# DATA.md — what data exists, where it lives, and how to leave

> **NOT PROVEN — inventory draft for human ratification, not a gate claim.** This is
> an additive document. It changes no storage backend, no corpus byte, no gate and no
> policy. The single live synchronous storage default (`engine/js/adapters/storage.js`)
> is an **O-09 GOVERN decision**, not an agent code change; it is recorded here only.
> No credential, git command or user data is touched by the commands below.

## 1. Data inventory

| Store | Path | Shape / origin | Status |
| --- | --- | --- | --- |
| Findings canon | `canon/data/findings.jsonl` | 627 JSONL rows derived from `psychology-research/P??-*.md`; fields include `id`, `domain`, `claim`, `confidence`, `evidence[].resolves`, `content_hash`, `source_provenance` | Byte-identical rebuild from the 78 certified files; `resolves: true` records the archive's *stated* check, not a fresh network lookup. |
| Repo canon | `canon/data/repos.jsonl` | 1,566 JSONL rows derived from `research/paths-*.md`; `canonical_url`, `path`, `practice`, `link_status`, `audit_verdict`, `licence` | `link_status: UNVERIFIED`, `audit_verdict: WEAK` (archive-claimed, not re-verified offline). |
| Derived index | `canon/canon.sqlite` | SQLite built by `scripts/canon_etl.py` from the same corpus | Rebuildable artifact, not a source of truth. |
| Schemas / vocabulary | `canon/schemas/*.json`, `canon/VOCABULARY.md` | JSON Schema 2020-12 subset; closed enums | `MEDIUM-HIGH → MEDIUM` normalisation and six-verb clause list are recorded, subject to human ratification. |
| Evidence outputs | `evidence/*.json`, `evidence/*.md` | Checker reports, negative controls, sampled live audit | Advisory; `evidence/live-audit-36.md` is a **sample of 40**, not a certification. |
| Design tokens | `engine/tokens/tokens.json`, `engine/tokens/tokens.css` | Declared token values (colour, density, `sound-budget`) | Advisory design contract, not user data. |
| Site bytes | built by `mkdocs.yml` from the certified Markdown | Static HTML/CSS with a local search index; no server state | Served verbatim; see `docs/how-to/self-host-the-evidence-site.md`. |

Count the two canon JSONL files and check the rebuild without writing anything:

```sh
cd /home/nedaktov/Desktop/HUMANUXUI
wc -l canon/data/findings.jsonl canon/data/repos.jsonl
python3 -c 'import json;rows=[json.loads(l) for l in open("canon/data/repos.jsonl")];print("rows=%d licence_null=%d"%(len(rows),sum(1 for r in rows if r.get("licence") is None)))'
python3 scripts/canon_etl.py --check
python3 scripts/manifest.py --out /tmp/opencode/hux-data.sha256 --expect 78
```

`canon_etl.py --check` re-derives everything in memory and ends with
`RESULT=PASS (read-only; no file was written by --check)`. It also reports the known
`fs23_baseline_conflict=BLOCKED — PM disposition required`: the baseline was
re-anchored after a one-line SPDX correction, so "zero rewrite" holds only against
the re-anchored hash, not the original certification hash. `manifest.py` writes only
its `/tmp` output. No gate is claimed by any of these outputs.

### Rebuild (mutating — human-authorised only, not run here)

The canonical rebuild command is:

```text
python3 scripts/canon_etl.py --build
```

It rewrites `canon/data/findings.jsonl`, `canon/data/repos.jsonl`, `canon/canon.sqlite`
and `evidence/canon_manifest.sha256`. It does **not** edit the 78 certified corpus
files. This document does not execute it; use `--check` (above) for a read-only
re-derivation. The rebuild is Python-standard-library only: no network, no pip, no
clock, no random input.

## 2. Licensed source files

The authoritative inputs are the 78 certified files under `research/`,
`psychology-research/` and `future-stack/` plus the two root vision files. They carry
SPDX headers in-file; licence texts live in `LICENSE`, `LICENSES/` and `.reuse/dep5`.
`scripts/manifest.py` (above) anchors their exact bytes. Third-party repository
entries in `canon/data/repos.jsonl` are *catalogue records with claimed URLs*, not
vendored code: nothing from those repositories is copied into this tree.

## 3. Honest licence statement

**Every `licence` field in `canon/data/repos.jsonl` is `null` — 1,566 of 1,566 rows
at the time of writing.** The command in §1 prints that count; re-run it rather than
trusting the remembered number. No SPDX expression is inferred, no licence is copied
from an unverified source, and no NOTICE claim is made from these rows. Adding a
per-entry SPDX expression is the bounded N-23 task and remains owner-gated; a future
check must flag `LicenseRef-` values rather than guess.

## 4. Where user data lives — and the honest "none here" answer

- **This repository holds no user data:** no participant records, no emails, no
  session traces, no telemetry, no cookies, no identifiers and no analytics. The
  `docs/user-test/*` files are protocols and consent templates, not collected data.
- **Site storage today:** the static content site needs no datastore. If an
  interactive host is added, `localStorage` is for preferences only (synchronous,
  string-only, ~5 MB, shared with every script on the origin). The one live
  synchronous store declaration is `indexedDB.syncStore` in
  `engine/js/adapters/storage.js`, recorded as an honest consequence and an **O-09
  GOVERN decision**; this document neither changes nor ratifies it.
- **No Dexie, OPFS/SQLite WASM, CRDT, Postgres, Electric or hosted BaaS** is present.
  Those remain watch-only options in `future-stack/research/fs-13.md`.
- **Export / "how to leave":** the corpus is plain Markdown + JSONL in git — clone,
  fork or copy it and verify bytes with `hux_content_id.py` (no network needed).
  For any future interactive state, fs-13 Stage 1 requires a user-owned JSON/JSONL
  download with a documented schema and an `<a download>` fallback; that feature is
  **not built here**, so no export claim is made. `python3 -m http.server` serving is
  local-only and holds no server-side state.
- **Advisory egress scan** (source text, not runtime proof):

  ```sh
  cd /home/nedaktov/Desktop/HUMANUXUI
  python3 scripts/hux_privacy.py privacy --format json | tail -20
  ```

  The current summary is `verdict: HITS_PRESENT` because the scanner reads source
  text including tests and provenance URLs. That is a signal to inspect, **not** a
  claim that trackers ship and not a proof that none do; `evidence/privacy-check.json`
  is the recorded advisory output.

## 5. Explicit non-claims

No participant data, no PII, no credential, no storage backend, no corpus edit and
no gate result is created or advanced by this file. Licence nulls, the fs-23 baseline
conflict, the 40-row sampled audit and the O-09 storage decision are stated as open
facts, not resolved ones.

*End of inventory — `NOT PROVEN — advisory, not a validated outcome`.*
