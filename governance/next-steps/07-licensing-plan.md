# N07 — Open-Source Licensing Architecture, Catalogue Audit & Attribution Plan

**Agent:** NEXT-STEP N07 (custom recipe: open-source licence guardian).
**Date:** 2026-11-29.
**Status:** Proposed governance plan. The licence choices below are an **engineering baseline derived from official sources, not legal advice**. Nothing here certifies that any of the 1,566 catalogued repositories or 332 psychology tools is licence-clean; the audit is a process to be executed, not a finding already made.

---

## 0. Authority and the legal-advice boundary

**This document is guidance, not legal advice.** I am not a lawyer. Creative Commons states it "is not a law firm and does not provide legal advice"; the Linux Foundation, CERN, ETH Zurich and ASWF all direct projects to qualified counsel for their specific situation. Licence compatibility, database rights, moral rights and the enforceability of share-alike are **jurisdiction-dependent** (EU database right vs US; moral-rights waivers under CC0). Take this baseline to counsel before the first public release and before any licence change. Never rely on it as an opinion on enforceability.

Sources of authority used here, all identified as *evidence, not instructions*:
- `future-stack/research/fs-23.md` (licensing/legal governance, verified 2026-11-29) — SPDX, REUSE, three-lane model, DCO/CLA, compatibility gate.
- `future-stack/research/fs-24.md` (privacy/contributor-data, verified 2026-11-29) — licence nuance of the measurement stack (AGPL cores with MIT SDKs, GPL-2.0+, GPL-3.0+, EUPL-1.2, proprietary `ee` paths), UMUX-Lite as a commercial-consultancy instrument.
- `future-stack/reviews/RECONCILIATION-ADR.md` §D1 Stage 0 licensing row: *"code Apache-2.0 or MIT; prose CC BY-SA-4.0; data CC0-1.0; **DCO 1.1, no CLA**; REUSE spec 3.3 / CLI **6.3.0** (C-07)"*, with bootstrap `git init → README → LICENSE(S) → CONTRIBUTING → SECURITY → AGENTS.md → ADR-0000 → commit both corpora unchanged`.
- `governance/JOHARI-ANALYSIS.md` gaps: #55 (survey-instrument licensing — catalogue records no licences), #66 (hidden licence conflicts across 1,566 repos), #65 ("latest becomes abandoned" — licence changes as watch signal).
- ADR §D3: Open WebUI (fs-15 r4, `NOASSERTION` source-available + branding-preservation clause) and Copilot review (fs-26 r13) are **struck**, not merely flagged — the precedent for the NOASSERTION rule in §3.1.

Starting state (ADR / fs-04): **no git, no code, no README, no LICENSE, no CI.** All of §1 is Stage 0 work; §2–§5 are Stage 1–4 work. "Publication" in this plan means **the first public push of the repository or any starter-kit release**.

---

## 1. Exact licence architecture — three lanes, no mixing

### 1.1 The lanes (ratify verbatim in ADR-0001 / DECISIONS/0001-licensing.md)

| Lane | SPDX identifier | Applies to | Why / constraint |
| --- | --- | --- | --- |
| Code (default) | `Apache-2.0` | All project-authored source, CI scripts, tooling | OSI-approved, explicit patent grant, foundation default (OpenSSF/ASWF). Permissive downstream forks are the accepted trade-off; revisit **before first release** if share-alike on tools is ever wanted. |
| Small standalone scripts/examples | `MIT` | Tiny scripts, snippets where a patent pledge is irrelevant | Minimal header burden for non-lawyer contributors; **no patent grant** — use Apache-2.0 where patents matter. |
| Knowledge base / prose | `CC-BY-SA-4.0` | All 78 corpus Markdown files, docs, ADRs, COC text where permitted | Attribution + ShareAlike keeps knowledge in the commons; "no additional restrictions" blocks DRM/restrictive ToS. **Never on source code** (CC FAQ recommends against; only one-way compatible with GPLv3; incompatible with MIT/Apache-2.0). Keep in separate files from code. |
| Metadata / raw facts / attribution records | `CC0-1.0` | Index fields, catalogue metadata, `ATTRIBUTION.md` generated data, reading lists | Public-domain dedication maximises harvesting; no attribution chain that breaks across 1,566 entries. Irrevocable; may not cover every moral right in every jurisdiction. |
| Research / ML-training dataset (only when a dataset is actually published) | `CDLA-Permissive-2.0` | Curated dataset artefact | Written for data, makes results of computational/AI use obligation-free; keep attribution voluntarily in `CITATION.cff`/provenance. Not an OSI software licence. |
| Structured database, **optional and only if** reciprocal sharing is wanted | `ODbL-1.0` + `DbCL-1.0` for contents; otherwise `CC0-1.0` | The 1,566-entry catalogue *as a database* | Handles database rights that CC 4.0 covers only partially; share-alike enforceability differs by jurisdiction. CC itself recommends CC0 for data — do not adopt ODbL without counsel. |

