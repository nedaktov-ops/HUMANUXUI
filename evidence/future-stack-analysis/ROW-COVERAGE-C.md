<!-- SPDX licence identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->
<!-- Auditor: ROW AUDITOR RA-C — complete-row accountant. No topical summary; every recommendation row gets one disposition. -->

# ROW-COVERAGE-C — complete row accounting for fs-10 … fs-14

**Root:** `/home/nedaktov/Desktop/HUMANUXUI` · **Date:** 2026-11-29 · **Recipe:** every recommendation row gets a disposition; no row skipped, no topic-level substitute.

**Source of rows:** `evidence/future-stack-inventory.csv` — all rows with file `fs-10.md`, `fs-11.md`, `fs-12.md`, `fs-13.md`, `fs-14.md` (expected 18 + 17 + 16 + 15 + 19 = **85**). **Full text read:** `future-stack/research/fs-10.md` … `fs-14.md`. **Implementation judged from:** `engine/**`, `canon/**`, `robots.txt`, `llms.txt`, `mkdocs.yml`, `AGENTS.md`, `SECURITY.md`, `.github/workflows/mirror-codeberg.yml`, `scripts/**` and `HUMANUXUI Vault/40-OPERATIONS/OUTSTANDING-TASKS.md`.

**Disposition legend (one per row):**
- **ADOPTED** — implemented, named artefact cited.
- **PARTIAL** — capability present with a recorded gap, substitute or missing sub-item.
- **DEFERRED-ADR** — the sole build plan (`RECONCILIATION-ADR.md`) or the research file itself gates it on a named trigger/stage; absence is intentional, not neglect.
- **DEFERRED (stage)** — staged adoption path, named stage not yet reached; no artefact expected.
- **WATCH** — research scoped as watch-only, pre-1.0, alternative or conditional; no day-one commitment.
- **NEGLECTED** — in scope for the current stage (repo + engine + published site exist) but no artefact and no recorded deferral; an exact-path code task and acceptance are supplied.

**Confidence** is the inventory's own source confidence, reproduced verbatim; it is not a gate claim. No gate was run, advanced or greened by this audit.

