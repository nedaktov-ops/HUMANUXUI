# N04 — Canon pipeline: from 1,566 rows + 627 findings to one stable-ID canon

**Author:** NEXT-STEP AGENT N04 (knowledge-canon engineer)
**Date:** 2026-11-29
**Status:** implementation specification. **Nothing here has been executed** — no ETL proof-of-concept was run, no rows were parsed, no UUIDv5 was computed. Schema sketches and the dedup algorithm come from `future-stack/research/fs-12.md` §3; this document makes them buildable and wires them to the existing task board.
**Authority order:** `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 (the build plan) → `fs-12.md` §3 (schema + dedup evidence) → `psychology-research/00-spec.md` (enums + evidence rules) → `psychology-research/PSYCHOLOGY-FINAL-REPORT.md` §11.1 (the requirement). Where any `fs-*.md` conflicts with the ADR, the ADR wins (C-01/C-02/C-03 are closed).

**Place on the board:** this is task **T1.1** of `governance/next-steps/01-execution-plan.md` (owner: EE, evidence engineer), gated upstream by **T0.5** (filename normalisation), **T0.6** (MASTER-table generator) and **T0.7** (correction fleet), and gated downstream by **T1.2** (resolver / `just verify`, whose design is `governance/next-steps/03-evidence-gate.md`). **GATE-0 must be green before T1.1 starts; T1.1 must be green before T1.2 starts.** Do not parse a corpus that is about to be renamed.

---

## 0. Generated vs authoritative — read first

This is the one distinction the whole pipeline exists to protect. Nothing in the right column may ever be hand-edited.

| Artefact | Status | Rule |
| --- | --- | --- |
| The 78 human-edited Markdown files (25 psych domains, 50 research paths + reports) | **AUTHORITATIVE — source of truth** | Append-only, human-edited, never transformed in place by the pipeline. T0.5 changes filenames and cross-references only, in its own reviewed commit; content stays verbatim and the transformation is logged in provenance/CHANGELOG. |
| `RECONCILIATION-ADR.md` v1.0 | **AUTHORITATIVE — build plan** | Builder reads this only. The 26 `fs-*.md` files are evidence, not instructions. Amendments only via ADR §Amendment procedure. |
| `psychology-research/00-spec.md` + `schemas/VOCABULARY.md` | **AUTHORITATIVE — contracts** | Fix the three-tier confidence vocabulary, six verbs, vision clauses, audit verdicts, and the compound-label rule. New enum values require a vocabulary amendment, never an ad-hoc cell edit. |
| `schemas/finding.schema.json`, `schemas/repo-entry.schema.json` | **AUTHORITATIVE — the gate** | Checked in, dialect pinned to `https://json-schema.org/draft/2020-12/schema`. Pydantic v2 models implement them; CI *regenerates* the schema from the models and fails on drift. A model change never silently rewrites the contract. |
| `evidence_key` namespace UUID, `filename_map` | **AUTHORITATIVE — frozen constants** | Generated once, checked in, never changed without a documented mass re-key / cross-ref migration. |
| `data/archive/*.jsonl` (bronze rows) | **GENERATED — read-only** | Raw parse of the source tables plus `file`/`table_row`/`line_no`. Rebuilt from the archive every run. |
| `data/canon/findings.jsonl`, `repos.jsonl`, `links.jsonl` (silver) | **GENERATED — read-only** | Validated, normalised, de-duplicated. **Never hand-edit.** This is the derived view §11.1 asks for. |
| `canon.sqlite`, `snapshots/<version>/*.parquet`, optional RDF Turtle | **GENERATED — read-only** | Rebuilt from JSONL on every change. Binary/diff-unfriendly by design; JSONL remains the source of truth. |
| Reference pages, `MASTER-RESEARCH-TABLE.md`, published confidence labels, `data/review/duplicates.csv`, `CHANGELOG`, certification badge | **GENERATED — read-only** | Generated from the validated canon or from sources. Hand-editing guarantees the desynchronisation JOHARI §2 already recorded (2,821 lines vs 2,783 source lines). |
| `evidence/report.json` / `.md` (N03) | **GENERATED — gate evidence** | Raw resolver + rubric output. Distinct from canon state; see §3.1 on `content_hash` vs `source_cell_sha256`. |

> **One-line invariant:** the archive is the only thing humans edit; every other file is a rebuildable function of it. If a generated file can be edited without the next build overwriting that edit, the canon has failed.

---

## 1. Baseline and row-level guarantees

Recorded at Stage 0 (`fs-12.md` §5 step 1) in `docs/canon-baseline.md` so every later build can prove no row was lost:

| Corpus | Count | Canonical record type |
| --- | ---: | --- |
| Psychology findings | 627 (25 domains) | `finding` |
| Research repo entries | 1,566 (50 paths / 150 practices) | `repo_entry` |
| Source files (all areas) | 78 | archive provenance |
| Psych audit | 154/154 re-verified; ~473 unsampled | `audit_verdict` + honesty note |
| Research audit | 96.4% certified, 0 FAIL, 112 WEAK | `audit_verdict` + honesty note |
| Known duplicates | ~15 load-bearing findings re-researched 3–5× | alias rows, never deleted |