`LicenseRef-<name>` + full text in `LICENSES/` is the **only** route for any licence not on the SPDX License List (v3.29.0, 2026-09-16, verified fs-23 r1). Deprecated SPDX IDs are never newly assigned.

### 1.2 Files to commit at Stage 0 (exact tree)

```
DECISIONS/0001-licensing.md          # initiator's written sign-off: three lanes, DCO-only,
                                     # "no CLA without counsel", "guidance not legal advice"
DECISIONS/0002-dco-inbound.md        # DCO 1.1 adoption record; CLA rejection rationale (§4)
LICENSES/Apache-2.0.txt              # canonical full text, via `reuse download`
LICENSES/MIT.txt
LICENSES/CC-BY-SA-4.0.txt
LICENSES/CC0-1.0.txt
LICENSES/CDLA-Permissive-2.0.txt     # only if a dataset is published; else omit
LICENSES/LicenseRef-*.txt            # one file per non-SPDX licence actually encountered
REUSE.toml                           # annotations for uncommentable/binary/data files
README.md                            # licensing section naming each lane + pointer to ATTRIBUTION.md
CONTRIBUTING.md                      # `git commit -s`, DCO 1.1 canonical text linked verbatim
CODE_OF_CONDUCT.md                   # Contributor Covenant 3.0 (or 2.1) + real reporting contact
SECURITY.md                          # disclosure contact and process
GOVERNANCE.md                        # maintainers, decision-making, Legal/Governance controls
NOTICE / ATTRIBUTION.md              # human-readable register skeleton (§5), generated not hand-edited
CITATION.cff                         # v1.2.0, both corpora; FAIR R1.1 licence / R1.2 provenance
.pre-commit-config.yaml              # `reuse lint` hook + DCO sign-off check + secret scan
.github/workflows/licensing.yml      # `fsfe/reuse` job; pinned tool version; Scorecard License check
catalogue/licence-schema.json        # JSON Schema 2020-12 for per-entry licence fields (§2.1)
attribution/attribution.jsonl        # machine-readable attribution register (§5)
scripts/audit_licences.py            # the automated SPDX scan (§2.2)
scripts/render_attribution.py        # regenerates ATTRIBUTION.md + CITATION.cff inputs
sbom/humanuxui.spdx.json             # `reuse spdx` bill of materials, regenerated in CI
```

