<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# HUMANUXUI Canon Vocabulary — working index (ratification record)

> **Status:** working index, ratified vocabulary. Source of authority: `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 §D1–D4 (ADR §3A: "this integration pass ratifies the V1–V9 clause index"), `HUMANUXUI-STRATEGY-BIBLE.md` §1.3/§6 action 1.1/§10.2, and `future-stack/research/fs-12.md` §3.2/§3.3.
>
> **Rule (custom recipe):** a stable ID or a frozen namespace is a promise. Never invent a vocabulary the ADR did not ratify. Every enum below is a **closed set** carried verbatim from `fs-12.md` §3; no token may be added, renamed or paraphrased without a new ADR. This file ratifies the vocabulary only — it generates no canon rows. The full 627-finding / 1,566-repo canon is rebuilt later by nedaktov-ops at the gate, not here.

---

## 1. Vision-clause index V1–V9 (ratified)

Working mapping from `HUMANUXUI-STRATEGY-BIBLE.md` §1.3. The ADR ratifies this index; the clause text is the founder's vision, not new wording.

| ID | Clause | Source line |
| --- | --- | --- |
| V1 | Humans first; technology is the servant | Vision 14, 26 |
| V2 | Open-source GitHub repo for designers | Vision 14 |
| V3 | Newest technology and tools, genuinely open | Vision 14, stack spec |
| V4 | Out-of-the-box; no recycled recipes | Vision 16 |
| V5 | "Holy shit this is impressive" | Vision 16 |
| V6 | Re-imagine interaction; make the impossible magical | Vision 16–18 |
| V7 | 100x improve what was good | Vision 16 |
| V8 | Never repeat what was bad; learn from it | Vision 16 |
| V9 | Understand disliked experience; challenge dogma | Vision 18, 20 |

### 1.1 Crosswalk to the schema's `vision_clauses` tokens

`finding.schema.json` carries the **closed seven-token enum** from `fs-12.md` §3.2. The crosswalk below is a many-to-one index only; it **does not add tokens** (V3 and V8 have no dedicated token and are expressed through existing ratified tokens). Nothing in a record may use a `Vn` string as a `vision_clauses` value.

| Schema token (ratified enum) | Vision clause(s) it indexes |
| --- | --- |
| `human-first` | V1 |
| `open-source` | V2, V3 |
| `no-recycled-recipes` | V4, V8 |
| `elegance-and-delight` | V5, V6 |
| `hundred-x-improvement` | V7 |
| `challenge-dogma` | V9 |
| `anti-surveillance-local-first` | V1 (local-control / anti-surveillance stance of the Vision Purpose) |

---

## 2. Six-verb tags (closed set)

From `psychology-research/00-spec.md` and `HUMANUXUI-STRATEGY-BIBLE.md` §3.2 item 4:

`think` · `feel` · `act` · `react` · `interact` · `behave`

`verb_tags` is non-empty, unique-valued, and admits no other verb. Known coverage gap (PSYCHOLOGY-FINAL-REPORT.md §10.2): `interact` is thinnest (~13/25) and `react` is scattered (~18/25) — recorded as a gap, never filled by inventing a seventh verb.

---

## 3. Confidence — closed enum and normalisation rule

Source: `psychology-research/00-spec.md` output contract; `fs-12.md` §3.2.

- `confidence` (closed enum): `HIGH` · `MEDIUM` · `LOW`.
- `source_confidence_label` (free string): the **verbatim** label from the source cell.
- `confidence_note` (free string): the caveat and, where normalised, the reason.

**Normalisation rule — `MEDIUM-HIGH → MEDIUM`, original preserved.** When a source cell carries a compound or off-enum label, map it into the closed enum and keep the original string in `source_confidence_label`; never rewrite or discard the source label.

| Source label | `confidence` | `source_confidence_label` | Worked case |
| --- | --- | --- | --- |
| `MEDIUM-HIGH` | `MEDIUM` | `MEDIUM-HIGH` | P09 finding 12, *Empirical expertise reversal (diagram + text)*, DOI `10.1518/001872098779480587` — "three experiments in one domain (electrical circuits)". Note records the one-domain caveat. |

This split is the deliberate fix for the corpus's inconsistent-confidence structural weakness: the enum gives one vocabulary; the preserved label keeps the evidence.

---

## 4. Audit-verdict enums (closed sets)

| Record | Field | Ratified values |
| --- | --- | --- |
| Finding | `audit_verdict` | `CONFIRMED` · `PARTIAL` · `DOWNGRADED` · `DEPRECATED` |
| Finding | `replication_status` | `META_ANALYSIS` · `REPLICATED` · `SINGLE_STUDY` · `CONTESTED` · `FAILED_REPLICATION` · `ESTABLISHED_MYTH_CORRECTION` · `NOT_APPLICABLE` |
| Repo entry | `audit_verdict` | `PASS` · `WEAK` · `FAIL` · `QUARANTINED` |
| Repo entry | `link_status` | `HTTP_200` · `HTTP_404` · `REDIRECT_CANONICALISED` · `UNVERIFIED` |
| Evidence gate | verdict | `MATCH` · `MISMATCH` · `NOT_FOUND` · `NO_MACHINE_ID` |

`MISMATCH ⇒ FAIL`. `NOT_FOUND` and `NO_MACHINE_ID` (and `QUARANTINED` repo rows) are quarantined: **quarantine ⇒ zero numerator**, denominator unchanged. Similarity threshold is Jaccard **0.80** (ratified, not 0.85). HTTP 200 is not truth; compare title + author surnames + year.

---

## 5. Frozen UUIDv5 namespace (a promise)

- Spec: **UUIDv5 per RFC 9562** (obsoletes RFC 4122; never v4/v1 as a canon key).
- Namespace: `5292f572-6c83-5f4c-a4d9-dd7e650089b6`.
- Derivation, done once: `UUIDv5(NAMESPACE_URL, 'https://humanuxui.org/schemas/canon-namespace')`. The literal is now **frozen** — never recomputed, re-seeded or changed; every rebuild must use the literal above.
- Name input: `lowercased DOI or canonical URL`. Rule: `evidence_key = UUIDv5(namespace, lowercased DOI or canonical URL)`.
- Human IDs (`P09-F11`, `REPO-R06-06.01-0001`) remain the primary key; `evidence_key` is the machine identity used for dedup. Same evidence ⇒ same key on every rebuild; 0 UUID collisions is a gate condition.

---

## 6. `content_hash` rule (distinct from `source_cell_sha256`)

Two hashes, two different inputs — deliberately never equal:

- `source_cell_sha256` = `sha256:` + hex of the **verbatim source table cell** exactly as it appears in the 78 archive files. Proves the archive cell survived unchanged.
- `content_hash` = `sha256:` + hex of the **canonicalised record content**: normalised `claim` + sorted evidence `locator`s + `confidence` + `audit_verdict` + `last_verified`. It is a rebuild artefact and changes when the canonicalised record changes, not when the source cell is reformatted.

Both are pinned to `^sha256:[0-9a-f]{64}$` in the schemas. A rebuild that makes them equal has conflated archive evidence with derived content and fails review.

---

## 7. Duplicate register — ~15 pairs, one `canonical_owner` each (data committed later)

Source: PSYCHOLOGY-FINAL-REPORT.md §10.2 ("~15 load-bearing findings re-researched 3–5× with inconsistent confidence labels") and §11.1 item 2 (single evidence owner per domain: Fitts → `P08`, Hick–Hyman → `P08`, 7±2 → `P01-cognitive-architecture`, dark patterns → `P07`). The rows below are the **index of known duplications**, not canon data. `canonical_owner` is the ratified owning domain; the exact canonical finding ID is assigned by the dedup rebuild and confirmed by a human before publication. `human_approval` is `false` for every pair: no alias is retired or published without a reviewed, human-approved commit (fs-12.md §3.4 dedup algorithm stage 5). The archive keeps all rows (627 / 1,566 unchanged); aliases stay in the archive with `duplicate_of` set.

| # | Duplicated finding | Alias domain(s) (kept in archive) | `canonical_owner` domain | `human_approval` |
| ---: | --- | --- | --- | --- |
| 1 | Fitts's law | P01 | **P08** | `false` (pending) |
| 2 | Hick–Hyman law | P01, P09, P10 | **P08** | `false` (pending) |
| 3 | 7±2 / magical number seven (Miller chunking) | P09 f4 | **P01-cognitive-architecture** | `false` (pending) |
| 4 | Dark patterns | P02, P06, P11, P13, P16, P17, P24 | **P07** | `false` (pending) |
| 5 | Ego depletion / decision fatigue | P02 f20 | **P09** (preregistered null: f22) | `false` (pending) |
| 6 | Choice overload | P02, P08 | **P09** | `false` (pending) |
| 7 | Loss aversion | P05, P07, P11, P23 | **P02** | `false` (pending) |
| 8 | Anchoring | P05, P22 | **P02** | `false` (pending) |
| 9 | Cognitive Load Theory | P01, P13 | **P09** | `false` (pending) |
| 10 | Inattentional blindness | P01, P10, P15 | **P09** | `false` (pending) |
| 11 | Worked-example effect | P10, P18 | **P09** | `false` (pending) |
| 12 | Processing fluency | P03 f23 | **P09** | `false` (pending) |
| 13 | Broaden-and-build | P23, P25 | **P03** | `false` (pending) |
| 14 | PERMA / wellbeing | P06, P07, P10, P11, P13, P16, P17, P23 | **P21** | `false` (pending) |
| 15 | Aesthetic-usability effect | P23 f29 | **P03** (f23) | `false` (pending) |

Pairs 1–4 are explicitly ratified by PSYCHOLOGY-FINAL-REPORT.md §11.1; pairs 5–15 are cross-domain overlaps identified from the corpus for the dedup rebuild to confirm with the named human re-auditor. None is auto-retired.

---

## 8. Invariants a rebuild must hold

- Archive row counts remain **627** findings / **1,566** repo entries; dedup affects the canon view only.
- 0 schema errors on validation; **0 UUID collisions**; two clean rebuilds byte-identical.
- Every `confidence` ∈ closed enum; every off-enum original preserved in `source_confidence_label`.
- No finding without a resolvable DOI/URL; `MISMATCH ⇒ FAIL`; quarantine ⇒ zero numerator; fail closed (no `--skip-verification`).
- Generated `canon/`, `docs/generated/` and `MASTER-RESEARCH-TABLE.md` are rebuildable; hand-edits are a gate failure. AI review is advisory, never an approval.