**Guarantees this pipeline gives (and the limits it does not cross):**

- **Idempotent:** same archive + same pinned versions + same frozen constants ⇒ byte-identical outputs. Verified by rebuilding twice into a clean directory and comparing a sha256 manifest.
- **Explicit contracts:** `additionalProperties: false` and closed enums; schema drift fails the build, never silently corrupts.
- **Deliberate nulls:** every required field is present; optional nullable fields (`duplicate_of`, `mechanism`, `licence`) have a documented meaning. No implicit null reaches publication.
- **Soft deletes only:** an alias is `duplicate_of` + `resolution: retired`, never a removed archive row. `supersedes` carries the replacement chain.
- **Audit columns:** `source_provenance.ingested_at` + `last_verified` + `resolved_at` + `source_provenance.file` cover created/updated/deleted/source-system semantics inside the closed schema; no new field may be added without a contract amendment (§2.4).
- **Row-level data quality:** a build-time `dq_scores` view in the gold layer (§2.4), not a field in the canon.

---

## 2. Exact canonical record schema

### 2.1 Finding — `schemas/finding.schema.json`

All §11.1 fields are present. `confidence` (closed three-value enum) is deliberately separate from `source_confidence_label` (verbatim original): this is how inconsistent labels are fixed **without destroying evidence**. Verbatim from `fs-12.md` §3.2.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://humanuxui.org/schemas/finding.schema.json",
  "title": "HUMANUXUI canonical finding",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "id", "canon_version", "domain", "title", "claim",
    "evidence", "confidence", "replication_status", "verb_tags",
    "vision_clauses", "design_implication", "audit_verdict",
    "last_verified", "content_hash", "source_provenance"
  ],
  "properties": {
    "id": { "type": "string", "pattern": "^[A-Za-z0-9-]+-F[0-9]{2,}$", "examples": ["P09-F11"] },
    "canon_version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
    "domain": { "type": "string", "examples": ["P09-cognitive-load"] },

    "title": { "type": "string", "minLength": 3 },
    "claim": { "type": "string", "minLength": 20 },

    "evidence": {
      "type": "array", "minItems": 1,
      "items": {
        "type": "object", "required": ["kind", "locator"],
        "properties": {
          "kind": { "enum": ["DOI", "URL", "ISBN", "BOOK"] },
          "locator": { "type": "string", "minLength": 4 },
          "resolves": { "type": "boolean" },
          "resolved_at": { "type": "string", "format": "date" }
        },
        "additionalProperties": false
      }
    },

    "confidence": { "enum": ["HIGH", "MEDIUM", "LOW"] },
    "source_confidence_label": { "type": "string", "examples": ["MEDIUM-HIGH"] },
    "confidence_note": { "type": "string" },

    "replication_status": {
      "enum": ["META_ANALYSIS", "REPLICATED", "SINGLE_STUDY", "CONTESTED",
               "FAILED_REPLICATION", "ESTABLISHED_MYTH_CORRECTION", "NOT_APPLICABLE"]
    },
    "verb_tags": {
      "type": "array", "minItems": 1, "uniqueItems": true,
      "items": { "enum": ["think", "feel", "act", "react", "interact", "behave"] }
    },
    "vision_clauses": {
      "type": "array", "minItems": 1, "uniqueItems": true,
      "items": { "enum": ["human-first", "anti-surveillance-local-first",
                          "open-source", "challenge-dogma", "no-recycled-recipes",
                          "hundred-x-improvement", "elegance-and-delight"] }
    },
    "design_implication": { "type": "string", "minLength": 20 },

    "audit_verdict": {
      "enum": ["CONFIRMED", "PARTIAL", "DOWNGRADED", "DEPRECATED"]
    },
    "last_verified": { "type": "string", "format": "date" },

    "canonical_owner": { "type": "boolean", "description": "true if this row owns the consolidated finding" },
    "duplicate_of": { "type": ["string", "null"], "description": "canonical id when this row is an alias" },
    "evidence_key": { "type": "string", "format": "uuid" },
    "supersedes": { "type": "array", "items": { "type": "string" } },
    "content_hash": { "type": "string", "pattern": "^sha256:[0-9a-f]{64}$" },

    "source_provenance": {
      "type": "object",
      "required": ["file", "table_row", "ingested_at"],
      "properties": {
        "file": { "type": "string" },
        "table_row": { "type": "integer", "minimum": 1 },
        "line_no": { "type": "integer", "minimum": 1 },
        "ingested_at": { "type": "string", "format": "date-time" }
      },
      "additionalProperties": false
    }
  }
}
```

**Worked example — the folklore flag that must never be silently merged away** (`fs-12.md` §3.2):

```json
{
  "id": "P09-F04",
  "canon_version": "1.0.0",
  "domain": "P09-cognitive-load",
  "title": "Chunking — and the 7±2 folklore flag",
  "claim": "Miller's 1956 paper is about recoding into chunks, not a design law that interfaces must contain seven items; Miller called the convergence of sevens a pernicious Pythagorean coincidence.",
  "evidence": [
    { "kind": "DOI", "locator": "10.1037/h0043158", "resolves": true, "resolved_at": "2026-11-28" },
    { "kind": "DOI", "locator": "10.1037/a0039035", "resolves": true, "resolved_at": "2026-11-28" }
  ],
  "confidence": "HIGH",
  "source_confidence_label": "HIGH — for the original and the retrospective",
  "confidence_note": "The folklore claim is false; treat any source quoting 'Miller says 7 items on a screen' as unreliable.",
  "replication_status": "ESTABLISHED_MYTH_CORRECTION",
  "verb_tags": ["think"],
  "vision_clauses": ["challenge-dogma", "human-first"],
  "design_implication": "Group by meaning, not by item count; never justify a design by 7±2.",
  "audit_verdict": "CONFIRMED",
  "last_verified": "2026-11-28",
  "canonical_owner": true,
  "duplicate_of": null,
  "evidence_key": "5c1f0e58-8b4f-5f2a-9d6c-2f0a1b3c4d5e",
  "supersedes": [],
  "content_hash": "sha256:2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
  "source_provenance": {
    "file": "psychology-research/P09-cognitive-load.md",
    "table_row": 4, "line_no": 23, "ingested_at": "2026-11-29T00:00:00Z"
  }
}
```

### 2.2 Repo entry — `schemas/repo-entry.schema.json`

The paths tables carry five columns; the canon adds identity, audit state and licensing so the 1,566 entries stop being anonymous table rows. Verbatim from `fs-12.md` §3.3.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://humanuxui.org/schemas/repo-entry.schema.json",
  "title": "HUMANUXUI canonical repository entry",
  "type": "object",
  "additionalProperties": false,
  "required": ["id", "canon_version", "repo", "canonical_url", "path", "practice",
               "summary", "vision_contribution", "link_status", "audit_verdict",
               "verified_at", "enabler_only", "source_provenance"],
  "properties": {
    "id": { "type": "string", "pattern": "^REPO-[A-Za-z0-9-]+-[0-9]{2}\\.[0-9]+[a-z]?-[0-9]{4}$", "examples": ["REPO-R06-06.01-0001"] },
    "canon_version": { "type": "string" },
    "repo": { "type": "string", "examples": ["web-vitals"] },
    "canonical_url": { "type": "string", "format": "uri", "pattern": "^https://github\\.com/[^/]+/[^/]+/?$" },
    "path": { "type": "string", "minLength": 2, "examples": ["06"] },
    "practice": { "type": "string", "examples": ["6.1"] },
    "summary": { "type": "string", "minLength": 20 },
    "vision_contribution": { "type": "string", "minLength": 20 },
    "mechanism": { "type": ["string", "null"], "description": "named feature/API/format; null = honest enabler" },
    "enabler_only": { "type": "boolean" },
    "link_status": { "enum": ["HTTP_200", "HTTP_404", "REDIRECT_CANONICALISED", "UNVERIFIED"] },
    "audit_verdict": { "enum": ["PASS", "WEAK", "FAIL", "QUARANTINED"] },
    "licence": { "type": ["string", "null"] },
    "archived": { "type": "boolean", "default": false },
    "verified_at": { "type": "string", "format": "date" },
    "evidence_key": { "type": "string", "format": "uuid" },
    "duplicate_of": { "type": ["string", "null"] },
    "content_hash": { "type": "string", "pattern": "^sha256:[0-9a-f]{64}$" },
    "source_provenance": {
      "type": "object",
      "required": ["file", "table_row", "ingested_at"],
      "properties": {
        "file": { "type": "string" },
        "table_row": { "type": "integer", "minimum": 1 },
        "line_no": { "type": "integer", "minimum": 1 },
        "ingested_at": { "type": "string", "format": "date-time" }
      },
      "additionalProperties": false
    }
  }
}
```