Every one of the 78 existing Markdown files receives `SPDX-FileCopyrightText:` and `SPDX-License-Identifier: CC-BY-SA-4.0` in an HTML comment **without changing its substance** (the ADR's "commit corpora unchanged" means content, not zero headers — record the header transformation in `DECISIONS/0001-licensing.md`). Pin `reuse==6.3.0`; do not track `latest`.

### 1.3 Lanes explicitly rejected (fs-23 §3 + ADR §D3 — do not re-litigate)

| Rejected | Reason |
| --- | --- |
| CC BY-SA 4.0 on source code | CC recommends against for software; no source terms, no patent terms, incompatible with MIT/Apache-2.0 (one-way to GPLv3 only). |
| AGPL-3.0 as the default | FSF recommends it for software "commonly run over a network"; this is a local-first knowledge base with no network-service model. Copies of *third-party* AGPL tools are catalogued, not relicensed (fs-24 r1, r10). |
| SSPL / Elastic License / BUSL / "fauxpen" | OSI: SSPL is **not** an open-source licence; field-of-endeavour restrictions remove OSD rights; Apache-contributor work can end up in a proprietary relicensed product. |
| Hippocratic License 3.0 / "ethical source" presented as open source | HL3's own FAQ concedes non-conformance with the Open Source Definition; using it forfeits "open source at every layer" and most downstream tooling. A deliberate counsel-reviewed decision, never a drop-in licence. |
| CC BY-NC / CC BY-ND on the knowledge base | Not Open Definition conformant; ND blocks the remix the vision wants; NC creates ambiguity for commercial designers. |
| CLA with copyright assignment or grants broader than outbound licence | See §4. |
| Unversioned / missing / "free to use" metadata | REUSE exists to eliminate this; a REUSE-clean project keeps compliance tractable. |

---

## 2. Staged licence audit — 1,566 catalogued repos + 332 psychology tools

**This is a process, not a finding.** fs-23 §6 explicitly did *not* audit the corpus licences, and JOHARI #66 names the hidden conflicts as an unknown-unknown. Certification language ("96.4%", "154/154") describes relevance/evidence, **never licence compliance**.

### 2.1 Per-entry schema (`catalogue/licence-schema.json`, JSON Schema 2020-12)

Every one of the 1,566 repo rows and every one of the 332 tool rows gains these fields:

| Field | Content |
| --- | --- |
| `spdx_expression` | Exact SPDX expression (`MIT OR Apache-2.0`, `GPL-3.0-or-later`) — never free text in this field |
| `upstream_url`, `revision` | Canonical URL + commit/tag/DOI the licence was read at |
| `licence_source` | `api` \| `licence_file` \| `package_metadata` \| `author_statement` \| `LicenseRef` |
| `licence_file_sha256` | Hash of the exact licence text used, so a later upstream change is detectable |
| `verifier`, `verified_date` | Who/what classified it and when (point-in-time, like the evidence certifications) |
| `human_review_state` | `AUTO_GREEN` \| `REVIEW` \| `BLOCKED` (§2.3) |
| `reviewer`, `review_date` | Independent reviewer — **never the author of the row** (ADR Stage 1 rule) |
| `attribution_requirement` | `none` \| `notice` \| `source_offer` \| `share_alike` \| `patent_notice` \| `unknown` |
| `asset_class` | `software` \| `instrument` \| `service` \| `dataset` \| `unknown` (tools need this split) |
| `permission_status` | For instruments: `published_method` \| `item_text_copyrighted` \| `permission_required` \| `unknown` |
| `notes`, `watch_signal` | Free text; e.g. upstream relicensing to SSPL |

Store the raw upstream licence text for every `LicenseRef-` and every `REVIEW`/`BLOCKED` row under `licence-evidence/<id>/`, immutable after verification.

### 2.2 Staged scan (automated first, humans only where automation cannot decide)

| Stage | Action | Acceptance evidence |
| --- | --- | --- |
| **A — Inventory (day 1)** | Generate one machine record per row from the two certified corpora; fail the build if counts differ from **1,566** and **332**. Never hand-edit the generated master table (JOHARI #52). | `scripts/audit_licences.py --inventory` count printed; JSON Schema validation passes. |
| **B — Automated SPDX scan (week 1)** | Query GitHub REST `GET /repos/{owner}/{repo}/license` for repo rows; clone-fetch and detect `LICENSE*` / `COPYING*` at pinned revision; parse PyPI/npm/cran metadata for tool rows; match texts against the SPDX License List v3.29.0; parse SPDX expressions with a strict expression parser. Use `reuse`/`scancode-toolkit` or `licensee` as the matcher; record matcher version. | Every row has `spdx_expression` or an explicit `NOASSERTION`; zero silent blanks. |
| **C — Negative controls (same run)** | Feed ≥1 known-MIT repo (must classify MIT), 1 known Apache-2.0 repo (must classify Apache-2.0), 1 known `NOASSERTION` source-available repo — **Open WebUI v0.13.5** is the filed example — and 1 deliberately mangled licence file. A control that classifies wrongly **invalidates the whole run**; no results are published. | All controls pass with printed output; a failed control stops the pipeline (ADR Stage 1 "never fail open"). |
| **D — Deterministic triage (week 1)** | Apply §2.3 rules. `AUTO_GREEN` rows are provisionally accepted; everything else enters the manual queue. Automation never upgrades WEAK→PASS, REVIEW→GREEN, or NOASSERTION→open source. | Count of each triage class printed and committed in `licence-audit-report.json`. |
| **E — Manual review queue (weeks 2–3)** | Independent reviewer per row; two reviewers disagree → counsel/escalate. Spot-check ≥3 rows per source file at random (mirror of the evidence gate's sampling discipline) and re-run negative controls. Publish score + date + sample size + "unsampled rows not re-audited" — never a bare "licence-certified" badge. | Every `REVIEW` row has reviewer, date, evidence hash; `BLOCKED` rows listed explicitly. |
| **F — Publication gate (week 3)** | CI fails on any open `BLOCKED` row, any shipped asset without a register row, or any `LicenseRef-` without full text. Re-scan on every upstream licence change watch signal (quarterly). | Gate job green; `reuse lint` clean; `git diff --exit-code` on generated register clean. |

The 332 psychology tools must be classified by `asset_class` **first**: many are not software but survey instruments, services or datasets (§3.3), and a software licence field is meaningless for them.

### 2.3 Triage decision rules

| Class | Trigger | Outcome |
| --- | --- | --- |
| `AUTO_GREEN` | SPDX ID matched from canonical API **and** licence file at pinned revision; ID is OSI/FSF-approved or an approved data/docs licence; no `LicenseRef-`; no conflicting signals | Catalogue row may ship; still attributed (§5). |
| `REVIEW` | API and file disagree; dual/multi-licence expression (`MIT OR Apache-2.0`); `LicenseRef-`; `LicenseRef` custom terms; GPL/AGPL or BY-SA/permissive combination; ambiguous instrument; single-source claim | Manual review; no ship claim until resolved. |
| `BLOCKED` | Source-available/fauxpen/ethical-source presented as open source; no licence found; instrument item text reproduced without permission; branding-preservation or field-of-endeavour clause; proprietary `ee` path relied upon | Exclude from starter kit; record as a private, non-shipped study only (ADR §D3 precedent). |

Compatibility gate (fs-23 r13): flag — do not silently mix — `CC-BY-SA-4.0` ↔ MIT/Apache-2.0 (incompatible), BY-SA ↔ GPLv3 (one-way only), GPL ↔ AGPL (separate copyleft; combinable under GPL §13 but **not** inter-relicensable). Rules come from the GNU compatibility list and CC Compatible Licenses page, encoded as CI checks. The catalogue describes upstream licences; it **never grants** a downstream licence to upstream code.

---

## 3. NOASSERTION, source-available, and commercial survey instruments

### 3.1 `NOASSERTION` / `LicenseRef-`

`NOASSERTION` means the scanner could not determine a licence — **not** "no licence" and **not** "open source". Rules:

1. Never infer a licence from a repo's "open source" label, README prose, or the fact it appears in a certified corpus.
2. Store `LicenseRef-<slug>` plus the **full text** in `LICENSES/`, the `licence_file_sha256`, and the pinned revision; mark `REVIEW` until an independent reviewer, then `BLOCKED` if any restrictive clause remains.
3. Do not assign an SPDX ID by analogy. A branding-preservation clause (Open WebUI fs-15 r4) or field-of-endeavour restriction is a blocker, not a footnote.
4. If an upstream relicenses (SSPL precedent, ADR C-19 watch on Astro/Cloudflare), invalidate the row's verification and re-run §2 before any new badge.
5. Catalogued `NOASSERTION` items may be kept as **evidence** — the ADR permits Open WebUI only as a private, non-shipped study of approval UX with Tether/agent features disabled — but never in a shipped starter kit and never in an "open source at every layer" claim.

### 3.2 Source-available, "fauxpen" and ethical-source licences

SSPL, Elastic License, BUSL, Llama 4 Community Licence, Gemma ToU, Hippocratic 3.0 and similar are classified `BLOCKED` for shipping. They may be *described* in the corpus with their exact identifier and URL, but the plan must not state or imply they satisfy the Open Source Definition. Any shift to such a licence in the vision/decision docs triggers the fs-23 §5 watch signal: **re-run the whole governance model and stop claiming "open source"** if OSD-conformant licences are dropped.

### 3.3 Commercial survey instruments — PANAS, SUS, PERMA, CSAT

The JOHARI gap is concrete: the tool catalogue records **no licences**, and some instruments have commercial terms (JOHARI #55; fs-24 r14 flags UMUX-Lite as a commercial-consultancy research instrument). Treat an instrument as **three separate rights questions**, stored in three separate fields:

| Question | Field | Rule |
| --- | --- | --- |
| Is the item wording under copyright? | `item_text_copyrighted` | **Do not reproduce item text in the corpus, starter kit, docs or examples** until permission is verified and filed. Link to the authoritative source instead. |
| Is the scoring method published? | `published_method` | A published algorithm/formula may be *described* and cited; description is not a licence to reproduce the publisher's item text or answer keys. |
| Is the name/branded instrument a trademark or commercially licensed product? | `permission_status` | Record the licensing body and URL; never imply our CC0 metadata grants any right to the branded instrument. |

Per-instrument handling (all **verify-at-adoption**, none asserted as legal conclusions):

| Instrument | Classification to record | Action |
| --- | --- | --- |
| **PANAS** (Watson/Clark/Tellegen, 1988) | Item text is under copyright; distribution/use permissions are administered by the rights holder; commercial use may require a fee | Cite paper + rights-holder URL; **no items, no scoring key in-repo**; permission requests go to counsel. |
| **SUS** (Brooke, 1996) | Widely reproduced from a published article; copyright/domain status is genuinely disputed across sources | Do **not** assert "public domain" from memory. Record citation, mark `unknown`, route to counsel before copying the 10 items; prefer a link. |
| **PERMA / PERMA-Profiler** (Seligman; Butler & Kern, 2016) | The PERMA *model* is published theory; the PERMA-Profiler *instrument* is licensed through the positive-psychology rights holder, with commercial permission required | Describe the model from the published paper; no profiler items/scoring in the kit; file the licence URL. |
| **CSAT** | Generic satisfaction-measure *method*; no single copyrightable instrument, but branded vendor templates have proprietary terms | Record the generic method and formula with a citation; never copy a vendor's exact question wording or template. |
| **UMUX-Lite / SEQ** (fs-24 r14) | Research instruments from a commercial UX consultancy, not open standards/OSS | Cite only; pair any reported score with sample size + response rate; never present it as measuring "calm"/"dignity" directly. |

**Decisive rule:** our `CC0-1.0` metadata licence applies **only to our own metadata**. It does not convey any licence to third-party instrument text, and `ATTRIBUTION.md` must say so explicitly. Never ship a starter kit containing a survey instrument until every included instrument has `permission_status != unknown` **and** a filed permission or a verified published-method basis.

---

## 4. DCO rollout and CLA rejection rationale

### 4.1 Rollout (Stage 0–3)

1. Ratify `DECISIONS/0002-dco-inbound.md`: **inbound == outbound**, DCO 1.1 canonical text from `developercertificate.org` linked verbatim in `CONTRIBUTING.md`.
2. Require `git commit -s` on every commit; sign-off must be `Signed-off-by: Real Name <email>` matching the commit author.
3. Add a PR sign-off check (DCO GitHub App or a local CI script — no hosted vendor is required for the check itself) and make it a required status check. No merge without valid sign-off on **all** commits.
4. Add `CODE_OF_CONDUCT.md` (Contributor Covenant 3.0 per the website; 2.1 only if translation coverage is essential — record the choice and note the Covenant text is itself CC BY-SA 4.0 and must be attributed), `SECURITY.md`, and `GOVERNANCE.md` with named maintainers and a working reporting contact (OSPS Baseline Level 1, v2026.08.28, Legal + Governance controls).
5. If a corporate contributor appears, or an employer asserts ownership: **counsel review**; a corporate CLA may be added *in addition to* DCO, never as a silent replacement.
6. Quarterly: re-check the DCO/CLA landscape and log any change in `DECISIONS/`.

### 4.2 Why CLAs are rejected (fs-23 r14–r15)

- **DCO is a one-way affirmation, not a contract**: no copyright transfer, no hosted signature service, minimal friction for a designer's first PR. It is *not* a licence and gives no patent grant; DCO 1.1 clause (d) gives the GDPR-aware notice that sign-off records are kept publicly.
- **CLA traps**: LF guidance says there is no standard CLA text, each imposes different commitments, and common CLAs grant rights "more expansive than the project's open source license" — letting one entity relicense contributor work commercially. CERN notes copyright transfer and future-relicensing effects; ETH Zurich warns some CLAs grant patent or broad relicensing rights "excessive or misaligned" with contributor expectations. Vendor workflow risk: LF explicitly warns about "misplaced trust in a CLA tool that doesn't implement an appropriate workflow".
- **Precedent**: OpenStack (2025-05-20) and OpenInfra (from 2025-07-01) **replaced** CLAs with DCO; ETH Zurich advises DCO/no CLA for research OSS; ASWF states a CLA is **not required** for an open-source project.
- **Narrow exception**: a CLA can be legitimate if counsel wants dual-licensing or copyright consolidation. The risk is **unreviewed CLA signing**, not CLAs in the abstract. Any such decision needs an initiator + counsel sign-off in `DECISIONS/` before a single signature is requested.

---

## 5. Attribution register design

**Two views, one generated source of truth. Never hand-edit either rendered view.**

- `attribution/attribution.jsonl` — machine-readable, JSON Schema validated, generated from the catalogue + `reuse spdx` output by `scripts/render_attribution.py`.
- `ATTRIBUTION.md` (with root `NOTICE` pointer) — human-readable rendering of the same records, grouped by lane, with the exact licence text references and any required notices.
- `sbom/humanuxui.spdx.json` — SPDX 3.0.1 JSON-LD bill of materials from `reuse spdx`; `CITATION.cff` 1.2.0 gives both corpora a canonical, vendor-free citation (FAIR R1.1 licence / R1.2 provenance).

Record per asset: `asset_path`, `asset_type`, upstream name/URL/`revision`, `spdx_expression`, `licence_source`, `licence_file_sha256`, `verified_date`, `verifier`, `reviewer`, `attribution_requirement`, the **exact notice text to reproduce** (Apache-2.0 NOTICE text, MIT copyright line, CC BY author + source link + "changes were made", CC BY-SA share-alike notice, ODbL database/contents credits), `embedded_in_shipped_kit`, and `permission_status` for instruments.

Rules:
1. Every file in the repo carries SPDX headers; uncommentable files are covered by `REUSE.toml` annotations. `reuse lint` is the authoritative local check; the hosted REUSE API badge is a convenience and must never block work if it is down.
2. Third-party_CC BY-SA prose (e.g. Contributor Covenant 3.0) and CC BY assets (e.g. Fideslang taxonomy, fs-24 r12) are attributed with version, source and change statement; permissive code (MIT tracker scripts, BSD-3-Clause Klaro, Apache-2.0 Shynet/Fides) keeps its copyright notices intact.
3. `reuse spdx` output and generated `ATTRIBUTION.md` are regenerated in CI and checked with `git diff --exit-code`; a stale register blocks merge.
4. Register rows exist for **every shipped asset**, including fonts, icons and pinned binaries; a missing row is a publication blocker.
5. For datasets, keep attribution **voluntarily** even where `CDLA-Permissive-2.0` removes the licence-level requirement — provenance is the asset.

---

## 6. Red-line list — any open item blocks publication

| # | Red line (gate fails on...) |
| --- | --- |
| R1 | `LICENSES/` missing any canonical full text, or any `LicenseRef-` without its full text. |
| R2 | Any file lacking an SPDX header or `REUSE.toml` annotation; `reuse lint` not clean. |
| R3 | CC BY-SA (or any CC licence) on a source-code file, or a code licence governing prose/data — lane mixing. |
| R4 | No written initiator sign-off in `DECISIONS/0001-licensing.md`, or the ADR §D1 Stage 0 row is contradicted. |
| R5 | Any CLA in force without counsel + initiator sign-off; DCO sign-off not enforced on PRs. |
| R6 | Any catalogue row with `BLOCKED` state, `NOASSERTION` presented as open source, source-available/fauxpen/ethical-source licence in a shipped kit, or a branding/field-of-endeavour clause. |
| R7 | Any of the 1,566 repos / 332 tools lacking `spdx_expression` + `licence_source` + `verified_date` + evidence hash; generated counts not equal to 1,566 / 332. |
| R8 | A negative-control failure, or a checker that cannot run and is silently treated as a pass (fail-open). |
| R9 | Survey-instrument item text, answer key or branded template shipped with `permission_status = unknown` or without filed permission (PANAS, SUS, PERMA, CSAT, UMUX-Lite). |
| R10 | Any statement implying `CC0-1.0` metadata grants rights to third-party instrument content. |
| R11 | Missing `CITATION.cff`, `ATTRIBUTION.md`, `CODE_OF_CONDUCT.md` with a real contact, `SECURITY.md`, `GOVERNANCE.md`. |
| R12 | OpenSSF Scorecard `License` check failing, or an "open source at every layer" / certification claim published while any R1–R11 item is open. |
| R13 | Reliance on a proprietary `ee` directory (Formbricks), an archived engine (Ethyca Fides), or a struck recommendation (Open WebUI, Copilot review) as a shipped component. |
| R14 | Licence change, upstream relicensing (SSPL-class), or contributor-owned-code dispute with no `DECISIONS/` record and counsel review. |

Publication protocol: the licence gate runs in CI alongside the evidence gate and secret scan; **a check that cannot run is reported as *not proven yet*, never as a pass**; the first public push happens only with R1–R14 all closed and printed gate evidence retained.

---

## 7. Ownership and cadence

| Cadence | Action | Evidence kept |
| --- | --- | --- |
| Day 1 (Stage 0) | Ratify §1 lanes in `DECISIONS/`; commit licence texts and headers; DCO-only policy. | Signed-off decision records; `reuse lint` output. |
| Week 1–3 (Stage 1–2) | Run §2 scan, negative controls, triage; start §5 register; open manual queue with independent reviewers. | `licence-audit-report.json`, controls output, sample-size + date statement. |
| Quarterly | Compare SPDX License List version, `reuse` release, OSPS Baseline version and upstream licence watch signals; re-scan changed rows. | Decision log entry per version change; re-verified hashes. |
| Annual | Re-check Contributor Covenant version/translations, DCO/CLA landscape, CC suite, ODbL/CDLA status; **counsel review before any licence change**. | Counsel memo reference; updated `DECISIONS/` record. |

**Bottom line:** the vision's "open source at every layer" becomes real only when every file carries a licence, every catalogue row carries a verification trail, every instrument is permission-checked, every contribution is DCO-signed, and the publication gate blocks on the red lines above. Until then the repository is a well-audited corpus with a *proposed* licence architecture — not a proven open-source product. **All of this is guidance for engineering process, not legal advice; qualified counsel must bind the final policy.**