| file | row | tool | disposition | evidence/reason | if NEGLECTED: code task with exact path and acceptance | confidence |
| --- | ---: | --- | --- | --- | --- | --- |
| fs-10.md | 1 | OWASP Threat Dragon | NEGLECTED | No `docs/threat-models/` directory; `fs-10.md` Stage 1 requires a data-flow model before the first feature, and `engine/` already exists | Create `docs/threat-models/engine-threat-model.json` + `docs/threat-models/engine-threat-model.md`; acceptance: JSON parses, STRIDE and LINDDUN tags present, every cited finding ID resolves in `canon/data/findings.jsonl`, stamp `NOT PROVEN`, no `validated` token | HIGH |
| fs-10.md | 2 | LINDDUN GO | NEGLECTED | No privacy threat-model record exists; `fs-10.md` r2 and Stage 1 require the card session; anti-surveillance is the founding constant | Create `docs/threat-models/linddun-go-session.md`; acceptance: all seven LINDDUN categories present, dated, facilitator named, explicit non-goals, any data-collection allowance carries an ADR link, stamp `NOT PROVEN` | LOW |
| fs-10.md | 3 | OWASP ASVS | NEGLECTED | `.github/` contains only `workflows/mirror-codeberg.yml`; no PR template with the one-page ASVS L1 checklist required by `fs-10.md` Stage 0 | Create `.github/pull_request_template.md`; acceptance: one-page ASVS 5.0 L1 checklist, links `SECURITY.md`, does not paste all 17 chapters, no claim tokens | HIGH |
| fs-10.md | 4 | Semgrep CE | NEGLECTED | No Semgrep workflow and no local rules file; a CI workflow already exists so `fs-10.md` Stage 2 is reached | Create `.github/workflows/semgrep.yml` + `security/semgrep/local-rules.yml`; acceptance: local rules only, `SEMGREP_SEND_METRICS=off` and `--metrics=off --disable-version-check`, v1.x pinned, no `--config=p/` registry scan, advisory stamp | HIGH |
| fs-10.md | 5 | CodeQL | NEGLECTED | No code-scanning workflow under `.github/workflows/`; `fs-10.md` Stage 2 requires default setup | Create `.github/workflows/codeql.yml`; acceptance: `security-events: write`, language matrix `python` plus `javascript-typescript`, CLI v2.x pinned, major-tag versus SHA-pin exception documented, results advisory only | HIGH |
| fs-10.md | 6 | GitHub dependency-review-action | NEGLECTED | The single CI workflow has no dependency-review step; `fs-10.md` r6 is a Stage 2 PR-time control | Create `.github/workflows/dependency-review.yml`; acceptance: `actions/dependency-review-action@v4` or SHA pin with documented exception, `fail-on-severity: critical`, SPDX licence allowlist, `pull_request` trigger | HIGH |
| fs-10.md | 7 | OSV-Scanner | NEGLECTED | No OSV workflow; `fs-10.md` r7 requires offline mode and a weekly-refreshed database | Create `.github/workflows/osv-scan.yml`; acceptance: `osv-scanner scan --offline` with a separate weekly DB-refresh job, zero contributor-CI network egress, results stamped `NOT PROVEN` | HIGH |
| fs-10.md | 8 | OpenSSF Scorecard | NEGLECTED | No scheduled Scorecard workflow; `fs-10.md` Stage 3 specifies a weekly job, not a per-PR gate | Create `.github/workflows/scorecard.yml`; acceptance: weekly `schedule` trigger, `scorecard-action@v2.6.0` pinned, results published, no per-PR blocking gate | HIGH |
| fs-10.md | 9 | gitleaks (pre-commit) | NEGLECTED | No `.pre-commit-config.yaml` in the tree; `fs-10.md` Stage 1 pins the gitleaks hook | Add gitleaks rev `v8.30.1` to `.pre-commit-config.yaml`; acceptance: a seeded demo key fails, allowlist documented, `pre-commit run --all-files` exits 0 on the clean tree | HIGH |
| fs-10.md | 10 | GitHub secret scanning + push protection | PARTIAL | Platform control not verifiable from the tree; `SECURITY.md:12` names GitHub as primary forge and the PVR path, but no in-tree artefact records push-protection state | — | HIGH |
| fs-10.md | 11 | pre-commit framework | NEGLECTED | No `.pre-commit-config.yaml` and no `pre-commit install` step in `CONTRIBUTING.md`; `fs-10.md` r11 makes that step one of contribution | Create `.pre-commit-config.yaml` + a `CONTRIBUTING.md` install section; acceptance: all hook revisions pinned, offline after first install, first-run network cost documented, default hook set short | HIGH |
| fs-10.md | 12 | zizmor | NEGLECTED | `mirror-codeberg.yml` exists but no workflow static analysis runs on it | Create `.github/workflows/zizmor.yml`; acceptance: paths filter `.github/workflows/**`, zizmor v1.33.1 pinned, SARIF output, unpinned-action findings triaged rather than auto-fixed | HIGH |
| fs-10.md | 13 | SECURITY.md + GitHub PVR | PARTIAL | `SECURITY.md` exists (reporting path line 12, response line 16); `.github/VULNERABILITY_REPORT.yml` custom form is absent and the SLA is prose `within a working week`, not a dated commitment | — | HIGH |
| fs-10.md | 14 | reviewdog | NEGLECTED | No reviewdog workflow; the Stage 3 report-only rollout described in `fs-10.md` is absent | Create `.github/workflows/reviewdog.yml`; acceptance: report-only mode, at most 10 inline comments per PR, diff-filtered SARIF input, scoped token, no auto-merge | HIGH |
| fs-10.md | 15 | Syft SBOM | PARTIAL | `scripts/hux_sbom.py` emits a CycloneDX-lite inventory from `evidence/licence-inventory.csv` and `LICENSES/`, marked census TODO and `NOT PROVEN`; not Syft, not per-release, no `sbom/` directory | — | HIGH |
| fs-10.md | 16 | Sigstore cosign (keyless) | DEFERRED-ADR | ADR C-08 sets pin-what-you-install; no software release artefact exists to sign (`OUTSTANDING-TASKS.md` §5), so absence follows the stage | — | MEDIUM |
| fs-10.md | 17 | SLSA v1.2 | DEFERRED-ADR | ADR C-05 pins v1.2 / Build L2 as a target with the achieved level stated honestly; no release pipeline or provenance artefact exists and no level is claimed | — | HIGH |
| fs-10.md | 18 | OWASP ZAP | NEGLECTED | Prototypes and the interaction lab exist, but only axe smoke evidence (`evidence/axe-smoke.md`, `NOT PROVEN`); no ZAP baseline | Create `scripts/zap_baseline.sh` + `evidence/zap-baseline.md`; acceptance: ZAP 2.17.0 pinned and checksum verified from the official page, targets the local lab only, findings logged with `NOT PROVEN`, non-zero on new high severity, no end-user data observed | MEDIUM |
| fs-11.md | 1 | CommonMark + GFM pipe tables | ADOPTED | `AGENTS.md:34` ratifies CommonMark plus GFM with no vendor extensions; `mkdocs.yml:46-54` enables `tables`; corpus is plain `.md` | — | HIGH |
| fs-11.md | 2 | MkDocs NG | PARTIAL | Decision adopted in `mkdocs.yml:3` and site published HTTP 200 / 92 pages (`OUTSTANDING-TASKS.md` §5); but install lines `mkdocs.yml:4-5` name upstream `mkdocs==1.11.3` and `mkdocs-material==9.8.2`, not the decided `mkdocs-ng` / `mkdocs-ng-material` packages | — | HIGH |
| fs-11.md | 3 | MkDocs NG Material | PARTIAL | `mkdocs.yml:28-29` sets `theme.name: material` and `mkdocs.yml:129` pins 9.8.2; the theme name is intentionally unchanged per fs-11 r3, but the installed package inherits the r2 naming gap | — | HIGH |
| fs-11.md | 4 | Zensical | WATCH | fs-11 r4 is watch-only and 0.1.x pre-1.0; no Zensical config or dependency; ADR C-01 keeps MkDocs NG | — | MEDIUM |
| fs-11.md | 5 | VitePress | WATCH | Alternative requiring a Vite/Node stack; no Node site config; C-01/C-03 select Python ETL plus MkDocs NG | — | MEDIUM |
| fs-11.md | 6 | Astro Starlight | DEFERRED-ADR | ADR C-01 makes the interactive island site conditional on a real interactive-UI trigger; no `astro.config.*` in tree | — | MEDIUM |
| fs-11.md | 7 | Docusaurus | DEFERRED-ADR | ADR §D1 excludes the Meta-maintained default absent a governance waiver; no Docusaurus config | — | MEDIUM |
| fs-11.md | 8 | Sphinx | WATCH | Print/PDF-first alternative not chosen; no `conf.py`; the Sphinx path is uncommissioned | — | MEDIUM |
| fs-11.md | 9 | MyST-parser | WATCH | Only meaningful on the unchosen Sphinx path (r8); no MyST configuration | — | HIGH |
| fs-11.md | 10 | JSON Schema for content frontmatter | PARTIAL | 2020-12 is adopted in `canon/schemas/finding.schema.json:2` and `repo-entry.schema.json:2`, but there is no frontmatter schema: `AGENTS.md:34` forbids frontmatter and the zero-frontmatter corpus is the ADR C-01 evidence basis | — | HIGH |
| fs-11.md | 11 | jsonschema (Python) | PARTIAL | Capability implemented as a stdlib JSON-Schema 2020-12 subset validator in `scripts/canon_etl.py` and `engine/python/hux_engine/canon.py:10-13`; `engine/python/pyproject.toml:22` declares `dependencies = []`, so the named library is not installed | — | HIGH |
| fs-11.md | 12 | Ajv | WATCH | JS validation path not chosen; no JS lockfile or Ajv dependency; fs-11 r12 is conditional on VitePress/Starlight | — | HIGH |
| fs-11.md | 13 | Diátaxis | PARTIAL | `docs/` has start-here, how-to, generated and decisions, but `mkdocs.yml:104-124` nav groups are Start here / Generated views / Certified corpora / Site notes, not the four Diátaxis quadrants | — | HIGH |
| fs-11.md | 14 | lychee | PARTIAL | Internal link checking via stdlib `scripts/linkcheck.py` (external links explicitly out of scope); no lychee pin or call in `justfile` | — | HIGH |
| fs-11.md | 15 | Pandoc | DEFERRED (stage) | fs-11 Stage 7 multi-format export; no PDF/EPUB/DOCX artefacts and no Pandoc pin in tree; not a day-one requirement | — | HIGH |
| fs-11.md | 16 | mike | DEFERRED (stage) | Single published site, no version selector and no `mike` pin; fs-11 Stage 6 waits on certified corpus tags | — | HIGH |
| fs-11.md | 17 | pre-commit | NEGLECTED | No `.pre-commit-config.yaml`; fs-11 Stage 5 is the local-first quality gate | Create `.pre-commit-config.yaml` with pinned revs + a `CONTRIBUTING.md` install step; acceptance: `scripts/linkcheck.py`, REUSE/manifest check and gitleaks run locally, a seeded broken internal link fails the hook, stamp `NOT PROVEN` | HIGH |
| fs-12.md | 1 | JSON + JSONL | ADOPTED | `canon/data/findings.jsonl`, `repos.jsonl` and `sample.jsonl` exist; emitted by `scripts/canon_etl.py --build` | — | HIGH |
| fs-12.md | 2 | YAML 1.2.2 frontmatter | DEFERRED-ADR | ADR C-01 zero-rewrite contract and `AGENTS.md:34` forbid frontmatter on the 78 corpus files; the canon derives from GFM tables via `scripts/canon_etl.py` instead | — | HIGH |
| fs-12.md | 3 | JSON Schema 2020-12 contract | ADOPTED | `canon/schemas/finding.schema.json:2` and `repo-entry.schema.json:2` pin the dialect with closed enums and `additionalProperties: false`; `canon/VOCABULARY.md` ratifies enums; ETL fails closed | — | HIGH |
| fs-12.md | 4 | Pydantic v2 | PARTIAL | ETL is stdlib-only (`scripts/canon_etl.py` header, `engine/python/pyproject.toml:22 dependencies=[]`); fs-12 r4 withdraws the MIT licence claim, so the substitution is recorded, not silent | — | MEDIUM |
| fs-12.md | 5 | Zod | WATCH | Conditional on a future interactive island site (C-01/C-03); no JS site layer exists | — | MEDIUM |
| fs-12.md | 6 | Ajv | WATCH | No JS tooling path or lockfile; the schema file itself is the authority | — | HIGH |
| fs-12.md | 7 | DuckDB | WATCH | fs-12 Stage 4 analysis pack; no DuckDB dependency; queries are served by `engine/python/hux_engine/cli.py` and the dedup index is `canon/VOCABULARY.md` §7 | — | HIGH |
| fs-12.md | 8 | Apache Parquet via Arrow | DEFERRED (stage) | fs-12 Stage 4 emits `snapshots/<version>/*.parquet`; no `snapshots/` directory; JSONL remains canonical | — | HIGH |
| fs-12.md | 9 | Polars | WATCH | No Polars dependency; ETL is stdlib and the corpus is small (627 findings / 1,566 repos) | — | MEDIUM |
| fs-12.md | 10 | UUIDv5 / UUIDv7 IDs | ADOPTED | `canon/VOCABULARY.md` §5 freezes namespace `5292f572-6c83-5f4c-a4d9-dd7e650089b6`; `evidence/config.json` holds it; `evidence_key` is present in canon JSONL and derived by `scripts/canon_etl.py` | — | HIGH |
| fs-12.md | 11 | SQLite with foreign keys + checked-in artefact | PARTIAL | `canon/canon.sqlite` exists and is checked in; a read-only probe shows `findings` and `repos` carry no `REFERENCES` constraints and no link tables, so `PRAGMA foreign_keys` has nothing to enforce | — | HIGH |
| fs-12.md | 12 | RDF 1.1 / Turtle / SPARQL | WATCH | fs-12 r12 is explicitly an optional export with recursive CTEs as the primary implementation; no `.ttl` file or SPARQL dependency | — | MEDIUM |
| fs-12.md | 13 | Kuzu | WATCH | fs-12 r13 is pre-1.0 watch and says do not deploy; no Kuzu artefact | — | LOW |
| fs-12.md | 14 | markdown-it-py + jq + yq | PARTIAL | Capability implemented by the stdlib GFM-table parser in `scripts/canon_etl.py`; no third-party parsers and no lockfile per `AGENTS.md:23` Stage-0 freeze | — | HIGH |
| fs-12.md | 15 | MkDocs NG day-one canon publication | PARTIAL | Publisher adopted and published (fs-11 r2/r3), but the `JSON Schema validation of Markdown frontmatter` half is absent because ADR C-01 forbids frontmatter | — | HIGH |
| fs-12.md | 16 | Python 3.15.2 + Node 26 LTS | PARTIAL | Targets documented (`engine/python/README.md:111` Python 3.15.2 target; `engine/README.md:93` Node 24.22.3 observed versus 26.13.1 target); no lockfile pins either and the observed Node differs from target | — | HIGH |
| fs-13.md | 1 | No database / plain Markdown-JSON-JSONL | ADOPTED | Corpus is Markdown/JSONL in git; `engine/README.md:140-143` scope says no corpus or canon edits and no backend | — | HIGH |
| fs-13.md | 2 | Web Storage | PARTIAL | `engine/js/adapters/storage.js` implements the synchronous storage contract using localStorage; `OUTSTANDING-TASKS.md` O-09 records the single live default as still OPEN | — | HIGH |
| fs-13.md | 3 | Raw IndexedDB | PARTIAL | `engine/js/adapters/storage.js:6-19` uses a non-standard `indexedDB.syncStore` bridge and stock browsers fall through to localStorage (O-09); raw IndexedDB is not the live store | — | HIGH |
| fs-13.md | 4 | Dexie.js | WATCH | No dependencies in `engine/js/package.json`; no interactive app commissioned; fs-13 scope is conditional throughout | — | HIGH |
| fs-13.md | 5 | SQLite WASM | DEFERRED-ADR | ADR C-22 pins `@sqlite.org/sqlite-wasm@3.54.1-build1` for a future app; no interactive app exists so no WASM package is installed | — | HIGH |
| fs-13.md | 6 | OPFS | DEFERRED (stage) | fs-13 Stage 3 persistence substrate; no app and no OPFS code | — | HIGH |
| fs-13.md | 7 | OPFS SAHPool VFS | DEFERRED-ADR | ADR C-22 records this as clarification only with no decision change; the 3.55.0 news item is watch-only | — | MEDIUM |
| fs-13.md | 8 | PGlite | DEFERRED (stage) | Conditional on SQL fidelity (fs-13 Stages 5/6); no PGlite dependency and ADR C-20 keeps the no-backend ship gate | — | MEDIUM |
| fs-13.md | 9 | Electric sync engine | DEFERRED-ADR | Requires a server, which ADR C-20 and the Stage-0 gate forbid; fs-13 r9 is conditional only | — | MEDIUM |
| fs-13.md | 10 | Yjs | WATCH | No collaborative app and a zero-dependency `engine/js/package.json` | — | HIGH |
| fs-13.md | 11 | Automerge | WATCH | No collaborative app or provenance UI; r11 is the alternative to Yjs | — | HIGH |
| fs-13.md | 12 | DuckDB WASM | WATCH | No analytics UI; fs-13 Stage 6 optional mode | — | MEDIUM |
| fs-13.md | 13 | TanStack DB | WATCH | RC `1.0.0-rc.1.6` and no reactive client layer; fs-13 says pin exactly if ever used | — | MEDIUM |
| fs-13.md | 14 | File System Access API export | NEGLECTED | `OUTSTANDING-TASKS.md` O-10 is OPEN: consent withdrawal declares `immediateLocalEffect: true` with no effect and no deterministic export (`engine/js/primitives/symmetric-consent.js:29`) | Create `engine/js/adapters/export.js` using `showSaveFilePicker` with an `<a download>` fallback; acceptance: after withdrawal all namespaced keys gone, re-import yields no state, the control arm fails the same test, zero network calls, stamp `NOT PROVEN` | MEDIUM |
| fs-13.md | 15 | SQLite file format + Parquet + JSON | PARTIAL | JSON/JSONL are canonical and `canon.sqlite` is checked in; no Parquet snapshot and no user-facing export path (O-10 OPEN) | — | HIGH |
| fs-14.md | 1 | MCP server (official SDK) | DEFERRED-ADR | ADR §D1 trigger row sets agent access at `user demand for agent queries`; no MCP server in tree (grep of `engine/` finds only an unrelated external mechanism URL) | — | HIGH |
| fs-14.md | 2 | MCP Resources | DEFERRED-ADR | Depends on r1; no `resources/list` or `resources/read` implementation | — | HIGH |
| fs-14.md | 3 | MCP Tools | DEFERRED-ADR | Depends on r1; `engine/python/hux_engine/cli.py` is a terminal CLI, not an MCP tool surface | — | HIGH |
| fs-14.md | 4 | MCP Prompts | DEFERRED-ADR | Depends on r1; no prompt registry in tree | — | HIGH |
| fs-14.md | 5 | stdio transport | DEFERRED-ADR | Depends on r1; no stdio MCP process exists | — | HIGH |
| fs-14.md | 6 | MCP OAuth 2.1 authorization | DEFERRED-ADR | fs-14 r6 states a local stdio server needs no OAuth; only remote access would, and that is untriggered | — | MEDIUM |
| fs-14.md | 7 | MCP Registry + server.json | DEFERRED-ADR | fs-14 Stage 4 follows r1; no `server.json` in tree | — | MEDIUM |
| fs-14.md | 8 | MCP Apps extension | WATCH | Young opt-in extension; fs-14 Stage 4 is optional and requires a text fallback | — | MEDIUM |
| fs-14.md | 9 | /llms.txt | PARTIAL | Root `llms.txt` v2.1 exists with H1, blockquote, H2 sections and honesty labels; the recommended `/research/llms.txt` subpath does not exist in `research/` | — | MEDIUM |
| fs-14.md | 10 | rel=alternate Markdown twins | NEGLECTED | ADR discovery row assigns `.md` alternates to the first public site; the site is published (92 pages) but grep finds no `rel="alternate"` or `Link:` headers in site-facing files; only `docs/llms.md` twins the index | Create `scripts/gen_md_twins.py` + `docs/how-to/markdown-twins.md`; acceptance: every published HTML page has a same-path `.md` twin with matching body, `python3 scripts/gen_md_twins.py --check` exits 0, zero network calls, no analytics | MEDIUM |
| fs-14.md | 11 | CommonMark structured baseline | ADOPTED | `AGENTS.md:34` ratifies CommonMark plus GFM; `llms.txt:35` marks the 26 fs files as evidence, not instructions; corpus is plain text | — | HIGH |
| fs-14.md | 12 | JSON-LD 1.1 semantic metadata | NEGLECTED | ADR discovery row assigns JSON-LD 1.1 to the first public site; grep finds `application/ld+json` only in fs planning/research files, none in `index.md`, `docs/` or generated pages | Create `scripts/mkdocs_hooks.py` injecting JSON-LD 1.1 into generated pages + `docs/how-to/jsonld.md`; acceptance: valid 1.1 blocks with `@type`, `author`, `datePublished`, `license`, markup matches visible text, zero AI-only fields, CI check fails on drift | HIGH |
| fs-14.md | 13 | schema.org 30.1 vocabulary | NEGLECTED | Same ADR discovery row; no pinned schema.org `@context` artefact in tree | Create `canon/schemas/corpus-context.jsonld`; acceptance: `@context` pinned to v30.1, only ratified types (`Dataset`, `CreativeWork`, `DefinedTerm`, `hasPart`, `isPartOf`, `citation`, `license`, `sdPublisher`), no pending terms, local HUMANUXUI extension namespace | HIGH |
| fs-14.md | 14 | OpenAPI 3.1.2 contract | DEFERRED-ADR | ADR C-11 explicitly defers until a named external consumer; no HTTP API exists at Stage 0 | — | HIGH |
| fs-14.md | 15 | JSON Schema 2020-12 validation | ADOPTED | `canon/schemas/finding.schema.json:2`, `repo-entry.schema.json:2` and `evidence/config.json:2` pin the 2020-12 dialect | — | HIGH |
| fs-14.md | 16 | AGENTS.md | ADOPTED | Root `AGENTS.md` exists and declares itself the single agent config (`AGENTS.md:6`); no nested files needed for a single repository | — | MEDIUM |
| fs-14.md | 17 | WebMCP imperative API | WATCH | fs-14 r17 confidence LOW, Chrome origin trial, explicit non-goal that the human interface stays primary; watch only | — | LOW |
| fs-14.md | 18 | A2A Agent Cards | WATCH | fs-14 r18 is a watch item with no multi-agent need; no `.well-known/agent-card.json` | — | MEDIUM |
| fs-14.md | 19 | robots.txt per RFC 9309 | PARTIAL | `robots.txt:6-10` has RFC 9309 groups and rules, but only `User-agent: *` (no per-vendor splits) and `Sitemap:` still uses `example.invalid` (`robots.txt:12`) although the real site URL is recorded at `mkdocs.yml:20` | — | HIGH |

---

**Mechanical count (verified):** 18 (`fs-10.md`) + 17 (`fs-11.md`) + 16 (`fs-12.md`) + 15 (`fs-13.md`) + 19 (`fs-14.md`) = **85 disposition rows**. Counting command used against this file: `grep -cE '^\| fs-1[0-4]\.md \| [0-9]+ \|' evidence/future-stack-analysis/ROW-COVERAGE-C.md` → `85`; per-file counts via the same pattern with `awk` → `18 17 16 15 19`.

*End of ROW-COVERAGE-C — 85 rows, no topical summary, no skipped row, no gate claim.*