**Worked example — a verified entry from path 06, practice 6.1** (`fs-12.md` §3.3):

```json
{
  "id": "REPO-R06-06.01-0001",
  "canon_version": "1.0.0",
  "repo": "web-vitals",
  "canonical_url": "https://github.com/GoogleChrome/web-vitals",
  "path": "06",
  "practice": "6.1",
  "summary": "Small library that measures real Core Web Vitals (LCP, INP, CLS, TTFB, FCP) as users experience them.",
  "vision_contribution": "Turns speed-as-respect into a measurable human outcome per route.",
  "mechanism": "web-vitals JavaScript API / real-user metrics",
  "enabler_only": false,
  "link_status": "HTTP_200",
  "audit_verdict": "PASS",
  "licence": "Apache-2.0",
  "archived": false,
  "verified_at": "2026-11-28",
  "evidence_key": "7a2b1c34-9d8e-5f60-b1a2-3c4d5e6f7081",
  "duplicate_of": null,
  "content_hash": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
  "source_provenance": {
    "file": "research/paths-06-10.md",
    "table_row": 1, "line_no": 17, "ingested_at": "2026-11-29T00:00:00Z"
  }
}
```

### 2.3 Vocabulary to ratify before first release

`schemas/VOCABULARY.md` must ratify, and CI must validate membership of:

