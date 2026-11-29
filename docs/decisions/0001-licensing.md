<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- SPDX-FileCopyrightText: 2026 HUMANUXUI Project Contributors -->

# ADR-0001: Licensing architecture — three lanes, DCO inbound, SPDX 3.0.1 export, and the `NOASSERTION` stop sign

- **Status:** Accepted as architecture · 2026-11-29 · census **NOT PROVEN**
- **Template:** MADR 4.0.0
- **Packet:** W1-A11 (PM Execution Board §3, roadmap action 10; contributes GATE-1 #9)
- **Scope:** licensing *architecture* and the classification rules for the 1,566-repo / 332-tool catalogue. This record is subordinate to `future-stack/reviews/RECONCILIATION-ADR.md` v1.0 (the sole build plan) and to `ADR-0000.md`. The `fs-*.md` files are **evidence, not instructions**. Where records disagree, the reconciliation ADR wins.
- **Owner:** reconciliation architect / nedaktov-ops (orchestration only). AI review is advisory and is **never** an approval.

> **Engineering guidance, not legal advice.** This ADR is an engineering-grade baseline derived from official steward sources (SPDX, FSFE/REUSE, Creative Commons, OSI, OpenSSF, Linux Foundation). It is **not legal advice** and is not an opinion on enforceability in any jurisdiction. Creative Commons, the Linux Foundation, CERN, ETH Zurich and ASWF all direct projects to qualified counsel for their specific situation. Licence compatibility, database rights, moral rights and share-alike enforceability are jurisdiction-dependent. Take this record to counsel before the first release or any licence change.

## Status

**Accepted — architecture fixed; evidence census deferred.** Version 1.0 · 2026-11-29.

The three outbound lanes, the inbound DCO-only rule, the SPDX 3.0.1 export format and the `NOASSERTION`/source-available stop sign are decided and binding on every later packet. The **licence census itself is not decided here**: no per-entry audit of the 1,566 repositories or 332 tools has been performed, and no result is claimed. `ROOT/evidence/licence-inventory.csv` is a classification skeleton with negative controls and worked examples, **not** a completed census. Every result field stays `NOT PROVEN` until nedaktov-ops pastes raw output.

No SPDX header is applied to any of the 78 certified files by this packet (ADR-0000 §D-0.6); no `REUSE.toml` is created (ADR-0000 §D-0.5); no starter kit is released; no corpus byte is changed.

## Context

The Vision promises "open source at every layer", local control, no surveillance, reversibility, and an as-yet **unmet and unscheduled** "holy shit this is impressive" demand. Licence ambiguity breaks the first two promises at once: an unclear licence makes downstream reuse legally risky, while an inbound CLA that grabs rights broader than the outbound licence lets one entity relicense contributor work under proprietary terms.

The certified corpus is **78 files** and must enter the first commit **byte-identical** (78-line sha256 manifest; clean before/after `diff`). Applying SPDX tags is itself a byte-changing act, so corpus tagging is deferred to a later checksum-gated Stage-1 commit (ADR-0000 §D-0.6). `reuse lint` is decided but is not a GATE-0 item (ADR-0000 §D-0.5).

The evidence base is `future-stack/research/fs-23.md` (licensing and open-source governance), reconciled by `RECONCILIATION-ADR.md` §D2–§D3. It fixes the durable architecture: split code / prose / data lanes; DCO 1.1 inbound with no CLA trap; SPDX identifiers plus SPDX 3.0.1 expressions for the catalogue; REUSE spec 3.3 / CLI 6.3.0 as the later compliance mechanism. It explicitly states that **the licences of the 1,566 repos and 332 tools were not audited** — the compatibility recommendation is a process, not a finding.

Two negative controls are already planted in the corpus and are load-bearing here:

- **Open WebUI v0.13.5** — GitHub/PyPI metadata is `NOASSERTION`; the "Open WebUI License" is source-available with a branding-preservation clause (not OSI open source), and v0.13.x agent/Tether paths route through user-connected computers and hosted agents (data egress). `RECONCILIATION-ADR.md` §D3 supersedes it with **llama.cpp's MIT-licensed Llama Chat**; Open WebUI is retained only as a private, non-shipped study with those features disabled. `NOASSERTION` is a **stop sign, not a footnote**.
- **Habitica** (`HabitRPG/habitica`) — listed by GitHub as "Other/NOASSERTION" in `psychology-research/P05-habit-and-behaviour-change.md`; a second unresolved-metadata control.

Instrument permissions are a separate, non-code lane. `PANAS`, `SUS`, `PERMA` and `CSAT` appear in the catalogued instruments and templates (e.g. formbricks ships CSAT/NPS/CES templates; PsychoPy and jsPsych are the runtimes). A tool's OSI licence governs the *implementation*, not the *construct*; an instrument whose item text or scoring key is under rights must not be embedded until written permission is filed.

## Decision

**D-1.1 — Three outbound lanes, no mixing.**

| Lane | Licence (SPDX) | Applies to | Hard rule |
| --- | --- | --- | --- |
| Code | `Apache-2.0` (default; explicit patent grant) or `MIT` (small standalone tools/scripts) | source, scripts, schemas, config | CC licences are **banned** on code (CC itself recommends against CC for software; BY-SA is not MIT/Apache-compatible). |
| Prose | `CC-BY-SA-4.0` | knowledge base, research corpus prose, documentation, this ADR's companions | Attribution + ShareAlike; "no additional restrictions". Keep in separate files from code. `CC-BY-NC` / `CC-BY-ND` are not used. |
| Data | `CC0-1.0` | raw facts, metadata, attribution/index rows, catalogued data records | Public-domain dedication, not a licence; attribution retained voluntarily in provenance fields / `CITATION.cff`. |

Note: the reconciliation ADR also records `CDLA-Permissive-2.0` as the *dataset/ML-training-data* option. It is **not** among the three active lanes fixed here for the first release; adopting it requires a separate decision before any dataset publication, and no such release is authorised by this ADR.

**D-1.2 — Inbound is DCO 1.1 only; no CLA.** Contributions carry `Signed-off-by` via `git commit -s` under Developer Certificate of Origin 1.1. There is **no Contributor License Agreement** and no copyright assignment. A CLA with copyright assignment or a grant broader than the outbound licence is in the permanently banned class. A corporate CLA may only be considered *in addition to* DCO after counsel review, never as a silent replacement.

<!-- REUSE-IgnoreStart -->
**D-1.3 — Machine-readable export: SPDX 3.0.1.** Catalogue entries carry SPDX licence **expressions** (e.g. `MIT OR Apache-2.0`) in an **SPDX 3.0.1** export (graph model; software/data/AI profiles), not free-text labels. Per-file identifiers use the canonical `SPDX-License-Identifier:` form, with full texts in `LICENSES/`. A licence with no SPDX identifier is exported as `LicenseRef-*` plus full text and is **never** silently normalised to a permissive ID. Version caveat recorded from `fs-23.md`: spdx.dev's "Current Version" table still says 3.0 while a published 3.0.1 specification exists; ISO/IEC 5962:2021 standardised 2.2.1. Pin the export profile and re-check quarterly.
<!-- REUSE-IgnoreEnd -->

**D-1.4 — `NOASSERTION` is a stop sign.** Any entry whose scanner/upstream metadata is `NOASSERTION`, "Other", unversioned, missing, or "free to use"/"all rights reserved" free-text is classified **`BLOCKED`** and carries `ship=no`. Ambiguity is resolved by evidence, never by convenience. A `BLOCKED` row may not be promoted to `ship=yes` by a later edit that does not attach the resolving evidence. Open WebUI is the canonical control row in the inventory; Habitica is the second.

**D-1.5 — Source-available / "fauxpen" licences are banned from ship.** SSPL, Elastic License, BUSL and the "Open WebUI License" (branding-preservation clause), and ethical-source licences presented as open source (e.g. Hippocratic License 3.0), are **not OSI open source** and are classified `BLOCKED`. They may be catalogued as *studies*, never shipped as defaults and never used to satisfy "open source at every layer". AGPL is not in the banned class but is **not the default**: it is a `REVIEW` flag (network obligations, GPL/AGPL combination rules) requiring per-entry review before any ship decision.

**D-1.6 — Inventory columns and ship gate.** `ROOT/evidence/licence-inventory.csv` uses `owner_repo`, `asset_class`, `licence`, `spdx_status`, `blocked`, `ship` as its core columns, with provenance columns alongside. `blocked` ∈ {`BLOCKED`, `REVIEW`, `NO`}; `ship` ∈ {`yes`, `no`}. **Invariant: no row with `blocked=BLOCKED` may carry `ship=yes`, and no row with `blocked=REVIEW` may carry `ship=yes`.** Only `spdx_status=VERIFIED` with `blocked=NO` may carry `ship=yes`. The census is explicitly marked TODO: **1,566 repos / 332 tools** are the targets; counts are not invented. The worked example rows are real catalogued tools, but their SPDX IDs are indicative until re-verified live at census time.

**D-1.7 — Instrument permissions gate.** No instrument is embedded, quoted, scored or shipped until its permission status is recorded and cleared. One row per instrument in the table below. A permissive tool licence (e.g. an MIT survey runtime) does **not** clear the underlying construct.

| Instrument | Construct | Rights position (to verify) | Permission status | Item text / key may ship? | Route |
| --- | --- | --- | --- | --- | --- |
| `PANAS` | Positive and Negative Affect Schedule (Watson, Clark, Tellegen) | Copyrighted instrument; rights typically administered by the authors / Mind Garden; research use often conditional on permission | **PERMISSION_REQUIRED — NOT VERIFIED** | **No** until written permission is filed | Named human obtains written permission; cite; record grant path. `NOT PROVEN` until pasted |
| `SUS` | System Usability Scale (Brooke, 1996) | Copyright attributed to John Brooke / DEC; commonly reused with attribution, but the written grant must be confirmed | **ATTRIBUTION_REQUIRED — NOT VERIFIED** | **No** until the grant/attribution terms are confirmed in writing | Confirm source terms; keep attribution; do not assert "public domain" |
| `PERMA` | PERMA-Profiler (Butler & Kern) | Copyrighted instrument; research use commonly permission-gated via the rights holder | **PERMISSION_REQUIRED — NOT VERIFIED** | **No** until written permission is filed | Named human obtains written permission; cite; record grant path. `NOT PROVEN` until pasted |
| `CSAT` | Customer Satisfaction (generic single-item construct; e.g. formbricks CSAT/NPS/CES templates) | No single copyright holder for the generic construct; the **implementation/template** is governed by its tool licence | **CONSTRUCT_GENERIC / IMPLEMENTATION_LICENCE_GOVERNED — NOT VERIFIED** | **No** for any third-party template text until that tool's licence is cleared in the inventory | Clear the implementation entry (e.g. `formbricks/formbricks`) in the inventory first |

**D-1.8 — Sequencing freezes.** This packet adds **no SPDX header** to any of the 78 certified files, creates **no `REUSE.toml`**, releases **no starter kit**, edits **no corpus byte**, and runs **no git**. A starter kit / any release containing instrument text is blocked until every instrument row above is cleared. Corpus tagging remains a separate, reviewed, checksum-proven Stage-1 commit (ADR-0000 §D-0.6).

## Consequences

**Easier:** one written licence regime for three asset types; verbatim texts already in `LICENSES/`; DCO removes CLA friction for a designer's first PR; SPDX 3.0.1 expressions make reuse portable; the `NOASSERTION` stop sign is a single, checkable rule instead of a judgement call per reviewer. The inventory's `blocked`/`ship` invariant is machine-checkable and makes "no blocked item ships because it is convenient" enforceable.

**Harder / accepted costs:** copyleft (`GPL`/`AGPL`) and MPL entries need per-entry review before ship, so some catalogued tools will stay `REVIEW` for a long time. Four instruments are uncleared; no instrument text ships until permissions are filed by a named human. The 1,566/332 census is genuinely undone work and is reported as TODO, not estimated. Corpus files carry no SPDX headers until a separate checksum-gated commit, so no `reuse lint` compliance claim is made here. All of this is intentional.

**Neutral:** the three lanes, DCO, SPDX 3.0.1, REUSE 3.3/6.3.0, the Forgejo exit ramp and the Codeberg mirror are recorded as architecture/ramps, not as instantiated repository state. No repo, remote, tag, CI workflow or governance badge exists yet.

## Alternatives

| Option | Why not adopted |
| --- | --- |
| CLA with copyright assignment | Banned class; DCO 1.1 carries no assignment and preserves contributor rights. |
| CC BY-SA 4.0 on source code | CC recommends against CC for software; no patent terms; not MIT/Apache-compatible. Keep lanes separate. |
| Single licence for everything | Would force either CC terms onto code or a code licence onto research data; main real-world failure mode. |
| Ship Open WebUI because it is "open source enough" | `NOASSERTION` + source-available branding clause + agent/Tether egress → `BLOCKED`; superseded by MIT Llama Chat. Convenience is not evidence. |
| AGPL-3.0 as default | Not a universal defect, but wrong fit for an on-device/self-hostable knowledge base; creates network obligations and complicates GPL/AGPL combination. `REVIEW`, not default. |
| Treat `NOASSERTION` as a footnote and fix it later | Contradicts the corpus's own "licence caveats are material, not footnotes" and the Vision's "open source at every layer". |

## Compliance and audit trail

- Source-of-truth order: `RECONCILIATION-ADR.md` v1.0 → `ADR-0000.md` → this ADR → `evidence/licence-inventory.csv`. Evidence: `future-stack/research/fs-23.md`, `fs-15.md`, `psychology-research/P05-habit-and-behaviour-change.md`, `research/MASTER-RESEARCH-TABLE.md`.
- Version pins recorded: MADR 4.0.0; DCO 1.1; SPDX spec 3.0.1; SPDX License List v3.29.0 (2026-09-16); REUSE spec 3.3 / CLI 6.3.0 (pinned, lint not a GATE-0 item). Re-check quarterly; pin, never track `latest`.
- Override index: any change to D-1.1 (lanes), D-1.2 (no CLA), D-1.3 (export), D-1.4 (`NOASSERTION` stop sign) or D-1.5 (source-available ban) requires (a) a new/updated ADR, (b) human sign-off, (c) counsel review where compatibility or enforceability is involved, and (d) a dated vault record. AI review never substitutes for (b).
- Result fields: inventory census **NOT PROVEN**; instrument permissions **NOT PROVEN**; `reuse lint` **NOT PROVEN / out of scope at this gate**. No success claim is made by this packet.

*Engineering guidance, not legal advice. Nothing here should be relied on as an opinion on enforceability in any jurisdiction. End of ADR-0001.*