- six verbs: `think`, `feel`, `act`, `react`, `interact`, `behave` (00-spec line 44);
- confidence: `HIGH` / `MEDIUM` / `LOW` with the 00-spec definitions (replicated foundational / context-dependent-contested / preprint-single-study-debated) — **plus the compound-label rule of §3.3**;
- `audit_verdict`: findings `CONFIRMED|PARTIAL|DOWNGRADED|DEPRECATED`, repos `PASS|WEAK|FAIL|QUARANTINED` (do not conflate the two axes);
- `replication_status` and `link_status` closed enums as written above;
- **reconcile `vision_clauses` (the 7 proposed values in §2.1) against the ADR-ratified V1–V9 clause index from `fs-22.md`** before release. The ADR §D4 open conditions say V1–V9 is ratified; `fs-12.md` §7 flags its seven theme names as *unratified proposals*. Both cannot be the live vocabulary. Decide one canonical list, record the mapping, validate every record against it.

### 2.4 Audit semantics inside a closed schema (do not add fields casually)

`additionalProperties: false` means adding `created_at`/`updated_at`/`deleted_at`/`source_system` is a **contract amendment**, not a code change. The equivalent semantics are already present and must be used instead:

| Standard audit need | Existing field | Meaning |
| --- | --- | --- |
| created_at | `source_provenance.ingested_at` | first ingestion of this source row |
| updated_at | `last_verified` / `evidence[].resolved_at` | dated re-verification or resolver refresh |
| deleted_at (soft) | `duplicate_of` + `finding_duplicate.resolution = 'retired'` | retired canonically, archive row retained |
| source_system | `source_provenance.file` | exact archive file and row/line |
| row-level DQ score | **gold-layer `dq_scores` SQLite view, computed at build** | `finding_id, checks_passed, checks_total, dqs (0..1), computed_at` — derived, never stored in canon |

If a genuine need for a new field appears, follow ADR §Amendment procedure: bump `canon_version` (semver), re-validate all rows, regenerate snapshots, and record the displaced field arrangement in §Alternatives.

---

## 3. Stable IDs, determinism, confidence normalisation, dedup, cross-references

### 3.1 ID families and the hash contract

| ID | Scheme | Example | Rule |
| --- | --- | --- | --- |
| Finding human ID | `<domain>-F<nn>`; pattern `^[A-Za-z0-9-]+-F[0-9]{2,}$` | `P09-F11` | Primary key in pages and cross-links. Domain prefix normalised to `P01…P25` by T0.5 (`P01-cognitive-architecture`→`P01`, `P12-neurodiversity`→`P12`, `p16-…`→`P16`). Never re-number an existing finding. |
| Repo human ID | `REPO-<path>-<practice>-<seq4>`; pattern `^REPO-[A-Za-z0-9-]+-[0-9]{2}\\.[0-9]+[a-z]?-[0-9]{4}$` | `REPO-R06-06.01-0001` | `seq4` is the 1-based row order within the practice, zero-padded; stable under T0.5 cross-ref rewrite. |
| Evidence key | **UUIDv5** (RFC 9562) over `lowercased DOI` or `canonical URL` in a repo-defined namespace UUID | `5c1f0e58-8b4f-5f2a-9d6c-2f0a1b3c4d5e` | Deterministic: same evidence ⇒ same key on every rebuild. Generate the namespace UUID **once** (`uuidgen`), check it in, freeze it. Never use UUIDv4 (non-reproducible) or UUIDv1 (leaks MAC). SHA-1 in v5 is fine for non-adversarial name namespaces. |
| Audit event ID | UUIDv7 (RFC 9562) | — | Time-ordered audit/verification events only. **Not** a canon key — wall-clock order must never affect record identity. |
| Content hash | `sha256:` + 64 hex | `sha256:2cf24d…` | Identity of the row's semantic content; used by CI to detect edits. **N04 implementation rule:** hash the canonical JSON of the record (sorted keys, compact separators, NFC, UTF-8) **excluding** `content_hash` itself, `source_provenance.ingested_at`, `canon_version`, and resolver state (`evidence[].resolves`, `evidence[].resolved_at`). Rationale: a re-run on another day or a resolver refresh must not look like a human edit. Resolver-state changes are recorded by the N03 gate (`evidence/report.json`, which separately carries `source_cell_sha256`); do not conflate the two hashes. Ratify this rule in T1.1 before computing hashes. |
| IRIs (optional RDF export) | `https://humanuxui.org/id/<stable-id>` | `hux:P09-F11` | **Proposed identifiers, not live pages.** Register the domain at A-05; until then they are names, not fetchable sources. |

**Determinism rules (all five are mandatory):**

1. UUIDv5 from frozen namespace + normalised locator; recompute and assert equality on every build.
2. Emit JSONL lines **sorted by `id`** (byte order), independent of directory traversal order.
3. `content_hash` covers semantic fields only (above).
4. No wall-clock dependence anywhere except explicitly recorded audit dates (`last_verified`, `resolved_at`, `ingested_at`, `decided_at`) — and those are inputs, not ordering keys.
5. Zero `evidence_key` collisions in a clean build; a collision aborts the build and goes to human review (fs-12 §6 watch signal).

### 3.2 Deterministic dedup algorithm (five steps, fs-12 §3.4)

1. Compute `evidence_key = UUIDv5(namespace, lowercased DOI or canonical URL)`.
2. Group rows sharing an `evidence_key` **or** a normalised claim fingerprint. Fingerprint = NFC → casefold → collapse whitespace → strip leading/trailing punctuation, token order preserved (never token-sort: "A causes B" ≠ "B causes A"). The fingerprint is a **candidate generator only** — it writes a proposed pair to `data/review/duplicates.csv`; it never merges anything by itself.
3. Assign one `canonical_owner` per domain using the named owners already decided by the psychology report: Fitts → `P08`, Hick–Hyman → `P08`, 7±2 → `P01-cognitive-architecture`, dark patterns → `P07`. Where a new group has no named owner, tie-break deterministically by lowest `id`, then present it for human decision.
4. Convert every other row to an alias with `duplicate_of`, `resolution` (`evidence-owner|cross-link|retired`), and a `finding_duplicate` edge. **Keep it in the archive** — retired means soft-deleted from canon, not erased from history.
5. Require a **human approval commit** for every alias. Never auto-retire a finding. This is the same "no self-certification" rule the audits enforce (JOHARI §1).

Expected output of T1.1: ~15 duplication pairs, each with one owner and cross-links; archive rows still total 627/1,566. Rebuilds never re-decide an alias — decisions are committed input, not recomputed output.

### 3.3 Confidence-label normalisation (exact)

Problem (§10.2 of the psych final report): "~15 load-bearing findings re-researched 3–5× with **inconsistent confidence labels**"; `00-spec` defines only three tiers, but source cells contain values such as `MEDIUM-HIGH` (P09 finding 12). Rule:

1. Copy the raw source string **verbatim** into `source_confidence_label`. This preserves evidence and makes the transformation auditable.
2. Examine the leading tier token(s), case-insensitive, allowing `-`, `/`, ` — ` between them.
3. **One tier found** ⇒ `confidence` = that tier. A trailing caveat ("HIGH — for the original and the retrospective") is *qualifier text*, not a second tier: it stays in the label, `confidence_note` is optional.
4. **Two or more tiers found** ⇒ `confidence` = the most conservative tier (`LOW < MEDIUM < HIGH`), and `confidence_note` = `Normalised from compound source label "<raw>"; conservatively downgraded to <TIER>.` Example: `MEDIUM-HIGH` → `confidence: "MEDIUM"` + preserved label + note. Conservative-by-default prevents a badge from overstating evidence.
5. **No recognisable tier** ⇒ `confidence` is unresolved → **quarantine**, fail the build. Never guess, never default to HIGH, never fail open.
6. `audit_verdict` is a **separate axis**. A downgrade from a failed replication (e.g. `P21` f17 night-mode) is `audit_verdict: DOWNGRADED`, not a rewritten confidence label. Preserve the contested label in public copy (psych §11.2 item 8).
7. Publish **only** the normalised `confidence`; never re-derive labels from prose. The seven-value enum and the compound rule are proposals from `fs-12.md` §7 until ratified in `schemas/VOCABULARY.md` (§2.3).

### 3.4 Cross-reference preservation

Four mechanisms, all regenerated from JSONL — none hand-maintained:

```sql
CREATE TABLE finding_path (
  finding_id   TEXT NOT NULL REFERENCES findings(id),
  path_id      TEXT NOT NULL,          -- '06', '09', ...
  practice_id  TEXT,                   -- '6.1', ...
  link_kind    TEXT NOT NULL CHECK (link_kind IN ('supports','informs','warns')),
  PRIMARY KEY (finding_id, path_id, practice_id, link_kind)
);

CREATE TABLE finding_duplicate (
  alias_id     TEXT NOT NULL REFERENCES findings(id),
  canonical_id TEXT NOT NULL REFERENCES findings(id),
  resolution   TEXT NOT NULL CHECK (resolution IN ('evidence-owner','cross-link','retired')),
  decided_by   TEXT NOT NULL,
  decided_at   DATE NOT NULL
);

CREATE TABLE practice_repo (
  practice_id  TEXT NOT NULL,
  repo_id      TEXT NOT NULL REFERENCES repos(id),
  PRIMARY KEY (practice_id, repo_id)
);
```

The same edges become RDF triples (optional export) with IRIs from the stable IDs:

```turtle
@prefix hux: <https://humanuxui.org/id/> .
@prefix huxp: <https://humanuxui.org/prop/> .
hux:P09-F11  huxp:supports  hux:path-06-practice-6.3 ;
             huxp:auditVerdict "CONFIRMED" ;
             huxp:canonicalOwner true .
hux:P09-F22  huxp:supersedes  hux:P01-cognitive-architecture-F07 .
```

Additional preservation rules:

- `supersedes: []` on a finding carries the replacement chain after a re-key or retirement; `duplicate_of` points from alias to owner; both feed the generated CHANGELOG.
- `source_provenance.file` + `table_row` + `line_no` point back to the exact archive row, so every canon row is traceable to its source (lineage requirement).
- T0.5 `filename_map` is a checked-in old→new mapping; cross-references are rewritten both directions (`P01…P25`, `fs-01…fs-26`) and the old name stays resolvable through the map. Link-check must report 0 failures.
- `MASTER-RESEARCH-TABLE.md` is regenerated from sources by T0.6 — never edited by hand; 2,821 lines must match the 2,783 source lines concatenation plus generated headers.
- An alias row keeps its own `evidence` and `source_confidence_label`; consolidation never prunes its evidence list.

---

## 4. ETL order of operations — Markdown tables → JSONL → SQLite/Parquet

Toolchain pinned in `requirements.lock` (ADR §D1 Stage 1 / C-03): **Python 3.15.2**, **markdown-it-py 4.3.0**, **Pydantic 2.x** (v2.14.4 at research time; **licence not verified — O-01/F-01: confirm before redistribution**), `jsonschema`/Ajv 8.20.0 for 2020-12, **DuckDB 2.0.1** and **Polars 2.2.0** for analysis, **SQLite 3.54.1** (`@sqlite.org/sqlite-wasm@3.54.1-build1`), **Apache Arrow/Parquet 26.0.1**, jq 1.8.2 / yq 4.54.3, `just` 1.59.0 + `mise` 2026.11.14, MkDocs NG 1.11.3 + NG Material 9.8.2 at first publish. **Never** pre-release runtimes (Python 3.16, Node 27, Eleventy 4 alpha).

```
25 domain .md + 10 paths .md   (ARCHIVE — immutable, human-edited)
             │  markdown-it-py GFM parser, keyed by section heading (#14)
             ▼  raw rows w/ source_file + line_no
   data/archive/*.jsonl        (BRONZE — raw, append-only in shape, rebuilt from archive)
             │  Pydantic v2 validation + normalisation (#4/#3)
             ▼  closed enums, ISO-8601 dates, NFC, DOIs lowercased, confidence normalised
   canonicalise → evidence_key = UUIDv5(namespace, DOI|URL) (#10)
             │  dedup, one owner per domain, human approval commit
             ▼
   findings.jsonl · repos.jsonl · links.jsonl   (CANON / SILVER)
             ├── canon.sqlite (FK ON)  +  snapshots/<version>/*.parquet  +  dq_scores view
             ├── reference pages (MkDocs NG) + MASTER-RESEARCH-TABLE.md  (GOLD)
             └── CI gates: schema · resolver (T1.2/N03) · content_hash diff
```

**Operations, in strict order:**

| # | Operation | Input → output | Task | Gate |
| --- | --- | --- | --- | --- |
| 0 | **Precondition.** Confirm GATE-0 green: unchanged first commit, normalised filenames, corrected corpus, MASTER generator exists. Freeze baseline counts (§1) in `docs/canon-baseline.md`. | archive → baseline | T0.2/T0.5/T0.6/T0.7 | GATE-0 raw output on board |
| 1 | **Contract before code.** Check in both JSON Schemas (dialect 2020-12 pinned), `VOCABULARY.md` with enums + frozen namespace UUID + filename map. CI regenerates schema from Pydantic models and fails on drift. | — → `schemas/` | T1.1 | schema self-validation passes |
| 2 | **Parse.** markdown-it-py GFM pipe-table parser keyed by heading; 7-column finding tables, 5-column repo tables. Record `source_file`, `table_row`, `line_no`. **Never regex-scrape raw Markdown.** Header drift aborts. | `.md` → `data/archive/*.jsonl` | T1.1 | parsed row counts = baseline |
| 3 | **Normalise.** Pydantic v2 `TypeAdapter`; NFC text, ISO-8601 dates, lowercase DOIs, canonical URLs, confidence per §3.3, domain/filename per T0.5 map. Nulls handled by explicit rules; unresolvable → quarantine, no fail-open. | bronze → typed dicts | T1.1 | 20-entry sample validates (T1.1 DoD) |
| 4 | **Canonicalise.** Assign human IDs (§3.1), compute `evidence_key` (UUIDv5) and `content_hash` (§3.1). Assert 0 collisions. | typed → keyed rows | T1.1 | recomputation equality test |
| 5 | **Dedup + human gate.** §3.2 five steps; write `data/review/duplicates.csv`; reviewed commit sets `canonical_owner`/`duplicate_of`/`resolution`. | keyed → deduped | T1.1 | ~15 pairs, one owner each, archive intact |
| 6 | **Evidence gate (downstream).** Cached resolver Crossref → OpenAlex → Europe PMC/PubMed; compare **title + author surnames + year**; `MATCH/MISMATCH/NOT_FOUND/NO_MACHINE_ID`; negative controls; `(PASS+0.5×WEAK)/total ≥ 0.80`; ≥3 random findings/file; independent auditor. Never "HTTP 200 means true". | canon → `evidence/report.*` | T1.2 / N03 | `just verify` exit 0 with raw output |
| 7 | **Emit canon (silver).** Validate every record against the schema (`additionalProperties: false`), then write sorted, UTF-8/NFC, one JSON object per line: `findings.jsonl`, `repos.jsonl`, `links.jsonl`. A finding with no `evidence` item cannot be published. | deduped → JSONL | T1.1, re-run at T1.2 | schema validation output pasted to board |
| 8 | **Derived stores (gold).** Regenerate `canon.sqlite` with `PRAGMA foreign_keys=ON` and the §3.4 tables; emit `snapshots/<canon_version>/*.parquet` via Arrow; compute `dq_scores`; optional Turtle export. **Never hand-edit; rebuild from JSONL every time.** | JSONL → SQLite/Parquet | T1.1 (stores), T1.5 (CI) | DuckDB reads both; FK orphans = 0 |
| 9 | **Publication.** MkDocs NG 1.11.3 + NG Material 9.8.2, `mkdocs build --strict`, zero content rewrite, no CDN/analytics; frontmatter validated at build; pages generated from the validated canon. Regenerate `MASTER-RESEARCH-TABLE.md`. Astro/Eleventy stay deferred (C-01). | canon → pages | T1.6 | strict build green; page counts = canon counts |
| 10 | **Gate + release.** `just verify` (schema + resolver cache + content_hash diff); any edited row triggers re-resolution and human spot-check; tag `canon-v1.0.0`; publish certification line with **date + sample size + "unsampled not re-audited"**; changelog from `supersedes`/`duplicate_of`. | all → release | T1.5, T1.9 | badge never outruns evidence |
| 11 | **Steady state.** Quarterly replication/watch review updates `audit_verdict` + `last_verified`; new finding requires primary source, confidence/caveat, folklore status, named vision clause. Rebuild everything. | review → canon v1.0.n | T1.10, T2.10 | signed quarterly review |

Steps 0–5 and 7–8 are T1.1; step 6 is T1.2/N03. The split matters: **T1.1 proves structure and identity; T1.2 proves truth.** Do not merge them into one "it validates" button.

---

## 5. How the derived view is regenerated on every change

1. **Trigger set** — any of: archive `.md` content change, schema change, `VOCABULARY.md` change, `filename_map` / namespace change, `duplicates.csv` decision change, tool-version bump. A published-page edit is *not* a trigger — pages are outputs.
2. **Full deterministic rebuild, not a patch.** `just canon` runs steps 2→8 into a temporary directory, validates, then **atomically swaps** `data/canon/`, the SQLite file and the snapshot directory. No partial writes; an aborted build leaves the last good canon in place.
3. **Idempotency proof.** Run twice from clean; compare a sha256 manifest over every generated file. Any difference is a determinism bug (wall-clock leak, unsorted emission, random UUIDv4) — fail the build.
4. **Hand-edit detection.** CI runs the rebuild and asserts `git diff --exit-code data/canon` (and derived dirs). A hand-edited generated file is overwritten by the rebuild and detected as a diff → build fails. This is what actually enforces "generated, not authoritative".
5. **Change targeting.** `content_hash` diff identifies exactly which rows changed; only those go to resolver re-check and ≥3-per-file human spot-check. A resolver-state-only change is logged by N03, not treated as a content edit (§3.1).
6. **Count invariant after every rebuild:** archive rows = 627 findings / 1,566 repos (unchanged); live canon rows = baseline − declared aliases; links edges have no orphans. An unexplained count change fails the build (fs-12 §5 step 4; JOHARI §2 MASTER-table desync).
7. **Reviewable diff.** Generated files are committed with the source change; reviewers read the JSONL diff (sorted, one row per line) and the decidable alias table. Binary artefacts are never reviewed as diff — they are reproduced.
8. **Versioning.** Bump `canon_version` on schema/vocabulary change or alias decision; a quarterly `audit_verdict` refresh is a patch release with a new snapshot, so a certification badge always points to a reproducible artefact.

---

## 6. Validation checklist — paste raw output to the task board

A checklist item is green only when its **command output** is attached; "looks right" is not a pass (N01 §0). All items are T1.1's DoD unless marked.

**Contract and structure**
- [ ] `schemas/finding.schema.json` and `repo-entry.schema.json` validate themselves under `https://json-schema.org/draft/2020-12/schema`; `$id`/dialect pinned; `additionalProperties: false` present on all objects.
- [ ] A 20-entry sample validates end-to-end (T1.1 DoD), and the full 627/1,566 rows validate with `0` schema errors.
- [ ] `VOCABULARY.md` ratified: six verbs, three confidence tiers + compound rule, audit-verdict enums, and `vision_clauses` reconciled with the ADR's V1–V9 index (§2.3).
- [ ] No nullable field used as "unknown": `duplicate_of`, `mechanism`, `licence` each have a documented null meaning.

**Counts, lineage, determinism**
- [ ] Archive row counts unchanged: 627 findings, 1,566 repos, 25 domains, 50 paths, 78 source files; `git diff` on archive content is empty except the reviewed T0.5 rename commit.
- [ ] Every canon row has `source_provenance.file` + `table_row` + `line_no` resolving to its archive row.
- [ ] Two clean rebuilds produce byte-identical output (sha256 manifest diff = empty).
- [ ] Every `evidence_key` recomputes identically; 0 collisions; IDs match their regexes; UUIDv4/v1 used nowhere in canon keys.
- [ ] `content_hash` recomputes identically and excludes resolver state + `ingested_at` (§3.1); N03's `source_cell_sha256` is not conflated with it.

**Evidence, confidence, dedup**
- [ ] Every finding has ≥1 `evidence` item with a locatable DOI/URL/ISBN/BOOK; empty evidence ⇒ publish-blocked.
- [ ] `confidence ∈ {HIGH,MEDIUM,LOW}` only; 0 compound labels leaked; every compound source has `source_confidence_label` preserved + `confidence_note`; 0 unrecognised labels (quarantined, not guessed).
- [ ] All 7-column finding / 5-column repo headers matched; 0 dropped rows; 0 regex-scraped cells.
- [ ] `data/review/duplicates.csv` lists ~15 pairs; each has one `canonical_owner` with `duplicate_of: null`, every alias points to a real owner in the same build, `resolution` in enum, `decided_by`/`decided_at` present, human approval commit referenced.
- [ ] Archive retains every retired row; `supersedes` chain intact; no hard deletes.

**Derived stores and gates**
- [ ] `PRAGMA foreign_keys=ON`; 0 orphan edges in `finding_path`, `finding_duplicate`, `practice_repo` when read by DuckDB.
- [ ] Parquet snapshot readable by DuckDB; counts and confidence distribution equal the JSONL canon.
- [ ] `dq_scores` view present with a score for every finding (T1.1 addition, gold layer only).
- [ ] Resolver gate (T1.2/N03): 0 `MISMATCH`, `NOT_FOUND`/`NO_MACHINE_ID` quarantined, negative controls behaved as expected, `(PASS+0.5×WEAK)/total ≥ 0.80`, ≥3 random findings/file checked, independent auditor signed, no fail-open.
- [ ] `mkdocs build --strict` green; generated page counts = canon counts; `MASTER-RESEARCH-TABLE.md` regenerated and diff-clean against sources.
- [ ] Certification line prints score + date + sample size + "unsampled findings not re-audited" — no bare badge.

**Honesty / licence (do not skip)**
- [ ] Pydantic licence re-verified from the repo before redistribution (O-01/F-01); no unverified licence copied into NOTICE; T1.8 handles catalogue licences + PANAS/SUS/PERMA/CSAT attribution.
- [ ] `https://humanuxui.org/...` IRIs labelled *proposed* until a domain is registered (A-05); no claim they are live sources.
- [ ] This document's UUIDv5 and `content_hash` values are **illustrative placeholders**; real values must be generated by the ETL with the frozen namespace.

---

## 7. Honesty notes and open decisions

- No ETL proof-of-concept was run; the JSON Schemas are implementation-ready sketches, not executed code. Counts are quoted from the final reports and were not recounted here.
- The six-verb list, the seven `vision_clauses` values, and the `MEDIUM-HIGH → MEDIUM + note` rule are **proposals** from `fs-12.md` §7; they need ratification in `schemas/VOCABULARY.md` (and V1–V9 reconciliation) before `canon-v1.0.0`.
- The `content_hash` input definition (§3.1) and the fingerprint normalisation (§3.2) are N04 implementation rules needed to make the fs-12 algorithm deterministic; ratify them in T1.1 rather than discovering them mid-build.
- Pydantic v2 is retained as ETL modeller per the ADR, but its MIT licence claim was withdrawn (O-01/F-01). Confirm before shipping.
- MkDocs NG is the day-one publisher (C-01); Astro/Eleventy are deferred behind a real interactive-UI trigger. Proposals such as `llms.txt` v2.1 or WebMCP never become CI gates.
- The canon fixes duplication and labels — it does **not** fix the ~473 unsampled psych findings, the four HIGH gaps, or the missing invention layer. Do not let a green canon gate imply a validated doctrine.

**End of document (N04).** Hand-off: EE takes §0–§6 into T1.1 after GATE-0; the resolver half of step 6 is T1.2 (`03-evidence-gate.md`). Success looks like a byte-identical rebuild, ~15 reviewed aliases, zero schema errors, and a raw validation log on the board — not a claim that the corpus is now "complete".
